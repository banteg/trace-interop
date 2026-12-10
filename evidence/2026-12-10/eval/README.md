# Eval: published client matrix — 2026-12-10

The twenty-one-corpus suite captured **23,628 RPC exchanges** against twelve immutable builds. Its [live freshness preflight](preflight.json) passed at **2026-12-10T14:35:02Z**. Every lock entry matched its published image, and the Geth build matched the head of upstream `master`.

All captures ran on Fedora from harness commit `ac79f278`, the first to capture Nimbus. The matrix wrote its output under the clone's ignored `runs/` folder, so every manifest records `source_dirty: false`.

## Builds

**Nimbus is new.** nimbus-eth1 merged the nine methods as [#4993](https://github.com/status-im/nimbus-eth1/pull/4993) on 2026-12-05, behind `--rpc-api:trace`, and has not released them. The matrix captures the published `statusim/nimbus-eth1:master` image at `e2f4acfe` through Hive, with `trace` added to the adapter's API list. The implementation follows the decisions here, so Nimbus is reported beside Geth: outside the progress totals, harmonization and positions. Master reports the version of the last release, 0.4.5, so the commit identifies the build.

One stable release is new:

- **Reth 2.12.1** · `749867fe` replaces 2.11.0. It pins Alloy 2.6, so an empty or null trace_filter address list is unrestricted (Alloy #4257) and a `blockHash` selects its block (Alloy #4274).

Erigon 3.8.3, Nethermind 2.3.0, Besu 26.11.3 and Foundry 1.10.1 are unchanged. The development builds moved:

- **Erigon** main `6eb5bc7c` reports `stateGasReservoir` on call actions (#27346) and rejects unknown members of the override wrapper (#27205).
- **Nethermind** master `167b641f` writes no slots for a deleted account (#16756).
- **Besu** develop `af034515` adds #12048, which stops reporting a halting precompile's error bytes, and #12082, which closes the open frames of a step-capped trace.
- **Reth** nightly `94cda3c9`, **Anvil** nightly `ebcdcce9` and **Geth** master `a136837b`.

Uptake is recorded in the generated [fix catalog](../../../docs/client-fixes.md), and every build's source revision in [locks/source-revisions.json](../../../locks/source-revisions.json).

## Capture completeness

19 of 21 corpora are complete. The other two are incomplete for Nimbus alone; every other build answered every request.

- **`a`:** a trace_filter with `count: -1` ends the Nimbus node with an unhandled `RangeDefect` ("value out of range: -1 notin 0 .. 9223372036854775807"). The 36 requests from that one on found no node to answer and are left unjudged.
- **`reorg-safe`:** Nimbus accepts the forkchoice update back to the earlier head as VALID, but `eth_getBlockByNumber("latest")` keeps reporting the abandoned head, so the scenario setup stops and its cases are not eligible for Nimbus.

The late-failure bundle of `fee-policy` is complete: both Nethermind builds again send status 200 and about 3.6 MB of the first call's trace before resetting the connection, a demonstrated abort.

## Measurement changes since the previous eval

The previous eval was published as 132 of 165. Between the two evals the 2026-12-06 coverage batch added block-hash selectors, reorg lookups, pruned history on four clients and an Amsterdam chain, and a declared case that a build never ran now holds its decision back. With those cases the previous builds agreed on **123 of 165**, which is the figure this eval follows. The [changes page](../../../reports/changes.md) compares the two matrices only, so it lists the verdicts those cases settle as test coverage.

Two cases are new in this eval: `probes-prague/override-unknown-member` and its trace_callMany twin send an override object whose only member is a misspelled `stateOverride`. The draft's schema does not admit it, so the request is rejected (-32602 recommended) and never traced without the override. No verdict changes: Erigon 3.8.3, Besu 26.11.3 and Nimbus trace the call without it, and H14 already differed for all three.

Nimbus's rejection wordings for a signed transaction ("account nonce mismatch", "not enough cash", "not enough gas to perform calculation") are recognised as the violations they name.

## Measured changes

Against the published 123, five verdicts change, all from client builds. Across the five development builds **125 of 165** decisions agree.

**Erigon main agrees on all 33 decisions,** the first build besides Geth to do so. #27346 adds `stateGasReservoir` to call actions (H10). 3.8.3 stays at 29.

**Nethermind master goes from 26 to 27.** #16756 makes H26 agree. 2.3.0 stays at 26.

**Reth 2.12.1 agrees on 26 decisions, where 2.11.0 agreed on 23.** The Alloy pin makes H04 and H33 agree and unblocks the filter cases of H23. The nightly stays at 27; H06 is the decision the release lacks, since it still answers pruned history from inside block execution with -32603 (#27378).

**Besu stays at 18 on 26.11.3 and 20 on develop.** #12082 is in the develop build. No captured case caps a trace's steps, so nothing here measures it.

**Foundry stays at 18 on both builds, and Geth at 32.**

| Release | Agrees on | Previous release |
| --- | --- | --- |
| Erigon 3.8.3 | 29 | 29 |
| Nethermind 2.3.0 | 26 | 26 |
| Reth 2.12.1 | 26 | 23 |
| Besu 26.11.3 | 18 | 18 |
| Foundry 1.10.1 | 18 | 18 |

Previous-release counts are the previous matrix with the 2026-12-06 coverage, assessed as this one is.

## Nimbus

Nimbus master agrees on **14 of 33** decisions, differs on 14 and is not fully measured on 5, because of the crash above. Its [client page](../../../reports/clients/nimbus.md) lists every difference. The larger groups:

- no state gas members from Amsterdam (H10, H20, H21);
- fee pricing and funding of unsigned calls, and positional overrides that are dropped where they must apply or be rejected (H15, H14);
- replay that skips the block's pre-transaction system calls, so a beacon-root read returns the previous value (H28, H16);
- a reward record for the genesis block (H05);
- reversed and implicit trace_filter ranges answered with `[]`, and `blockHash` accepted beside a range (H06, H30, H33);
- `pending` evaluated as latest (H32);
- no frame for a call or creation that fails its precheck (H09, H29).

The PR reported 60 byte-identical responses on the initial corpus. That corpus is 76 of the 1,987 requests Nimbus was sent here.

## Upstream fixtures

The [fixture replay](fixtures/summary.json) ran the draft's own 25 `trace_*` fixtures (execution-apis `06461c88`) through unmodified Hive `3d79c094` against the nine Hive-hosted builds whose adapter serves the namespace, from harness commit `ac79f278`. Hive compares each response exactly. The results are published as [reports/fixtures.md](../../../reports/fixtures.md).

| Build | Passed | Fails |
| --- | --- | --- |
| Geth master | 25 | |
| Erigon main | 25 | |
| Erigon 3.8.3 | 23 | the Amsterdam state gas call and the raw transfer |
| Nethermind master | 23 | those two |
| Nethermind 2.3.0 | 22 | those two and the self-destruct storage bundle (#16624, fixed on master by #16756) |
| Reth 2.12.1, nightly | 22 | those two and the creation vmTrace (evm2 #876) |
| Besu 26.11.3, develop | 11 | fourteen fixtures |

Nimbus is not in the replay: Hive's Nimbus adapter does not enable `trace` at that revision, and the replay uses Hive unmodified.

## Reproduction and validation

On Linux with Docker, from capture source commit `ac79f278`:

```sh
uv run python scripts/run_matrix.py --reproduce-lock evidence/2026-12-10/eval/clients.lock.json --output runs/reproduction
uv run python scripts/replay_fixtures.py --lock evidence/2026-12-10/eval/clients.lock.json --output runs/reproduction-fixtures
```

If the local Geth image is missing, rebuild it from its recorded clean source following [the usage guide](../../../docs/usage.md).

[validation.json](validation.json) records the checks run against the selected evidence and the generated assessment. [Cleanup verification](cleanup.json) records what was removed.
