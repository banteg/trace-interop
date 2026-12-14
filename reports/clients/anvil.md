# Anvil: changes to review

Foundry’s development node replays eligible fixtures outside Hive. The measured builds still differ on CREATE gas and block tags. Missing fork transitions, pruning and reorgs limit coverage. The evm2 work is shared with Reth.

[All clients](../README.md) · [Client fixes](../../docs/client-fixes.md) · [Source guide](../sources.md)

**Progress on 1.10.2-nightly · ebcdcce9** (of 33 decisions): ✅ 17 agree (-1 since the previous capture) · 🛠️ 1 fix submitted · ⚠️ 1 without a complete fix (1 with partial fixes) · ⚪ 14 not fully measured. Upstream fix PRs: 19 merged, 7 open ([client fixes](../../docs/client-fixes.md)).

![Anvil decisions by outcome, with fix PRs](anvil-work.svg)

Each decision on the development build, grouped as in the [progress chart](../README.md#progress), with the client’s fix PRs ([client fixes](../../docs/client-fixes.md)), styled by stage as its legend shows: in the measured development build, merged but not in that build yet, or open, with a dashed edge when a PR covers only part of the decision.

| Tested version | Commit | Commit date (UTC) | Tested (UTC) |
| --- | --- | --- | --- |
| `1.10.1` | [`7c15a1dd`](https://github.com/foundry-rs/foundry/commit/7c15a1dd0ca75f2b4d6d7961ac55aacbe5cf6378) | 2026-11-26 | [2026-12-10](../../evidence/2026-12-10/eval/initial/manifest.json)<br>[2026-12-11](../../evidence/2026-12-11/recapture/a/manifest.json) |
| `1.10.2-nightly` | [`ebcdcce9`](https://github.com/foundry-rs/foundry/commit/ebcdcce9ad70e8d9aa62ec99847d4d4d4cb2fd77) | 2026-12-10 | [2026-12-10](../../evidence/2026-12-10/eval/initial/manifest.json)<br>[2026-12-11](../../evidence/2026-12-11/recapture/a/manifest.json) |

Code links use the tested development sources (master for Geth and Nimbus). These are proposed changes for the tested builds. “Checked cases agree” refers to the linked examples, not every behavior of a method. [Test status key](../technical.md#test-status-key).

## Changes to discuss

| Behavior | 1.10.1 · 7c15a1dd | 1.10.2-nightly · ebcdcce9 | Proposed change |
| --- | --- | --- | --- |
| [vmTrace step timing and deltas](../decisions/H20.md)<br>The evm2 trace omits the gas forwarded by CREATE from the opcode cost. | 🛠️ Fix submitted: [Alloy #4669](https://github.com/alloy-rs/alloy/pull/4669) (partial fix) · [evm2 #876](https://github.com/alloy-rs/evm2/pull/876) · [evm2 #1259](https://github.com/alloy-rs/evm2/pull/1259) (partial fix)<br>17 unassessed cases: Declared case not captured for this build.<br>[Call tree vmtrace](../cases/initial/call-tree-vmTrace.md) | 🛠️ Fix submitted: [Alloy #4669](https://github.com/alloy-rs/alloy/pull/4669) (partial fix) · [evm2 #876](https://github.com/alloy-rs/evm2/pull/876) · [evm2 #1259](https://github.com/alloy-rs/evm2/pull/1259) (partial fix)<br>17 unassessed cases: Declared case not captured for this build.<br>[Call tree vmtrace](../cases/initial/call-tree-vmTrace.md) | Include the gas forwarded by CREATE and CREATE2 in cost, including failed prechecks (evm2 #876). Checked requirements: At every VM depth, every pc lies inside the code, PUSH matches bytecode, each step deducts its cost and a call or creation also receives its child leftover or, entering no frame, includes the gas it forwarded, subtraces appear only on calls and creations, MLOAD mem is its loaded word, call mem is the output window or the copied return data, and RETURN/REVERT report no mem.<br>[VM trace builder (evm2-inspectors 0.1.0 at 35aa3280)](https://github.com/alloy-rs/evm2/blob/6ebb43443d0c93853dd94d1b9cfd6a5ee6a97e69/crates/inspectors/src/tracing/builder/parity.rs#L235) |
| [Trace block tags and pending state](../decisions/H32.md)<br>Both builds expose headers for all four tags but reject those tags in filter bounds. On the replica safe is block 16 and finalized is genesis. | ⚠️ Differs · [Alloy #4442](https://github.com/alloy-rs/alloy/pull/4442) (partial fix) · [Alloy #4588](https://github.com/alloy-rs/alloy/pull/4588) (partial fix) · [Foundry #18753](https://github.com/foundry-rs/foundry/pull/18753) (partial fix)<br>26 unassessed cases: Declared case not captured for this build.<br>[Filter earliest](../cases/filter-tags/filter-earliest.md) | ⚠️ Differs · [Alloy #4442](https://github.com/alloy-rs/alloy/pull/4442) (partial fix) · [Alloy #4588](https://github.com/alloy-rs/alloy/pull/4588) (partial fix) · [Foundry #18753](https://github.com/foundry-rs/foundry/pull/18753) (partial fix)<br>26 unassessed cases: Declared case not captured for this build.<br>[Filter earliest](../cases/filter-tags/filter-earliest.md) | Accept earliest, latest, safe and finalized in both filter bounds. Resolve each against the same view used for the trace.<br>[Batched call block default](https://github.com/foundry-rs/foundry/blob/ebcdcce9ad70e8d9aa62ec99847d4d4d4cb2fd77/crates/anvil/src/eth/api.rs#L4540) |

## Open policy observations

These results record behavior whose policy is unresolved. Passing a checked part of a topic does not settle the remaining choices.

| Build | Decision | Observed | Example |
| --- | --- | --- | --- |
| 1.10.1 · 7c15a1dd | [Raw-transaction block argument](../decisions/H12.md) | 6 extension cases. Selector block 0x0 by number: honored: the block 0x0 post-state, sender nonce 0. Selector latest: honored: the latest (block 0x30) post-state in the head (block 0x30) environment. Selector block 0x19 by number: honored: the block 0x19 post-state in the block 0x19 environment. Selector block 0x19 by hash: honored: the block 0x19 post-state in the block 0x19 environment. Selector block 0x19 as an EIP-1898 object: honored: the block 0x19 post-state in the block 0x19 environment. Selector pending: honored: the latest (block 0x30) post-state in the pending block 0x31 environment. | [Raw valid](../cases/initial/raw-valid.md) · [Raw state hash](../cases/raw-selector/raw-state-hash.md) |
| 1.10.2-nightly · ebcdcce9 | [Raw-transaction block argument](../decisions/H12.md) | 6 extension cases. Selector block 0x0 by number: honored: the block 0x0 post-state, sender nonce 0. Selector latest: honored: the latest (block 0x30) post-state in the head (block 0x30) environment. Selector block 0x19 by number: honored: the block 0x19 post-state in the block 0x19 environment. Selector block 0x19 by hash: honored: the block 0x19 post-state in the block 0x19 environment. Selector block 0x19 as an EIP-1898 object: honored: the block 0x19 post-state in the block 0x19 environment. Selector pending: honored: the latest (block 0x30) post-state in the pending block 0x31 environment. | [Raw valid](../cases/initial/raw-valid.md) · [Raw state hash](../cases/raw-selector/raw-state-hash.md) |

## Assessment gaps

| Decision | Build | Reason | Example |
| --- | --- | --- | --- |
| [Filter composition and mode](../decisions/H03.md) | 1.10.1 · 7c15a1dd | 2 unassessed cases: Declared case not captured for this build. | [Rewards window](../cases/probes-forks/rewards-window.md) · [Sender skip](../cases/probes-forks/sender-skip.md) |
| [Filter composition and mode](../decisions/H03.md) | 1.10.2-nightly · ebcdcce9 | 2 unassessed cases: Declared case not captured for this build. | [Rewards window](../cases/probes-forks/rewards-window.md) · [Sender skip](../cases/probes-forks/sender-skip.md) |
| [Post-merge reward records](../decisions/H05.md) | 1.10.1 · 7c15a1dd | 7 unassessed cases: Declared case not captured for this build. | [Withdrawal filter 52](../cases/fork-followup/withdrawal-filter-52.md) · [Genesis block](../cases/probes-forks/genesis-block.md) |
| [Post-merge reward records](../decisions/H05.md) | 1.10.2-nightly · ebcdcce9 | 7 unassessed cases: Declared case not captured for this build. | [Withdrawal filter 52](../cases/fork-followup/withdrawal-filter-52.md) · [Genesis block](../cases/probes-forks/genesis-block.md) |
| [Missing transactions and paths](../decisions/H06.md) | 1.10.1 · 7c15a1dd | 29 unassessed cases: Declared case not captured for this build. | [Range reversed](../cases/probes-forks/range-reversed.md) · [Old block](../cases/pruned-long/old-block.md) |
| [Missing transactions and paths](../decisions/H06.md) | 1.10.2-nightly · ebcdcce9 | 29 unassessed cases: Declared case not captured for this build. | [Range reversed](../cases/probes-forks/range-reversed.md) · [Old block](../cases/pruned-long/old-block.md) |
| [Failed frame results and error labels](../decisions/H09.md) | 1.10.1 · 7c15a1dd | 7 unassessed cases: Declared case not captured for this build. | [Active push0](../cases/activation/active-push0.md) · [Before push0](../cases/activation/before-push0.md) |
| [Failed frame results and error labels](../decisions/H09.md) | 1.10.2-nightly · ebcdcce9 | 7 unassessed cases: Declared case not captured for this build. | [Active push0](../cases/activation/active-push0.md) · [Before push0](../cases/activation/before-push0.md) |
| [Creation result field names](../decisions/H10.md) | 1.10.1 · 7c15a1dd | 27 unassessed cases: Declared case not captured for this build.<br>🟡 Partially assessed · [Alloy #4669](https://github.com/alloy-rs/alloy/pull/4669) (partial fix) · [evm2 #1259](https://github.com/alloy-rs/evm2/pull/1259) (partial fix) | [Before/call create deposit](../cases/amsterdam/before/call-create-deposit.md) · [Before/call create revert](../cases/amsterdam/before/call-create-revert.md) |
| [Creation result field names](../decisions/H10.md) | 1.10.2-nightly · ebcdcce9 | 27 unassessed cases: Declared case not captured for this build.<br>🟡 Partially assessed · [Alloy #4669](https://github.com/alloy-rs/alloy/pull/4669) (partial fix) · [evm2 #1259](https://github.com/alloy-rs/evm2/pull/1259) (partial fix) | [Before/call create deposit](../cases/amsterdam/before/call-create-deposit.md) · [Before/call create revert](../cases/amsterdam/before/call-create-revert.md) |
| [Invalid parameters and rejected calls](../decisions/H14.md) | 1.10.1 · 7c15a1dd | 22 unassessed cases: Declared case not captured for this build. | [Filter case variant member](../cases/probes-forks/filter-case-variant-member.md) · [Filter null fromblock](../cases/probes-forks/filter-null-fromBlock.md) |
| [Invalid parameters and rejected calls](../decisions/H14.md) | 1.10.2-nightly · ebcdcce9 | 22 unassessed cases: Declared case not captured for this build. | [Filter case variant member](../cases/probes-forks/filter-case-variant-member.md) · [Filter null fromblock](../cases/probes-forks/filter-null-fromBlock.md) |
| [vmTrace executing bytecode](../decisions/H19.md) | 1.10.1 · 7c15a1dd | 7 unassessed cases: Declared case not captured for this build. | [Authorization](../cases/amsterdam-signed/authorization.md) · [Delegate refill](../cases/amsterdam-signed/delegate-refill.md) |
| [vmTrace executing bytecode](../decisions/H19.md) | 1.10.2-nightly · ebcdcce9 | 7 unassessed cases: Declared case not captured for this build. | [Authorization](../cases/amsterdam-signed/authorization.md) · [Delegate refill](../cases/amsterdam-signed/delegate-refill.md) |
| [vmTrace numeric and optional metadata encoding](../decisions/H21.md) | 1.10.1 · 7c15a1dd | 25 unassessed cases: Declared case not captured for this build.<br>🟡 Partially assessed · [Alloy #4669](https://github.com/alloy-rs/alloy/pull/4669) (partial fix) · [evm2 #1259](https://github.com/alloy-rs/evm2/pull/1259) (partial fix) | [Before/call create deposit](../cases/amsterdam/before/call-create-deposit.md) · [Before/call create revert](../cases/amsterdam/before/call-create-revert.md) |
| [vmTrace numeric and optional metadata encoding](../decisions/H21.md) | 1.10.2-nightly · ebcdcce9 | 25 unassessed cases: Declared case not captured for this build.<br>🟡 Partially assessed · [Alloy #4669](https://github.com/alloy-rs/alloy/pull/4669) (partial fix) · [evm2 #1259](https://github.com/alloy-rs/evm2/pull/1259) (partial fix) | [Before/call create deposit](../cases/amsterdam/before/call-create-deposit.md) · [Before/call create revert](../cases/amsterdam/before/call-create-revert.md) |
| [Special-action address matching](../decisions/H23.md) | 1.10.1 · 7c15a1dd | 4 unassessed cases: Declared case not captured for this build. | [Rewards intersection](../cases/probes-forks/rewards-intersection.md) · [Rewards intersection default](../cases/probes-forks/rewards-intersection-default.md) |
| [Special-action address matching](../decisions/H23.md) | 1.10.2-nightly · ebcdcce9 | 4 unassessed cases: Declared case not captured for this build. | [Rewards intersection](../cases/probes-forks/rewards-intersection.md) · [Rewards intersection default](../cases/probes-forks/rewards-intersection-default.md) |
| [Account deletion across Cancun](../decisions/H26.md) | 1.10.1 · 7c15a1dd | 2 unassessed cases: Declared case not captured for this build. | [Destroy trace 55](../cases/fork-followup/destroy-trace-55.md) · [Destroy trace 56](../cases/fork-followup/destroy-trace-56.md) |
| [Account deletion across Cancun](../decisions/H26.md) | 1.10.2-nightly · ebcdcce9 | 2 unassessed cases: Declared case not captured for this build. | [Destroy trace 55](../cases/fork-followup/destroy-trace-55.md) · [Destroy trace 56](../cases/fork-followup/destroy-trace-56.md) |
| [Filter execution across fork boundaries](../decisions/H27.md) | 1.10.1 · 7c15a1dd | 3 unassessed cases: Declared case not captured for this build. | [Filter across 36](../cases/forks/filter-across-36.md) · [Filter across 56](../cases/forks/filter-across-56.md) |
| [Filter execution across fork boundaries](../decisions/H27.md) | 1.10.2-nightly · ebcdcce9 | 3 unassessed cases: Declared case not captured for this build. | [Filter across 36](../cases/forks/filter-across-36.md) · [Filter across 56](../cases/forks/filter-across-56.md) |
| [Historical state at system-operation boundaries](../decisions/H28.md) | 1.10.1 · 7c15a1dd | 8 unassessed cases: Declared case not captured for this build. | [Beacon call 55](../cases/fork-followup/beacon-call-55.md) · [Beacon call 56](../cases/fork-followup/beacon-call-56.md) |
| [Historical state at system-operation boundaries](../decisions/H28.md) | 1.10.2-nightly · ebcdcce9 | 8 unassessed cases: Declared case not captured for this build. | [Beacon call 55](../cases/fork-followup/beacon-call-55.md) · [Beacon call 56](../cases/fork-followup/beacon-call-56.md) |
| [Precompile call-frame inclusion](../decisions/H29.md) | 1.10.1 · 7c15a1dd | 9 unassessed cases: Declared case not captured for this build. | [Active cancun](../cases/activation/active-cancun.md) · [Before cancun](../cases/activation/before-cancun.md) |
| [Precompile call-frame inclusion](../decisions/H29.md) | 1.10.2-nightly · ebcdcce9 | 9 unassessed cases: Declared case not captured for this build. | [Active cancun](../cases/activation/active-cancun.md) · [Before cancun](../cases/activation/before-cancun.md) |
| [Single-block hash selection in trace_filter](../decisions/H33.md) | 1.10.1 · 7c15a1dd | 6 unassessed cases: Declared case not captured for this build. | [After/filter hash a](../cases/reorg-safe/after/filter-hash-a.md) · [After/filter hash b](../cases/reorg-safe/after/filter-hash-b.md) |
| [Single-block hash selection in trace_filter](../decisions/H33.md) | 1.10.2-nightly · ebcdcce9 | 6 unassessed cases: Declared case not captured for this build. | [After/filter hash a](../cases/reorg-safe/after/filter-hash-a.md) · [After/filter hash b](../cases/reorg-safe/after/filter-hash-b.md) |

<details><summary>✅ Behaviors with no difference in the checked cases</summary>

| Behavior | Examples |
| --- | --- |
| [trace_get selector and return shape](../decisions/H02.md) | [_reference/block/0x30](../cases/a/_reference/block/0x30.md) · [Block 2](../cases/a/block-2.md) |
| [Empty address lists](../decisions/H04.md) | [Filter both null](../cases/a/filter-both-null.md) · [Filter from empty to set](../cases/a/filter-from-empty-to-set.md) |
| [Replay transactionHash field](../decisions/H07.md) | [Replay 7702 statediff](../cases/initial/replay-7702-stateDiff.md) · [Replay 7702 trace](../cases/initial/replay-7702-trace.md) |
| [Empty output and unrequested components](../decisions/H08.md) | [Auth clear](../cases/a/auth-clear.md) · [Auth replace](../cases/a/auth-replace.md) |
| [Empty trace-type selection](../decisions/H11.md) | [Empty types](../cases/a/empty-types.md) · [Call empty types](../cases/initial/call-empty-types.md) |
| [Raw-transaction block argument](../decisions/H12.md) | [Raw valid current nonce](../cases/initial/raw-valid-current-nonce.md) · [Raw state default](../cases/raw-selector/raw-state-default.md) |
| [Signed transaction execution validity](../decisions/H13.md) | [Raw below basefee](../cases/a/raw-below-basefee.md) · [Raw insufficient funds](../cases/a/raw-insufficient-funds.md) |
| [Unsigned simulation fees and block environment](../decisions/H15.md) | [Many storage write read](../cases/a/many-storage-write-read.md) · [Many storage write revert read](../cases/a/many-storage-write-revert-read.md) |
| [Fee accounting and sequential state diffs](../decisions/H16.md) | [Many storage write read](../cases/a/many-storage-write-read.md) · [Many storage write revert read](../cases/a/many-storage-write-revert-read.md) |
| [New-account stateDiff encoding](../decisions/H17.md) | [Prefunded empty](../cases/a/prefunded-empty.md) · [Model empty runtime](../cases/coverage/model-empty-runtime.md) |
| [EIP-7702 code changes in stateDiff](../decisions/H18.md) | [Auth clear](../cases/a/auth-clear.md) · [Auth replace](../cases/a/auth-replace.md) |
| [Precompile return bytes](../decisions/H22.md) | [Call identity](../cases/initial/call-identity.md) |
| [Sibling failure isolation](../decisions/H24.md) | [Call siblings revert ok](../cases/a/call-siblings-revert-ok.md) · [Nested call outer0 value1 failed](../cases/precompile-values/nested-call-outer0-value1-failed.md) |
| [Well-formed errors for rejected raw transactions](../decisions/H25.md) | [Auth clear](../cases/a/auth-clear.md) · [Auth replace](../cases/a/auth-replace.md) |
| [Omitted trace_filter range bounds](../decisions/H30.md) | [Filter no bounds](../cases/h30/filter-no-bounds.md) · [Filter to 2 implicit from](../cases/h30/filter-to-2-implicit-from.md) |
| [Omitted trace_callMany block](../decisions/H31.md) | [Call number default](../cases/h30/call-number-default.md) · [Call number latest](../cases/h30/call-number-latest.md) |

</details>

[Method availability](../decisions/H01.md) · [All decisions](../../decisions/README.md)

For setup gaps, exact run inventories and reproduction, see the [technical appendix](../technical.md).
