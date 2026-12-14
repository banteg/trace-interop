# Nimbus development build · December 14

The [locked development image](clients.lock.json) at [db55c4d6](https://github.com/status-im/nimbus-eth1/commit/db55c4d6975bcfb6455a91f62950225e3a48c18a) contains [#5304](https://github.com/status-im/nimbus-eth1/pull/5304) and [#5315](https://github.com/status-im/nimbus-eth1/pull/5315). This separate Hive run enabled the trace API. The [published matrix](../../../reports.lock.json) still measures the older Nimbus build.

All 195 requests received replies. Three scenarios passed setup. A receipt mismatch excludes the 21 requests in the fourth scenario from trace assessment.

| Scenario | Requests | Wire replies | Setup |
| --- | ---: | --- | --- |
| [Chain A](a/manifest.json) | 94 | [Capture](a/observations.json.gz) | [Passed](a/summary.json) |
| [Transaction removed](reorg-safe/manifest.json) | 65 | [Capture](reorg-safe/observations.json.gz) | [Passed](reorg-safe/summary.json) |
| [Transaction re-included](reinclude/manifest.json) | 21 | [Capture](reinclude/observations.json.gz) | [Excluded](reinclude/summary.json) |
| [Pending state](pending-state/manifest.json) | 15 | [Capture](pending-state/observations.json.gz) | [Passed](pending-state/summary.json) |

## Negative count

The same 94 requests ran in the [December 11 recapture](../../2026-12-11/recapture/a/manifest.json). Previously the negative count request had no RPC reply. It now returns `-32602` with the message `count must not be negative`. Apart from the two version checks, the other 91 parsed replies are unchanged. This case tests only `count`. Negative `after` remains untested here.

## Restoring the canonical branch

Both scenarios switch from A to B and back to A. In both, `latest` follows the two switches. Lookups by transaction hash still disagree with the restored head.

- **Transaction removed on B.** The receipt for `0xe4a4bd6a…` originally places it in block 42. On B the receipt, `trace_get`, `trace_transaction` and `trace_replayTransaction` all return null. They still return null after A is restored, although `restored/filter-tail` includes that transaction in block 42 again.
- **Same transaction in both branches.** The restored head is block 6 on A (`0x05bc0a7b…`, timestamp 60). The receipt identifies block 6 on B (`0xd7e70d24…`, timestamp 72). Replay returns 6 and 72. The independent `restored/receipt` check fails, so this replay is an observation only.

## Pending state

With a transfer in the pool, both `trace_call` and `trace_callMany` at `pending` return block number 48 and a zero balance, matching the latest state.

## Reproduction

From the repository root on a [prepared Hive host](../../../docs/usage.md#run-the-matrix), use fresh output directories. Run `reinclude` last because the failed receipt check gives a nonzero exit status on this image.

```sh
for corpus in a reorg-safe pending-state reinclude; do
  uv run --locked trace-interop run --corpus "$corpus" \
    --lock evidence/2026-12-14/nimbus/clients.lock.json --output "runs/nimbus-1214/$corpus"
done
```

The [regression test](../../../tests/test_boundaries.py) checks capture integrity, setup eligibility, the exact RPC error code and the restored lookups.
