# Besu VM memory and Reth pending state

These focused Hive checks use [tracker 4324f134](https://github.com/banteg/trace-interop/tree/4324f134f71d5c7084396daf53e1b41493bbd668). They leave the [published matrix](../../reports.lock.json) unchanged. Neither run establishes stable release behavior.

## Besu after both memory fixes

The [development image](besu/clients.lock.json) at [eff17528](https://github.com/besu-eth/besu/commit/eff175287558d52b46d22735242186e13d2f00d8) contains [#11350](https://github.com/besu-eth/besu/pull/11350) and [#11286](https://github.com/besu-eth/besu/pull/11286). Both measured matrix builds predate the merges. All 93 requests received replies.

| Check | Result |
| --- | --- |
| [MCOPY destination](besu/a/manifest.json), [overlap and zero length](besu/coverage/manifest.json), [empty copies after CALL](besu/vm-edges/manifest.json) | 9/9 cases agree. |
| [CALL output windows and immediate caller writes](besu/vm-edges/observations.json.gz) | 14/14 cases agree. |

This reproduces the memory results from the [earlier four-build comparison](../2026-12-11/besu-vm/README.md). The two fixes cover part of H20.

Two separate filter discrepancies remain.

- In [block 2](besu/a/manifest.json), `filter-all` includes one SELFDESTRUCT record. Filtering by its `address` as sender returns no records. Filtering by its `refundAddress` as recipient returns one call and omits the SELFDESTRUCT. See the [captured replies](besu/a/observations.json.gz).
- On the [transition chain](besu/transition/manifest.json), block 2 credits a withdrawal. The first transaction in block 3 reads the balance. The [replies](besu/transition/observations.json.gz) for that transaction return 10¹⁸ wei in `trace_block` and zero in `trace_filter` over blocks 2–3.

## Reth pending simulations

The [local build](reth/clients.lock.json) of [#27593 at 61deda90](https://github.com/banteg/reth/commit/61deda90c89f314ae82005796436c66097648a77) incorporates [#29230](https://github.com/paradigmxyz/reth/pull/29230). The tracing permit stays in the worker that executes a raw transaction or a batch of calls.

All [15 requests](reth/pending-state/manifest.json) received [replies](reth/pending-state/observations.json.gz). Before and after simulation the pending header extends the frozen head, includes the transfer and has number 49. The recipient has 1 wei. Each of `eth_call`, `trace_call` and `trace_callMany` returns both 49 and 1 wei. This confirms the [earlier PR result](../2026-12-11/reth-pending/README.md) on the updated branch. There is no new unpatched comparison here.

## Reproduction

Use a [prepared Hive host](../../docs/usage.md#run-the-matrix). For Reth follow the [build instructions](../2026-12-11/reth-pending/README.md#build-comparison) at the new commit and record the local image ID and binary hash in a copy of the Reth lock at `runs/reth.lock.json`.

```sh
lock=evidence/2026-12-17/besu/clients.lock.json
uv run --locked trace-interop run --lock "$lock" --corpus vm-edges --output runs/besu/vm-edges
uv run --locked trace-interop run --lock "$lock" --corpus a --output runs/besu/a \
  --case '^(call-mcopy|filter-all|filter-suicide-from|filter-suicide-beneficiary|filter-from-empty-to-set|filter-created-to|filter-creator-from)$'
uv run --locked trace-interop run --lock "$lock" --corpus coverage --output runs/besu/coverage \
  --case '^model-mcopy(-zero|-overlap)?$'
uv run --locked trace-interop run --lock "$lock" --corpus transition --output runs/besu/transition
uv run --locked trace-interop run --lock runs/reth.lock.json --corpus pending-state --output runs/reth/pending-state
```
