# Amsterdam storage accounting in Hive · December 24, 2026

[Nethermind #16757](https://github.com/NethermindEth/nethermind/commit/ecd5e6583366331e56f62a948ed9bd29930f5986) went from **25/26 to 26/26** on the same build. The original storage fixture expected one particular split of a 30M gas budget. The [revised fixture](https://github.com/ethereum/execution-apis/commit/9325ebeff63df851861d93cb7f66f6ad481fee9a) uses 1M gas, where all three clients start with the same balances.

| Client | Build | [Original 30M](original/suite.json) | [Revised 1M](candidate/suite.json) |
| --- | --- | ---: | ---: |
| Geth stable | d3ba1c85 | 26/26 | 26/26 |
| Geth master | 9c1288ed | 26/26 | 26/26 |
| Erigon stable | f18cfaa3 | 26/26 | 26/26 |
| Erigon main | 06e6448f | 26/26 | 26/26 |
| Nethermind PR | ecd5e658 | 25/26 | 26/26 |

Hive ran 26 trace fixtures, nine `testing_*` fixtures and one launch per build. Only the storage fixture failed in the original run. The revised run passed 180/180. The regenerated file matches the version pushed to execution-apis #895. The [release matrix](../../../reports/fixtures.md) excludes this local PR build.

[Reproduction](reproduction.md) · [Machine-readable results](summary.json)

## Where the 30M gas goes

All five builds accepted the full **30,000,000 gas** request. The `policy` field in [summary.json](summary.json) records whether the client applies the signed transaction execution limit of 2²⁴ (16,777,216) gas to this unsigned call. The [draft](https://github.com/ethereum/execution-apis/blob/9325ebeff63df851861d93cb7f66f6ad481fee9a/docs-api/docs/trace-notes.md#L366-L382) allows both choices.

- **`capped` · Nethermind** keeps 16,777,216 for execution and reserves the other 13,222,784 for state changes. After 15,016 intrinsic gas, the frame starts with 16,762,200 execution gas.
- **`lifted` · Geth and Erigon** make all 30,000,000 available for execution. After the same intrinsic cost, the frame starts with 29,984,984 execution gas and an empty state reservoir.

The storage write at program counter 14 makes the difference visible. All three clients report `cost = 12,100` and `stateGasCost = 97,920` for that instruction. Nethermind deducts 12,100 from execution gas and 97,920 from the reservoir. Geth and Erigon deduct the full 110,020 from execution gas because their reservoirs are empty.

| Request | Entry execution | Entry reservoir | Final execution | Final reservoir |
| --- | ---: | ---: | ---: | ---: |
| 30M, Nethermind | 16,762,200 | 13,222,784 | 16,736,424 | 13,124,864 |
| 30M, Geth and Erigon | 29,984,984 | 0 | 29,861,288 | 0 |
| 1M, all builds | 984,984 | 0 | 861,288 | 0 |

Both 30M rows end with **29,861,288 gas** across the two balances. The whole frame reports 25,776 execution gas used and 97,920 state gas used in every run, regardless of which balance funded the write.

## Why keep two checks?

Hive compares replies against one expected response. The [original 30M fixture](original.io) encoded the lifted balances. The [revised 1M fixture](candidate.io) is **below cap**, so both calculations start with an empty reservoir. It tests the same storage write without selecting an execution limit for unsigned calls.

The [30M checker](../../../scripts/check_amsterdam_storage.py) accepts either split and checks all 23 VM steps against it. A trace that starts with a capped frame and reports lifted balances in the VM steps fails. All five recorded responses pass this check.

Run the [regression tests](../../../tests/test_amsterdam_storage.py) from the repository root without Docker.

```sh
uv run --locked python -m unittest discover -s tests -p test_amsterdam_storage.py
```

For a new response, point `RPC` at a client serving the execution-apis test chain at block 60. The checker prints `capped` or `lifted` and exits with an error for an inconsistent trace.

```sh
uv run --locked python scripts/check_amsterdam_storage.py --request |
  curl -fsS -H 'Content-Type: application/json' --data-binary @- "$RPC" |
  uv run --locked python scripts/check_amsterdam_storage.py
```

## Additional rejected CALL check

This [diagnostic](trace-call-amsterdam-rejected-value.io) is outside the 26. Initcode offers the maximum uint256 value to a fresh account, forwarding 100,000 gas with an empty reservoir. The balance check fails. All five builds return CALL cost **114,300**, execution balance 779,329 after CALL and zero net state gas for the frame. Their [responses](rejected/details.log.gz) differ in exactly one member.

- Geth and Erigon report `stateGasCost: 183600` on the CALL, the provisional new-account charge.
- Nethermind omits it, consistent with zero after refund. Its [regression test](https://github.com/NethermindEth/nethermind/blob/ecd5e6583366331e56f62a948ed9bd29930f5986/src/Nethermind/Nethermind.Evm.Test/Tracing/ParityLikeTxTracerTests.StateGas.cs#L167-L222) explicitly expects zero.

The draft specifies net frame usage and a signed step charge before child execution. It should say whether a charge refunded during a failed precheck survives in the step. I'd specify zero for that case because no child executes and the post-step balances already include the refund. Avoid pinning the generated Geth response as a conformance fixture until that choice is explicit.
