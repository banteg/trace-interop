# Trace API: what would change?

The clients already share much of the `trace_*` API. These reports show where adopting the [draft specification](https://github.com/banteg/execution-apis/tree/9325ebeff63df851861d93cb7f66f6ad481fee9a) would change their behavior. Start with your client, then use the examples and source links to review a proposed change.

Published builds checked at **2026-12-23T14:46:59.056295+00:00**. [Freshness preflight](../evidence/2026-12-23/eval/preflight.json) · [Build lock](../evidence/2026-12-23/eval/clients.lock.json). All corpora use this snapshot; later upstream changes require a new capture.

For verdicts that changed since the last capture, see [changes since the previous matrix](changes.md).

## Progress

Across the Besu, Erigon, Nethermind, Reth, Anvil, Geth and Nimbus development builds, **176 of 231** client decisions agree with the draft (+2 since the previous capture). Submitted fixes cover 7 more. Of the **34 differences without a complete fix**, 17 have partial fixes and 17 have no pending fix tracked. 7 agreements are in development builds but not yet in a stable release.

![Development outcomes and stable agreement by client](progress.svg)

| Client | Build | ✅ Agree | 🛠️ Fix submitted | ⚠️ No fix · converged | ⚠️ No fix · under review | ❔ Policy open | ⚪ Not fully measured | In dev, not stable | Fix PRs merged / open |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [Besu](clients/besu.md) | 26.12-develop · 7c0b3058 | 20 | 2 | 11 | 0 | 0 | 0 | 0 | 25 / 5 |
| [Erigon](clients/erigon.md) | 3.10.0-dev · 06e6448f | 33 | 0 | 0 | 0 | 0 | 0 | 0 | 32 / 0 |
| [Nethermind](clients/nethermind.md) | 2.4.0-preview · e891d126 | 29 (+3) | 0 | 4 | 0 | 0 | 0 | 4 | 55 / 2 |
| [Reth](clients/reth.md) | 2.12.1 · 9932dde7 | 27 (+1) | 0 | 6 | 0 | 0 | 0 | 3 | 30 / 10 |
| [Anvil](clients/anvil.md) | 1.11.0-nightly · e0d6316a | 16 (-1) | 1 | 2 | 0 | 0 | 14 | 0 | 20 / 5 |
| [Geth](clients/geth.md) | 1.17.13-unstable · 9c1288ed | 33 | 0 | 0 | 0 | 0 | 0 | 0 | 3 / 0 |
| [Nimbus](clients/nimbus.md) | 0.4.5 · 0ccd0218 | 18 (-1) | 4 | 11 | 0 | 0 | 0 | — | 10 / 3 |

The chart splits development agreements into those shared with stable and those seen only in development. Differences include unavailable methods. Unmeasured covers the remaining decisions. A dash marks an absent release. Each score shows gains and losses since the previous capture of that channel. The table groups development results by fix status. “No fix” includes partial fixes. “Converged” and “under review” refer to the decision’s policy status. “In dev, not stable” counts agreements that the stable release does not share yet. Fix PRs include upstream changes in client libraries and exclude closed PRs. Anvil replays compatible fixture chains, so its fork-transition and reorg scenarios stay unmeasured. [Status key](technical.md#test-status-key) · [Policy status](../decisions/README.md#status-key)

### Reference implementations

[Geth](clients/geth.md) and [Nimbus](clients/nimbus.md) follow the draft. Both master builds count toward progress. Their agreement does not add independent policy votes. Nimbus has no trace-enabled stable release in this matrix.

## Finish lines

The project has three finish lines, measured separately. The progress count above is none of them: it counts each client’s decisions one by one, on the cases that were captured.

| Finish line | Reached when | Now |
| --- | --- | --- |
| **Standardized** | The specification is accepted, with a reviewed contract and upstream fixtures anyone can regenerate. | 33 of 33 decisions have a converged policy; [execution-apis #895](https://github.com/ethereum/execution-apis/pull/895) is open. |
| **Implemented** | Every mandatory rule has an executable check, and the development builds of Besu, Erigon, Nethermind and Reth pass it. | 5 of 33 decisions are [harmonized](../decisions/README.md#status-key) on the development builds. The [coverage backlog](../docs/coverage-backlog.md) identifies remaining gaps and excluded runs. |
| **Shipped** | Stable releases pass the contract and the upstream Hive suite, with their remaining limits documented. | 5 of 33 decisions are harmonized on the stable releases. 2 of 5 replayed stable releases pass all 26 [upstream fixtures](fixtures.md). |

## Start with your client

| Client | Main review areas |
| --- | --- |
| [Anvil](clients/anvil.md) | Both builds execute tip-only simulations that the draft rejects. CREATE step costs and filter tags still differ. Anvil replays compatible chains outside Hive, leaving fork transitions, pruning and reorgs unmeasured. |
| [Besu](clients/besu.md) | Version 26.12.1 catches up with development on override handling and one-hop delegation. The development build also passes all 23 targeted MCOPY and CALL memory checks. Other VM costs and block-start system operations still differ. |
| [Erigon](clients/erigon.md) | Version 3.9.0 joins development at 33 of 33 measured decisions. The release closes the gaps on noncanonical selectors, override validation and the Amsterdam state gas reservoir. |
| [Geth](clients/geth.md) | Version 1.17.12 is the first stable release with the nine trace methods. Stable and master agree on all 33 measured decisions, including the 160-block history scenario. Both are reference builds. |
| [Nethermind](clients/nethermind.md) | Development fixes invalid BLS input, removed transactions and the corresponding malformed replay response. The December 23 build agrees on 29 decisions. Conflicting data and input fields and Amsterdam frame and VM gas accounting still differ. In a separate run, PR #16757 passed all 27 tracked Amsterdam gas cases. |
| [Nimbus](clients/nimbus.md) | The chart measures December 23. Later master builds restore transaction lookups after both reorgs, replay the beacon root and parent hash reads correctly, omit the genesis reward and return 4444 for pruned state. Build 3c5b9161 also reports unknown blocks as -32001. |
| [Reth](clients/reth.md) | The nightly enforces the signed transaction gas cap. Both builds still pair a pending header with the latest balance and reject the four permitted filter tags. The unchanged 2.12.1 release gave different responses across captures for a displaced block hash. |

## Decisions to review

The largest API choices are [tree-path lookup](decisions/H02.md), [address-filter composition](decisions/H03.md), and [failed-frame results](decisions/H09.md). Other rows concern missing information or inconsistent execution/reporting. All recommendations remain proposals for client review.

| Question | Status | Proposed behavior |
| --- | --- | --- |
| [How does trace_get select a frame?](decisions/H02.md) | 🤝 Converged | Follow one tree path; return one object or null. An empty path selects the root. |
| [How do address filters combine?](decisions/H03.md) | 🤝 Converged | OR within each list, AND between sender and recipient lists. |
| [Where does an unbounded filter start?](decisions/H30.md) | ✅ Harmonized · stable | Default both omitted bounds to latest; historical searches specify fromBlock. |
| [What block does trace_callMany use by default?](decisions/H31.md) | ✅ Harmonized · stable | Accept an omitted block and use latest, matching trace_call. |
| [Which tags and pending state can trace methods use?](decisions/H32.md) | 🤝 Converged | Resolve mined-block tags; agree pending state and localization per method. |
| [What survives a failed call?](decisions/H09.md) | 🤝 Converged | Keep the error on that frame and preserve revert bytes and measured gas when available. |
| [Which precompile frames are visible?](decisions/H29.md) | 🤝 Converged | Keep root frames and nested frames with nonzero value; omit zero-value nested frames. |
| [Signed transaction execution validity](decisions/H13.md) | 🤝 Converged | Validate against the selected state, including nonce, funds and gas. Keep pool policies separate; reject each invalid transaction for its own violation. |

[Status definitions](../decisions/README.md#status-key). Policy direction is distinct from verified implementation on the captured builds.

[All decisions](../decisions/README.md) · [Method availability](decisions/H01.md)

[Client fixes](../docs/client-fixes.md) · [Client source guide](sources.md) · [Run a case](../docs/usage.md) · [Builds, coverage and raw results](technical.md) · [Consistency laws](laws.md) · [Spec decision tables](spec-tables.md) · [Upstream fixtures](fixtures.md) · [Standardization discussion](https://github.com/ethereum/execution-apis/issues/890)
