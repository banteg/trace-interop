# Pending state during access list retries

[Reth #27593](https://github.com/paradigmxyz/reth/pull/27593) at [850126a1](https://github.com/banteg/reth/commit/850126a16375e1f06541e68ed7150f463262e0e5) includes main through [61f7b267](https://github.com/paradigmxyz/reth/commit/61f7b26731cd32b1722ae73df94015195921e0b3). [Reth #29321](https://github.com/paradigmxyz/reth/pull/29321) changed `eth_createAccessList` to rerun until the list settles or the run limit is reached. The PR selects the pending state and environment once for the whole loop.

The [15 standard replies](pending-state/summary.json) reproduce the [earlier pending result](../../2026-12-22/reth-pending/README.md). A pooled transaction transfers 1 wei. Before and after the simulations, pending block 49 includes that transaction, and the canonical balance at block 48 remains zero. Each of `eth_call`, `trace_call` and `trace_callMany` returns block 49 and 1 wei. These are two matching H32 trace checks on a local PR build. The [matrix](../../../reports/decisions/H32.md) still measures the published builds.

## A key discovered on retry

The [extended capture](access/manifest.json) repeats the two original access list checks and adds two calls at 30,000 gas with a code override. The code requires block 49 and a balance of 1 wei at the transfer recipient. It reverts otherwise. After reading the balance, it reads slot 1 of the called contract only if more than 6,400 gas remains.

| Selector and build | Returned list | Execution | Gas used |
| --- | --- | --- | ---: |
| Latest, both builds | Recipient | Reverted | 23,537 |
| Pending, [previous PR head](previous/observations.json.gz) | Recipient | Succeeded | 25,662 |
| Pending, [updated PR head](access/observations.json.gz) | Recipient and slot 1 of the called contract | Succeeded | 27,858 |

The gas threshold distinguishes the runs. With no list the cold balance read leaves 6,364 gas at the comparison. Listing the recipient saves 100 gas overall, so the next run reaches the storage read. Including the contract and its key then costs another 4,300 intrinsic gas. The final run skips that read and touches nothing new. The [wire replies](access/observations.json.gz) report the list including the key and the gas used with that list. The intermediate gas amounts are calculated from the bytecode.

## Reproduce

Follow the [non-JIT build steps](../../2026-12-11/reth-pending/README.md#build-comparison) at the commit above. Check the binary version and update a copy of [the image lock](clients.lock.json) with your local image details. From a clean, disposable [harness checkout](https://github.com/banteg/trace-interop/tree/84b32db500014ef429abe54126079e4cfbe58727), use absolute paths for `LOCK`, the [fixture patch](access.patch) in `PATCH`, and an external output directory `OUT`.

```sh
uv run --locked trace-interop run --lock "$LOCK" --corpus pending-state --output "$OUT/pending-state"
git apply "$PATCH"
uv run --locked trace-interop run --lock "$LOCK" --corpus pending-state --output "$OUT/access"
```

Repeat the last command with the [previous image lock](../../2026-12-22/reth-pending/clients.lock.json) and output directory `$OUT/previous`. The patch changes only the pending fixture and its checksum. Both extended manifests record a modified checkout. The three runs passed setup and received 53 replies in total. The two PR heads also differ by other changes on main between December 22 and 29.
