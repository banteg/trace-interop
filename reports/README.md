# Trace API: what would change?

The clients already share much of the `trace_*` API. These reports show where adopting the [draft specification](https://github.com/banteg/execution-apis/tree/fafca6049da399233f45ffbc2aa77358394a28ce) would change their behavior. Start with your client, then use the examples and source links to review a proposed change.

Published builds checked at **2026-12-10T14:35:02.208047+00:00**. [Freshness preflight](../evidence/2026-12-10/eval/preflight.json) · [Build lock](../evidence/2026-12-10/eval/clients.lock.json). All corpora use this snapshot; later upstream changes require a new capture.

For verdicts that changed since the last capture, see [changes since the previous matrix](changes.md).

## Progress

Across the Besu, Erigon, Nethermind, Reth and Anvil development builds, **122 of 165** client decisions agree with the draft (-1 since the previous capture). Submitted fixes cover 6 more. Of the **23 differences without a complete fix**, 15 have partial fixes and 8 have no pending fix tracked. 9 agreements are in development builds but not yet in a stable release.

![Decision outcomes per client development build](progress.svg)

| Client | Build | ✅ Agree | 🛠️ Fix submitted | ⚠️ No fix · converged | ⚠️ No fix · under review | ❔ Policy open | ⚪ Not fully measured | In dev, not stable | Fix PRs merged / open |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [Besu](clients/besu.md) | 26.12-develop · af034515 | 20 | 2 | 11 | 0 | 0 | 0 | 3 | 25 / 5 |
| [Erigon](clients/erigon.md) | 3.10.0-dev · 6eb5bc7c | 33 (+1) | 0 | 0 | 0 | 0 | 0 | 4 | 32 / 0 |
| [Nethermind](clients/nethermind.md) | 2.4.0-preview · 167b641f | 26 | 3 | 4 | 0 | 0 | 0 | 1 | 55 / 2 |
| [Reth](clients/reth.md) | 2.12.1 · 94cda3c9 | 26 (-1) | 0 | 7 | 0 | 0 | 0 | 1 | 29 / 11 |
| [Anvil](clients/anvil.md) | 1.10.2-nightly · ebcdcce9 | 17 (-1) | 1 | 1 | 0 | 0 | 14 | 0 | 19 / 6 |

Each client has one outcome per decision on its development build. “No fix” includes partial fixes. “Converged” and “under review” refer to the decision’s policy status. “In dev, not stable” counts agreements that the stable release does not share yet. Fix PRs are upstream PRs attributed to the client, including its libraries; closed PRs are excluded. Geth and Nimbus are captured from master, where the namespace is merged and unreleased; both follow the draft and are not counted. Anvil, Foundry’s development node, is captured by replaying the fixture chains, so its fork-transition and reorg scenarios stay unmeasured. [Status key](technical.md#test-status-key) · [Policy status](../decisions/README.md#status-key)

## Finish lines

The project has three finish lines, measured separately. The progress count above is none of them: it counts each client’s decisions one by one, on the cases that were captured.

| Finish line | Reached when | Now |
| --- | --- | --- |
| **Standardized** | The specification is accepted, with a reviewed contract and upstream fixtures anyone can regenerate. | 33 of 33 decisions have a converged policy; [execution-apis #895](https://github.com/ethereum/execution-apis/pull/895) is open. |
| **Implemented** | Every mandatory rule has an executable check, and the development builds of Besu, Erigon, Nethermind and Reth pass it. | 5 of 33 decisions are [harmonized](../decisions/README.md#status-key) on the development builds. The [coverage backlog](../docs/coverage-backlog.md) identifies remaining gaps and excluded runs. |
| **Shipped** | Stable releases pass the contract and the upstream Hive suite, with their remaining limits documented. | 5 of 33 decisions are harmonized on the stable releases. 0 of 4 replayed stable releases pass all 26 [upstream fixtures](fixtures.md). |

## Start with your client

| Client | Main review areas |
| --- | --- |
| [Anvil](clients/anvil.md) | Foundry’s development node replays eligible fixtures outside Hive. The measured builds still differ on CREATE gas and block tags. Missing fork transitions, pruning and reorgs limit coverage. The evm2 work is shared with Reth. |
| [Besu](clients/besu.md) | The measured development build fixes repeated calls and root precompile output. A later build (eff17528) passes the MCOPY and CALL memory cases. It still loses the withdrawal in a range filter and misses SELFDESTRUCT address matches. Other differences include PoS rewards, failed frames and Amsterdam gas. |
| [Erigon](clients/erigon.md) | The development build agrees on every measured decision, including the signed Amsterdam transactions. The stable build still differs on noncanonical selectors, an invalid override member and the state gas reservoir on call frames. Keep these cases in the release check. |
| [Geth](clients/geth.md) | Upstream master agrees on all measured decisions, including the 160-block pruning scenario, and passes the upstream fixtures. This is development evidence. The earlier draft branch and release builds do not contribute to this result. |
| [Nethermind](clients/nethermind.md) | Both measured builds enforce the signed gas cap and differ on the BLS failure label, removed transactions and Amsterdam gas. A separate December 20 preview reports Built-in failed for invalid BLS input and returns null for removed transactions. |
| [Nimbus](clients/nimbus.md) | The December 10 build lost one trace_filter reply and failed to restore the head in both reorg scenarios. A separate December 14 development build returned -32602 for a negative count and restored both heads. Receipts by transaction hash still missed a restored transaction or pointed to the displaced branch. A December 21 build fixes the stack values for truncated PUSH instructions. |
| [Reth](clients/reth.md) | The pinned builds pair a pending header with the latest balance, reject all four permitted filter tags and execute one gas above the configured cap. A separate December 11 nightly with #29128 enforces the cap. Alloy #4669 and evm2 #1259 propose Amsterdam state gas support. The CREATE cost fix in evm2 #876 is separate. |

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
