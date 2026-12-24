# Amsterdam storage accounting in Hive · December 24, 2026

Nethermind [#16757 at ecd5e658](https://github.com/NethermindEth/nethermind/commit/ecd5e6583366331e56f62a948ed9bd29930f5986) passed **25/26** on [execution-apis #895 at fafca604](https://github.com/ethereum/execution-apis/tree/fafca6049da399233f45ffbc2aa77358394a28ce) and **26/26** with the 1M fixture now in [execution-apis #895 at 9325ebef](https://github.com/ethereum/execution-apis/commit/9325ebeff63df851861d93cb7f66f6ad481fee9a). Geth and Erigon passed both variants. We tested the regenerated file before pushing it and verified the bytes match the published revision. This local Nethermind build is outside the [release matrix](../../../reports/fixtures.md).

| Client | Build | [Original 30M](original/suite.json) | [Candidate 1M](candidate/suite.json) |
| --- | --- | ---: | ---: |
| Geth stable | d3ba1c85 | 26/26 | 26/26 |
| Geth master | 9c1288ed | 26/26 | 26/26 |
| Erigon stable | f18cfaa3 | 26/26 | 26/26 |
| Erigon main | 06e6448f | 26/26 | 26/26 |
| Nethermind PR | ecd5e658 | 25/26 | 26/26 |

Hive rpc-compat ran all 26 trace fixtures, nine testing fixtures and one launch per build. The original run had one failure in 180 cases. The candidate passed 180/180. Both runs included the Amsterdam CREATE fixture. [Reproduction](reproduction.md) · [Machine-readable results](summary.json)

## Accounting versus policy

[The draft](https://github.com/ethereum/execution-apis/blob/fafca6049da399233f45ffbc2aa77358394a28ce/docs-api/docs/trace-notes.md#L366-L382) allows unsigned simulations to lift the execution cap. The [original](original.io) requires lifting it. The [candidate](candidate.io) changes the gas input to 1,000,000 and regenerates balances. The storage contract, input, block and requested trace types stay fixed.

| Request | Entry execution | Entry reservoir | Final execution | Final reservoir |
| --- | ---: | ---: | ---: | ---: |
| 30M, Geth and Erigon | 29,984,984 | 0 | 29,861,288 | 0 |
| 30M, Nethermind | 16,762,200 | 13,222,784 | 16,736,424 | 13,124,864 |
| 1M, all builds | 984,984 | 0 | 861,288 | 0 |

Nethermind places the excess over 2²⁴ in the reservoir. All clients deduct 15,016 intrinsic gas. The frame uses 25,776 execution gas and 97,920 state gas. The SSTORE at pc 14 costs 12,100 execution gas and carries the entire state charge. With an empty reservoir that charge comes out of execution gas. The [separate 30M check](../../../scripts/check_amsterdam_storage.py) verifies the complete frame and all 23 steps under one coherent policy, including zero-field omission. Every response passes.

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
