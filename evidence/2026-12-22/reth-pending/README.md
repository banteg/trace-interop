# Reth pending simulations after the access list replay change

[Reth #27593](https://github.com/paradigmxyz/reth/pull/27593) at [824543a8](https://github.com/banteg/reth/commit/824543a8729b5335bd0b17153e10f28c3d2225f9) incorporates main through [962f8d04](https://github.com/paradigmxyz/reth/commit/962f8d043dbb8e289faccf0f004c0309f21b6d45), including [#29300](https://github.com/paradigmxyz/reth/pull/29300). That change replays a call with the generated access list even when the first execution fails. The merge keeps the pending environment and its post-state together for both executions.

## Pending state

The [standard scenario](pending-state/manifest.json) captured [15 replies](pending-state/observations.json.gz). The frozen head is block 48 and the recipient starts with zero balance. A pooled transaction sends it 1 wei. Before and after simulation the pending header includes the transfer and the canonical balance stays zero. Each of `eth_call`, `trace_call` and `trace_callMany` returned block 49 and 1 wei in the same execution. Both trace cases match H32, as in the [December 17 run](../../2026-12-17/README.md#reth-pending-simulations).

## Access list control

A [second capture](access/manifest.json) added two `eth_createAccessList` requests to the simulation phase. The init code reads the recipient's balance and compares it with 1. It also compares NUMBER with 49. If either comparison fails it reverts. Only the success path reads a second account, so the returned list shows which branch ran.

| Selector | Addresses in the [response](access/observations.json.gz) | Result | Gas used |
| --- | --- | --- | --- |
| `latest` | `0x0000000000000000000000000000000000000931` | Execution reverted as expected | `0xdbeb` |
| `pending` | `0x0000000000000000000000000000000000000931` and `0xabababababababababababababababababababab` | Success | `0xe5af` |

The [first](pending-state/summary.json) and [second](access/summary.json) runs were eligible and complete. Hive exits 1 for the [placeholder expectations](../../../docs/usage.md). The observations above come from the RPC replies. The extra check is outside the scored corpus. This run covers one [local PR build](clients.lock.json). See the [earlier comparison](../../2026-12-11/reth-pending/README.md) for the unpatched baseline.

## Reproduce

Use the [build steps](../../2026-12-11/reth-pending/README.md#build-comparison) at 824543a8 and update a copy of the image lock at `runs/reth.lock.json` with the local image ID and build metadata. Use a disposable checkout for the two captures. The [fixture patch](access.patch) adds the two requests and updates the fixture checksum, which accounts for the second manifest's dirty source flag. The first capture used clean tracker revision [101a30e0](https://github.com/banteg/trace-interop/commit/101a30e0256928c0bf7691929b78f69b6026de95).

```sh
uv run --locked trace-interop run --lock runs/reth.lock.json --corpus pending-state --output runs/pending-state
git apply evidence/2026-12-22/reth-pending/access.patch
uv run --locked trace-interop run --lock runs/reth.lock.json --corpus pending-state --output runs/access
```
