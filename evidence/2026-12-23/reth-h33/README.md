# Reth 2.12.1 gives different answers for a displaced block hash

The [December 10 capture](../../2026-12-10/eval/reorg-safe/observations.json.gz) returned `-32001` for `after/filter-hash-a` on Reth 2.12.1. The [December 23 capture](../eval/reorg-safe/observations.json.gz) returned `[]` on the same image. The [case](../../../reports/cases/reorg-safe/after/filter-hash-a.md) asks for A’s block 45 by hash after switching to B. [H33](../../../reports/decisions/H33.md) requires rejection for a noncanonical hash, even if there are no matching records.

Five additional runs of the complete 65-request scenario on both Reth images produced 650 exchanges. Every switch and restoration passed the independent controls. Each row links to the raw responses.

| Follow-up | 2.12.1 at 749867fe | Nightly at 9932dde7 |
| --- | --- | --- |
| [1](1/reorg-safe/observations.json.gz) | `[]` | `-32001` |
| [2](2/reorg-safe/observations.json.gz) | `[]` | `-32001` |
| [3](3/reorg-safe/observations.json.gz) | `-32001` | `-32001` |
| [4](4/reorg-safe/observations.json.gz) | `[]` | `-32001` |
| [5](5/reorg-safe/observations.json.gz) | `-32001` | `-32001` |

The paired [H06 simulation](../../../reports/cases/reorg-safe/after/call-hash-a-canonical.md) consistently exposed a second difference. With `requireCanonical: true` and the same displaced block hash, stable returned a result for `trace_call` and `-32001` for `trace_callMany`. The nightly returned `-32001` for both. This held in the matrix and all five repeats.

These observations establish variation on the release for the filter. They do not identify the cause or establish that the nightly has fixed it. The original matrix remains selected for scoring.

Run from the repository root with the [matrix lock](../eval/clients.lock.json) on a prepared Linux host. Use a fresh output directory for each repetition.

```sh
for n in 1 2 3 4 5; do
  uv run --locked trace-interop run --lock evidence/2026-12-23/eval/clients.lock.json \
    --corpus reorg-safe --clients reth_release,reth_development \
    --output "runs/reth-h33/$n/reorg-safe"
done
```
