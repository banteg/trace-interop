# A failed access list retry on pending state

[Reth #27593](https://github.com/paradigmxyz/reth/pull/27593) at [77c32df3](https://github.com/banteg/reth/commit/77c32df3ff57c8b53c5aa71a085894f41da4f021) incorporates main through [6e6c10ab](https://github.com/paradigmxyz/reth/commit/6e6c10abfed46356b5971015c3c8bca7431f82c5). [Reth #29467](https://github.com/paradigmxyz/reth/pull/29467) keeps a successful access list when a later attempt fails. The pending-state PR runs the same loop with the environment and state selected together.

## Results

The [15 standard replies](pending-state/summary.json) include a pending transfer of 1 wei. At pending, `eth_call`, `trace_call` and `trace_callMany` see block 49 and the transferred balance. The [earlier one-slot case](../../2026-12-29/reth-pending/README.md#a-key-discovered-on-retry) still discovers slot 1 on retry.

The [extended requests](access/manifest.json) also include a variant that reads three slots above the same gas threshold. It requires both the pending balance and the pending block number. Listing the recipient saves enough gas for the second run to reach the three reads. The next list would cost 31,500 gas before execution, exceeding the 30,000 limit. This is 21,000 plus two addresses at 2,400 each and three slots at 1,900 each.

| Three-slot request | [Previous head 850126a1](previous/observations.json.gz) | [Updated head 77c32df3](access/observations.json.gz) |
| --- | --- | --- |
| Latest | Reverted, 23,537 gas | Reverted, 23,537 gas |
| Pending | -32000, intrinsic gas too low | Recipient only, 29,868 gas |
| Pending with recipient supplied | -32000, intrinsic gas too low | Recipient only, 29,868 gas |

Both extended runs returned all 22 replies. The only other differences were the version and the pending header's `mixHash` and `hash`. The PR heads include other changes from main. These are local Linux builds outside the [scored matrix](../../../reports/decisions/H32.md).

## Reproduce

Build both commits on Linux amd64 using the [non-JIT configuration](../../2026-12-11/reth-pending/README.md#build-comparison). Update copies of the [previous](../../2026-12-29/reth-pending/clients.lock.json) and [new](clients.lock.json) locks with the respective local images and binary digests. Set `OLD` and `NEW` to those lock paths, `PATCH` to the absolute path of [access.patch](access.patch) and `OUT` to a fresh directory outside the checkout. Use a clean disposable [6296aeab checkout](https://github.com/banteg/trace-interop/tree/6296aeabdc409806b82869d5ed8918e9f27bd939).

```sh
uv run --locked trace-interop run --lock "$NEW" --corpus pending-state --output "$OUT/pending-state"
git apply "$PATCH"
uv run --locked trace-interop run --lock "$NEW" --corpus pending-state --output "$OUT/access"
uv run --locked trace-interop run --lock "$OLD" --corpus pending-state --output "$OUT/previous"
```

Both extended manifests record a modified checkout because the patch adds the seven access list requests and updates the fixture checksum.
