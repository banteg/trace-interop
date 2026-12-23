# December 23 release matrix

The [freshness check](preflight.json) matched all 13 builds at 14:46:59 UTC on December 23, 2026. Fedora ran all 31 corpora from clean harness commit `84b32db500014ef429abe54126079e4cfbe58727`. The [matrix](matrix.json) records 27,537 exchanges. The [changes report](../../../reports/changes.md) compares these builds with the December 10 matrix and the focused captures previously published alongside it.

## What shipped

- **[Geth v1.17.12](https://github.com/ethereum/go-ethereum/releases/tag/v1.17.12)** at `d3ba1c85` is the first stable release with [#35791](https://github.com/ethereum/go-ethereum/pull/35791). The official release image and upstream master at `9c1288ed` answered all nine methods. All 60 trace responses in [the initial corpus](initial/observations.json.gz) matched between them, including three validation errors. The [Geth report](../../../reports/clients/geth.md) tracks both builds. Master counts toward development progress. The release establishes the stable baseline. Neither counts in the four-client policy vote.
- **[Erigon v3.9.0](https://github.com/erigontech/erigon/releases/tag/v3.9.0)** at `f18cfaa3` includes [#25030](https://github.com/erigontech/erigon/pull/25030) on reward fields, VM operations and unknown blocks. Its [selector](https://github.com/erigontech/erigon/pull/27759) and [Amsterdam reservoir](https://github.com/erigontech/erigon/pull/27656) backports bring #26090 and #27346 to the release branch.
- **[Besu 26.12.1](https://github.com/besu-eth/besu/releases/tag/26.12.1)** at `fd5c6b04` includes #11347, #11352, #11353, #12048 and #12082. Only the development build includes the MCOPY and CALL memory fixes (#11286 and #11350).
- **[Foundry v1.11.0](https://github.com/foundry-rs/foundry/releases/tag/v1.11.0)** at `a8548715` and the other three measured Anvil and Reth builds use evm2-inspectors 1.0.0. [evm2 #876](https://github.com/alloy-rs/evm2/pull/876) merged on December 23. The measured lockfiles all predate its CREATE step cost fix.

The [client fixes tracker](../../../docs/client-fixes.md) distinguishes inclusion from verification. Reth v2.12.1 and Nethermind 2.3.0 remain the selected releases. Nimbus master reports 0.4.5, so use the commit `0ccd0218` to identify it.

## Score changes

The original announcement counted five development builds and reported 125 of 165 agreements, up from 122. Including Geth and Nimbus master in both captures gives **176 of 231**, up from 174. Nethermind gained H06, H09 and H25. Reth gained H13. Besu stable gained H14, H15 and H19. Erigon stable gained H06, H10, H14 and H32.

Both Anvil builds lost H15 on 24 tip-only simulations. [Foundry #19166](https://github.com/foundry-rs/foundry/pull/19166) intentionally prices these calls at the base fee plus the tip to support callers that omit the fee cap. Its merge commit `ef838bd7` is in both new builds and neither previous build. The draft defaults the cap to zero, so this is a policy difference.

Reth 2.12.1 lost H33 on the same image. [Five additional runs](../reth-h33/README.md) returned an empty list three times and the expected error twice. These follow-ups stay outside the score. Nimbus now has eligible evidence for the transaction removal scenario, exposing an H02 difference after restoration.

## Coverage

All requests received replies. The matrix exits nonzero because [Nimbus failed the independent receipt check](reinclude/summary.json). After switching A → B → A, the public head identified block 6 on A (`0x05bc0a7b…`), while the receipt still named block 6 on B (`0xd7e70d24…`). This repeats the [December 14 check](../../2026-12-14/nimbus/README.md). All 21 exchanges for that build and scenario remain available but ineligible. The other ten builds passed this control. Nimbus passed the separate [transaction removal scenario setup](reorg-safe/summary.json).

## Upstream replay

**Two of five stable releases passed every fixture.** Geth and Erigon each passed 26 of 26 on stable and development. Nethermind passed 22 on stable and 23 on development. Both Reth builds passed 22 and both Besu builds passed 11. All ten builds launched and ran every comparison. The Geth and Erigon builds also agree on all 33 decisions in the broader assessment.

[Unmodified Hive](../fixtures/summary.json) replayed the 26 pinned execution-apis fixtures on ten builds. Anvil uses a separate replica runner and the pinned Hive adapter does not enable trace on Nimbus. The [fixture table](../../../reports/fixtures.md) lists exact comparisons. The [decision matrix](../../../decisions/README.md) covers additional inputs and applies the draft’s permitted alternatives.

## Reproduce

Use the [Fedora capture instructions](../../../docs/usage.md#run-the-matrix) on Linux with Docker. The [lock](clients.lock.json) pins the images and the master source build. Rebuild that local image from its recorded source and base if absent. Run the replay separately even if the matrix returns a nonzero status. Preserve both the failed setup control and the eligible captures.

```sh
uv run --locked python scripts/run_matrix.py --reproduce-lock evidence/2026-12-23/eval/clients.lock.json --output runs/reproduction
uv run --locked python scripts/replay_fixtures.py --lock evidence/2026-12-23/eval/clients.lock.json --output runs/reproduction-fixtures
```

[Validation](validation.json) records 552 passing tests, nine method schemas and a reproducible report rebuild. The [check log](check.log.gz) uses `.` for the checkout path.
