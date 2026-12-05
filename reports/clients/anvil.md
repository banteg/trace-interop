# Anvil: changes to review

Foundry’s development node, captured by replaying each chain instead of through Hive. Foundry 1.8.5 · 51a52c59 shipped ten trace-interop fixes (#17301–#17304, #17306, #17307, #17309–#17312): tree-path trace_get, missing blocks and replays, replay transaction hashes, mined traces without nested precompile frames, EIP-3607 rejection for signed raw transactions, conflicting call fields, pending in block trace methods, and the fee-free, cap-only and omitted-gas call environment. With revm-inspectors 0.44.1 (#17226) it also carries the reverted-CREATE results, failure labels and vmTrace fixes. 1.8.6 · 6bad0a66 carried the same fixes and agreed on 18 decisions; it accepted integer trace_get indices, executed calls priced below the base fee and could not set a parent beacon root, so the mined-probes chain was not replayed on it. 1.9.0 · 6056c584 added #17305, #17308, #17419 (by figtracer) and #17777, the draft's pinned -32001 for an unknown block (H06): it replayed mined-probes and agreed on 28 decisions. 1.10.0 · 083e2299 and the nightly 1.10.1-nightly · 50d75f19 replace revm and revm-inspectors with evm2 and take Alloy 2.6.1: the post-Cancun self-destruct-to-self payload is reported (H23, H26) and null filter address lists are omitted (H04, Alloy #4257). Both agreed on 30 decisions as then measured. With evm2 they share Reth’s vmTrace CREATE cost, which leaves out the forwarded gas (H20, evm2 #876); they still lack the trace_filter block tags (H32, Alloy #4442), and they parsed the trace_filter blockHash member but ignored it (H33). 1.10.1 · 7c15a1dd and the nightly 1.10.2-nightly · ff1ee578 select the block the member names (#17360, by figtracer). Since 2026-12-05 a declared case a build never ran holds its decision back, and Anvil is not captured on the fork-transition, reorg and pruned chains: eleven decisions that agree on its captured cases, H33 among them, are partially assessed, and both builds agree on 20.

[All clients](../README.md) · [Client fixes](../../docs/client-fixes.md) · [Source guide](../sources.md)

**Progress on 1.10.2-nightly · ff1ee578** (of 33 decisions): ✅ 20 agree · 🛠️ 1 fix submitted · ⚠️ 1 with no fix yet (1 on converged decisions) · ⚪ 11 not fully measured. Upstream fix PRs: 19 merged, 4 open ([client fixes](../../docs/client-fixes.md)).

![Anvil decisions by outcome, with fix PRs](anvil-work.svg)

Each decision on the development build, grouped as in the [progress chart](../README.md#progress), with the client’s fix PRs ([client fixes](../../docs/client-fixes.md)), styled by stage as its legend shows: in the measured development build, merged but not in that build yet, or open, with a dashed edge when a PR covers only part of the decision.

| Tested version | Commit | Commit date (UTC) | Tested (UTC) |
| --- | --- | --- | --- |
| `1.10.1` | [`7c15a1dd`](https://github.com/foundry-rs/foundry/commit/7c15a1dd0ca75f2b4d6d7961ac55aacbe5cf6378) | 2026-11-26 | [2026-12-05](../../evidence/2026-12-05/eval/initial/manifest.json) |
| `1.10.2-nightly` | [`ff1ee578`](https://github.com/foundry-rs/foundry/commit/ff1ee578073c301ffef8b8c69eb8e2a15856d052) | 2026-12-05 | [2026-12-05](../../evidence/2026-12-05/eval/initial/manifest.json) |

Code links use the tested development sources (master for Geth). These are proposed changes for the tested builds. “Checked cases agree” refers to the linked examples, not every behavior of a method. [Test status key](../technical.md#test-status-key).

## Changes to discuss

| Behavior | 1.10.1 · 7c15a1dd | 1.10.2-nightly · ff1ee578 | Proposed change |
| --- | --- | --- | --- |
| [vmTrace step timing and deltas](../decisions/H20.md)<br>1.8.3 locks revm-inspectors 0.43.0 (whole-memory `mem`, pre-operation `used`, no `store`). 1.8.4 and the nightly 328811cb ship 0.44.1 (#532): memory and subs follow execution, MLOAD reports its memory, there is no synthetic STOP, and a call that fails its precheck has no `sub`. The nightly 32624734 replays mined-probes through #17305 and agrees there too. 1.9.0 · 6056c584 includes #17305 and replays mined-probes too. 1.10.0 · 083e2299 and the nightly 50d75f19 run evm2: the CREATE in call-tree-vmTrace costs 32,002 where Erigon, Nethermind and the Geth draft report 480,269, as on Reth. | 🛠️ Fix submitted: [evm2 #876](https://github.com/alloy-rs/evm2/pull/876)<br>[Call tree vmtrace](../cases/initial/call-tree-vmTrace.md) | 🛠️ Fix submitted: [evm2 #876](https://github.com/alloy-rs/evm2/pull/876)<br>[Call tree vmtrace](../cases/initial/call-tree-vmTrace.md) | Take evm2#876, which adds the gas forwarded to a CREATE or CREATE2 to its vmTrace `cost`. Checked requirements: At every VM depth, every pc lies inside the code, PUSH matches bytecode, each step deducts its cost and a call or creation also receives its child leftover or, entering no frame, includes the gas it forwarded, subtraces appear only on calls and creations, MLOAD mem is its loaded word, call mem is the output window or the copied return data, and RETURN/REVERT report no mem.<br>[VM trace builder (evm2-inspectors 0.1.0 at 35aa3280)](https://github.com/alloy-rs/evm2/blob/6ebb43443d0c93853dd94d1b9cfd6a5ee6a97e69/crates/inspectors/src/tracing/builder/parity.rs#L235) |
| [Trace block tags and pending state](../decisions/H32.md)<br>The linked case differs from the proposed behavior. | ⚠️ Differs · [Alloy #4442](https://github.com/alloy-rs/alloy/pull/4442) (partial fix) · [Alloy #4588](https://github.com/alloy-rs/alloy/pull/4588) (partial fix) · [Foundry #18753](https://github.com/foundry-rs/foundry/pull/18753) (partial fix)<br>2 unassessed cases: Declared case not captured for this build.<br>[Filter earliest](../cases/h30/filter-earliest.md) | ⚠️ Differs · [Alloy #4442](https://github.com/alloy-rs/alloy/pull/4442) (partial fix) · [Alloy #4588](https://github.com/alloy-rs/alloy/pull/4588) (partial fix) · [Foundry #18753](https://github.com/foundry-rs/foundry/pull/18753) (partial fix)<br>2 unassessed cases: Declared case not captured for this build.<br>[Filter earliest](../cases/h30/filter-earliest.md) | The safe tag resolves to the fixture safe head, block 48. The earliest tag resolves like explicit block 0 on this fixture.<br>[Batched call block default](https://github.com/foundry-rs/foundry/blob/ff1ee578073c301ffef8b8c69eb8e2a15856d052/crates/anvil/src/eth/api.rs#L4513) |

## Open policy observations

These results record behavior whose policy is unresolved. Passing a checked part of a topic does not settle the remaining choices.

| Build | Decision | Observed | Example |
| --- | --- | --- | --- |
| 1.10.1 · 7c15a1dd | [Raw-transaction block argument](../decisions/H12.md) | 6 extension cases. Selector block 0x0 by number: honored: the block 0x0 post-state, sender nonce 0. Selector latest: honored: the latest (block 0x30) post-state in the head (block 0x30) environment. Selector block 0x19 by number: honored: the block 0x19 post-state in the block 0x19 environment. Selector block 0x19 by hash: honored: the block 0x19 post-state in the block 0x19 environment. Selector block 0x19 as an EIP-1898 object: honored: the block 0x19 post-state in the block 0x19 environment. Selector pending: honored: the latest (block 0x30) post-state in the pending block 0x31 environment. | [Raw valid](../cases/initial/raw-valid.md) · [Raw state hash](../cases/raw-selector/raw-state-hash.md) |
| 1.10.2-nightly · ff1ee578 | [Raw-transaction block argument](../decisions/H12.md) | 6 extension cases. Selector block 0x0 by number: honored: the block 0x0 post-state, sender nonce 0. Selector latest: honored: the latest (block 0x30) post-state in the head (block 0x30) environment. Selector block 0x19 by number: honored: the block 0x19 post-state in the block 0x19 environment. Selector block 0x19 by hash: honored: the block 0x19 post-state in the block 0x19 environment. Selector block 0x19 as an EIP-1898 object: honored: the block 0x19 post-state in the block 0x19 environment. Selector pending: honored: the latest (block 0x30) post-state in the pending block 0x31 environment. | [Raw valid](../cases/initial/raw-valid.md) · [Raw state hash](../cases/raw-selector/raw-state-hash.md) |

## Assessment gaps

| Decision | Build | Reason | Example |
| --- | --- | --- | --- |
| [Filter composition and mode](../decisions/H03.md) | 1.10.1 · 7c15a1dd | 2 unassessed cases: Declared case not captured for this build. | [Rewards window](../cases/probes-forks/rewards-window.md) · [Sender skip](../cases/probes-forks/sender-skip.md) |
| [Filter composition and mode](../decisions/H03.md) | 1.10.2-nightly · ff1ee578 | 2 unassessed cases: Declared case not captured for this build. | [Rewards window](../cases/probes-forks/rewards-window.md) · [Sender skip](../cases/probes-forks/sender-skip.md) |
| [Post-merge reward records](../decisions/H05.md) | 1.10.1 · 7c15a1dd | 5 unassessed cases: Declared case not captured for this build. | [Withdrawal filter 52](../cases/fork-followup/withdrawal-filter-52.md) · [Genesis block](../cases/probes-forks/genesis-block.md) |
| [Post-merge reward records](../decisions/H05.md) | 1.10.2-nightly · ff1ee578 | 5 unassessed cases: Declared case not captured for this build. | [Withdrawal filter 52](../cases/fork-followup/withdrawal-filter-52.md) · [Genesis block](../cases/probes-forks/genesis-block.md) |
| [Missing transactions and paths](../decisions/H06.md) | 1.10.1 · 7c15a1dd | 5 unassessed cases: Declared case not captured for this build. | [Range reversed](../cases/probes-forks/range-reversed.md) · [Old block](../cases/pruned/old-block.md) |
| [Missing transactions and paths](../decisions/H06.md) | 1.10.2-nightly · ff1ee578 | 5 unassessed cases: Declared case not captured for this build. | [Range reversed](../cases/probes-forks/range-reversed.md) · [Old block](../cases/pruned/old-block.md) |
| [Failed frame results and error labels](../decisions/H09.md) | 1.10.1 · 7c15a1dd | 1 unassessed case: Declared case not captured for this build. | [Depth limit](../cases/probes-forks/depth-limit.md) |
| [Failed frame results and error labels](../decisions/H09.md) | 1.10.2-nightly · ff1ee578 | 1 unassessed case: Declared case not captured for this build. | [Depth limit](../cases/probes-forks/depth-limit.md) |
| [Invalid parameters and rejected calls](../decisions/H14.md) | 1.10.1 · 7c15a1dd | 22 unassessed cases: Declared case not captured for this build. | [Filter case variant member](../cases/probes-forks/filter-case-variant-member.md) · [Filter null fromblock](../cases/probes-forks/filter-null-fromBlock.md) |
| [Invalid parameters and rejected calls](../decisions/H14.md) | 1.10.2-nightly · ff1ee578 | 22 unassessed cases: Declared case not captured for this build. | [Filter case variant member](../cases/probes-forks/filter-case-variant-member.md) · [Filter null fromblock](../cases/probes-forks/filter-null-fromBlock.md) |
| [Special-action address matching](../decisions/H23.md) | 1.10.1 · 7c15a1dd | 4 unassessed cases: Declared case not captured for this build. | [Rewards intersection](../cases/probes-forks/rewards-intersection.md) · [Rewards intersection default](../cases/probes-forks/rewards-intersection-default.md) |
| [Special-action address matching](../decisions/H23.md) | 1.10.2-nightly · ff1ee578 | 4 unassessed cases: Declared case not captured for this build. | [Rewards intersection](../cases/probes-forks/rewards-intersection.md) · [Rewards intersection default](../cases/probes-forks/rewards-intersection-default.md) |
| [Account deletion across Cancun](../decisions/H26.md) | 1.10.1 · 7c15a1dd | 2 unassessed cases: Declared case not captured for this build. | [Destroy trace 55](../cases/fork-followup/destroy-trace-55.md) · [Destroy trace 56](../cases/fork-followup/destroy-trace-56.md) |
| [Account deletion across Cancun](../decisions/H26.md) | 1.10.2-nightly · ff1ee578 | 2 unassessed cases: Declared case not captured for this build. | [Destroy trace 55](../cases/fork-followup/destroy-trace-55.md) · [Destroy trace 56](../cases/fork-followup/destroy-trace-56.md) |
| [Filter execution across fork boundaries](../decisions/H27.md) | 1.10.1 · 7c15a1dd | 3 unassessed cases: Declared case not captured for this build. | [Filter across 36](../cases/forks/filter-across-36.md) · [Filter across 56](../cases/forks/filter-across-56.md) |
| [Filter execution across fork boundaries](../decisions/H27.md) | 1.10.2-nightly · ff1ee578 | 3 unassessed cases: Declared case not captured for this build. | [Filter across 36](../cases/forks/filter-across-36.md) · [Filter across 56](../cases/forks/filter-across-56.md) |
| [Historical state at system-operation boundaries](../decisions/H28.md) | 1.10.1 · 7c15a1dd | 8 unassessed cases: Declared case not captured for this build. | [Beacon call 55](../cases/fork-followup/beacon-call-55.md) · [Beacon call 56](../cases/fork-followup/beacon-call-56.md) |
| [Historical state at system-operation boundaries](../decisions/H28.md) | 1.10.2-nightly · ff1ee578 | 8 unassessed cases: Declared case not captured for this build. | [Beacon call 55](../cases/fork-followup/beacon-call-55.md) · [Beacon call 56](../cases/fork-followup/beacon-call-56.md) |
| [Precompile call-frame inclusion](../decisions/H29.md) | 1.10.1 · 7c15a1dd | 1 unassessed case: Declared case not captured for this build. | [Depth limit](../cases/probes-forks/depth-limit.md) |
| [Precompile call-frame inclusion](../decisions/H29.md) | 1.10.2-nightly · ff1ee578 | 1 unassessed case: Declared case not captured for this build. | [Depth limit](../cases/probes-forks/depth-limit.md) |
| [Single-block hash selection in trace_filter](../decisions/H33.md) | 1.10.1 · 7c15a1dd | 6 unassessed cases: Declared case not captured for this build. | [After/filter hash a](../cases/reorg-safe/after/filter-hash-a.md) · [After/filter hash b](../cases/reorg-safe/after/filter-hash-b.md) |
| [Single-block hash selection in trace_filter](../decisions/H33.md) | 1.10.2-nightly · ff1ee578 | 6 unassessed cases: Declared case not captured for this build. | [After/filter hash a](../cases/reorg-safe/after/filter-hash-a.md) · [After/filter hash b](../cases/reorg-safe/after/filter-hash-b.md) |

<details><summary>✅ Behaviors with no difference in the checked cases</summary>

| Behavior | Examples |
| --- | --- |
| [trace_get selector and return shape](../decisions/H02.md) | [_reference/block/0x30](../cases/a/_reference/block/0x30.md) · [Block 2](../cases/a/block-2.md) |
| [Empty address lists](../decisions/H04.md) | [Filter both null](../cases/a/filter-both-null.md) · [Filter from empty to set](../cases/a/filter-from-empty-to-set.md) |
| [Replay transactionHash field](../decisions/H07.md) | [Replay 7702 statediff](../cases/initial/replay-7702-stateDiff.md) · [Replay 7702 trace](../cases/initial/replay-7702-trace.md) |
| [Empty output and unrequested components](../decisions/H08.md) | [Auth clear](../cases/a/auth-clear.md) · [Auth replace](../cases/a/auth-replace.md) |
| [Creation result field names](../decisions/H10.md) | [Call mixed create](../cases/a/call-mixed-create.md) · [Model empty runtime](../cases/coverage/model-empty-runtime.md) |
| [Empty trace-type selection](../decisions/H11.md) | [Empty types](../cases/a/empty-types.md) · [Call empty types](../cases/initial/call-empty-types.md) |
| [Raw-transaction block argument](../decisions/H12.md) | [Raw valid current nonce](../cases/initial/raw-valid-current-nonce.md) · [Raw state default](../cases/raw-selector/raw-state-default.md) |
| [Signed transaction execution validity](../decisions/H13.md) | [Raw below basefee](../cases/a/raw-below-basefee.md) · [Raw insufficient funds](../cases/a/raw-insufficient-funds.md) |
| [Unsigned simulation fees and block environment](../decisions/H15.md) | [Many storage write read](../cases/a/many-storage-write-read.md) · [Many storage write revert read](../cases/a/many-storage-write-revert-read.md) |
| [Fee accounting and sequential state diffs](../decisions/H16.md) | [Many storage write read](../cases/a/many-storage-write-read.md) · [Many storage write revert read](../cases/a/many-storage-write-revert-read.md) |
| [New-account stateDiff encoding](../decisions/H17.md) | [Prefunded empty](../cases/a/prefunded-empty.md) · [Model empty runtime](../cases/coverage/model-empty-runtime.md) |
| [EIP-7702 code changes in stateDiff](../decisions/H18.md) | [Auth clear](../cases/a/auth-clear.md) · [Auth replace](../cases/a/auth-replace.md) |
| [vmTrace executing bytecode](../decisions/H19.md) | [Auth clear](../cases/a/auth-clear.md) · [Auth replace](../cases/a/auth-replace.md) |
| [vmTrace numeric and optional metadata encoding](../decisions/H21.md) | [Auth clear](../cases/a/auth-clear.md) · [Auth replace](../cases/a/auth-replace.md) |
| [Precompile return bytes](../decisions/H22.md) | [Call identity](../cases/initial/call-identity.md) |
| [Sibling failure isolation](../decisions/H24.md) | [Call siblings revert ok](../cases/a/call-siblings-revert-ok.md) · [Nested call outer0 value1 failed](../cases/precompile-values/nested-call-outer0-value1-failed.md) |
| [Well-formed errors for rejected raw transactions](../decisions/H25.md) | [Auth clear](../cases/a/auth-clear.md) · [Auth replace](../cases/a/auth-replace.md) |
| [Omitted trace_filter range bounds](../decisions/H30.md) | [Filter no bounds](../cases/h30/filter-no-bounds.md) · [Filter to 2 implicit from](../cases/h30/filter-to-2-implicit-from.md) |
| [Omitted trace_callMany block](../decisions/H31.md) | [Call number default](../cases/h30/call-number-default.md) · [Call number latest](../cases/h30/call-number-latest.md) |

</details>

[Method availability](../decisions/H01.md) · [All decisions](../../decisions/README.md)

For setup gaps, exact run inventories and reproduction, see the [technical appendix](../technical.md).
