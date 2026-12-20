# Nethermind precompile errors after #16991

The [December 20 preview](clients.lock.json) at [47f39a2c](https://github.com/NethermindEth/nethermind/commit/47f39a2ca48646ba0f48de8ab87f15a76b6ee627) includes the [merge of #16991](https://github.com/NethermindEth/nethermind/commit/07b33ae9cc3e3cc981e1ddd8a3e7b30e626a6013). Neither build in the [published matrix](../../2026-12-10/eval/clients.lock.json) contains the merge.

## Response comparison

All 106 requests completed and all three scenarios passed setup. Compared with the [December 16 preview](../../2026-12-16/nethermind/README.md), the only change outside the version replies was the root frame error in `transition/builtin-halt`.

| Scenario | Replies | What the client returned |
| --- | ---: | --- |
| [Fork transition](transition/observations.json.gz) | 20 | A [call to BLS12_G1ADD](transition/manifest.json) with 500,000 gas and one byte of input (`0x01`) now reports `Built-in failed` instead of `Out of gas`. The frame result stays null. |
| [Removed transaction](reorg-safe/observations.json.gz) | 65 | The three lookups of a removed transaction return null. On each branch switch the old block remains available by hash. Both simulation methods reject it with `-32000` when `requireCanonical` is true. |
| [Transaction on both branches](reinclude/observations.json.gz) | 21 | Replay follows the active branch, including the return to the original block. |

The [updated proposal](https://github.com/ethereum/execution-apis/pull/895/commits/fafca6049da399233f45ffbc2aa77358394a28ce) accepts `-32000` and `-32001` for a known noncanonical hash with `requireCanonical` on `trace_call` and `trace_callMany`. An unknown hash requires `-32001`. The four canonicality checks now agree because the harness verifies the returned hash using `eth_getBlockByHash` before accepting `-32000`. The client responses were unchanged.

The preview passed **23 of 26** [Hive fixtures](fixtures/summary.json). The two Amsterdam state gas calls and the raw transfer still differ. The [nine pinned builds](../fixtures/summary.json) retained their previous fixture results.

## Reproduction

The scenario captures used [4324f134](https://github.com/banteg/trace-interop/tree/4324f134f71d5c7084396daf53e1b41493bbd668) before the clarification. The separate [Hive replay](fixtures/summary.json) uses the [updated draft](https://github.com/banteg/execution-apis/tree/fafca6049da399233f45ffbc2aa77358394a28ce). The 26 fixture files are unchanged. On a [prepared Hive host](../../../docs/usage.md#run-the-matrix), run from the repository root.

```sh
lock=evidence/2026-12-20/nethermind/clients.lock.json
for corpus in transition reorg-safe reinclude; do
  uv run --locked trace-interop run --corpus "$corpus" --lock "$lock" --output "runs/nethermind-1220/$corpus"
done
uv run --locked python - <<'PY'
from trace_interop.cli import ROOT, read
from trace_interop.fixtures import replay
root = ROOT/'evidence/2026-12-20/nethermind'
replay(root/'clients.lock.json', read(ROOT/'spec.lock.json'), ROOT/'runs/nethermind-1220/fixtures')
PY
```
