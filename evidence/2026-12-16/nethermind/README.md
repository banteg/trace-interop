# Nethermind reorg replay after merge

The [December 16 run](clients.lock.json) used the public development image at [4b000b1e](https://github.com/NethermindEth/nethermind/commit/4b000b1eb32deb6d9f51c72717e8c0d5d9a3f44c). It includes [#16870](https://github.com/NethermindEth/nethermind/pull/16870) and [#16893](https://github.com/NethermindEth/nethermind/pull/16893). This check is separate from the [published client matrix](../../../reports.lock.json), whose Nethermind builds predate both changes.

## Results

All 106 requests received replies and all three scenarios passed setup. The two reorg runs used the same requests as the [earlier patch comparison](../../2026-12-12/nethermind-reorg/README.md). All three methods in the first row returned their original results after the switch back to A.

| Scenario | Requests | Observations |
| --- | ---: | --- |
| [Removed transaction](reorg-safe/manifest.json) | 65 | On B, [the replies](reorg-safe/observations.json.gz) from `trace_get`, `trace_transaction` and `trace_replayTransaction` have a JSON null result. The four `requireCanonical` checks still receive -32000. |
| [Transaction on both branches](reinclude/manifest.json) | 21 | The [replay output](reinclude/observations.json.gz) tracks block 6 on A, B and A again, with timestamps 60, 72 and 60. |
| [Fork transition](transition/manifest.json) | 20 | [These responses](transition/observations.json.gz) match the [December 11 capture](../../2026-12-11/supplement/transition/manifest.json) apart from the version. The invalid BLS12_G1ADD call still says `Out of gas`. [#16991](https://github.com/NethermindEth/nethermind/pull/16991) covers that separate case. |

The [upstream Hive run](fixtures/summary.json) passed **23 of 26** fixtures against [ccd22e6d](https://github.com/ethereum/execution-apis/tree/ccd22e6df41bfe783f5a72a4159323c738f467c7/tests). The two Amsterdam state gas calls and the raw transfer still differ. The reorg result comes from the branch-switching scenarios above. This run does not isolate #16893's no-frame serialization path.

## Reproduction

On a [prepared Hive host](../../../docs/usage.md#run-the-matrix), run the following from the repository root. The fixture command uses the draft pin from [the capture revision](https://github.com/banteg/trace-interop/tree/b80f05d2a45f232e57901c734aace679afdd4798).

```sh
lock=evidence/2026-12-16/nethermind/clients.lock.json
for corpus in reorg-safe reinclude transition; do
  uv run --locked trace-interop run --corpus "$corpus" --lock "$lock" --output "runs/nethermind-1216/$corpus"
done
uv run --locked python - <<'PY'
from trace_interop.cli import ROOT, read
from trace_interop.fixtures import replay
root = ROOT/'evidence/2026-12-16/nethermind'
replay(root/'clients.lock.json', read(root/'transition/manifest.json')['spec'],
       ROOT/'runs/nethermind-1216/fixtures')
PY
```
