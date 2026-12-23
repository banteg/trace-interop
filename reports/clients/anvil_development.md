# Anvil: changes to review

Both builds execute tip-only simulations that the draft rejects. CREATE step costs and filter tags still differ. Anvil replays compatible chains outside Hive, leaving fork transitions, pruning and reorgs unmeasured.

[All clients](../README.md) · [Client fixes](../../docs/client-fixes.md) · [Source guide](../sources.md)

| Tested version | Commit | Commit date (UTC) | Tested (UTC) |
| --- | --- | --- | --- |
| `1.11.0-nightly` | [`e0d6316a`](https://github.com/foundry-rs/foundry/commit/e0d6316aac2da0abe0b29af502138629b30172f9) | 2026-12-23 | [2026-12-23](../../evidence/2026-12-23/eval/initial/manifest.json) |

Code links use the tested development sources (master for Geth and Nimbus). These are proposed changes for the tested builds. “Checked cases agree” refers to the linked examples, not every behavior of a method. [Test status key](../technical.md#test-status-key).

## Changes to discuss

| Behavior | 1.11.0-nightly · e0d6316a | Proposed change |
| --- | --- | --- |
| [Unsigned simulation fees and block environment](../decisions/H15.md)<br>Both builds deliberately price a positive tip without maxFeePerGas at the base fee plus the tip ([Foundry #19166](https://github.com/foundry-rs/foundry/pull/19166)). All 16 fee-policy and eight fee-compat variants of defaults-tip-only-positive differ from the draft. | ⚠️ Differs<br>[Defaults tip only positive/trace/none](../cases/fee-compat/defaults-tip-only-positive/trace/none.md) | Review the compatibility trade-off with the working group. The draft defaults an omitted cap to zero, which requires rejecting a positive tip.<br>[Call simulation and trace types](https://github.com/foundry-rs/foundry/blob/e0d6316aac2da0abe0b29af502138629b30172f9/crates/anvil/src/eth/api.rs#L1679) |
| [vmTrace step timing and deltas](../decisions/H20.md)<br>The evm2 trace omits the gas forwarded by CREATE from the opcode cost. | 🛠️ Fix submitted: [Alloy #4669](https://github.com/alloy-rs/alloy/pull/4669) (partial fix) · [evm2 #876](https://github.com/alloy-rs/evm2/pull/876) · [evm2 #1259](https://github.com/alloy-rs/evm2/pull/1259) (partial fix)<br>17 unassessed cases: Declared case not captured for this build.<br>[Call tree vmtrace](../cases/initial/call-tree-vmTrace.md) | Adopt an evm2-inspectors build containing #876 for CREATE and CREATE2 forwarded gas, including failed prechecks. Checked requirements: At every VM depth, every pc lies inside the code, PUSH matches bytecode, each step deducts its cost and a call or creation also receives its child leftover or, entering no frame, includes the gas it forwarded, subtraces appear only on calls and creations, MLOAD mem is its loaded word, call mem is the output window or the copied return data, and RETURN/REVERT report no mem.<br>[VM trace builder (evm2-inspectors 1.0.0 at 6ebb4344)](https://github.com/alloy-rs/evm2/blob/6ebb43443d0c93853dd94d1b9cfd6a5ee6a97e69/crates/inspectors/src/tracing/builder/parity.rs#L235) |
| [Trace block tags and pending state](../decisions/H32.md)<br>Both builds expose headers for all four tags but reject those tags in filter bounds. On the replica safe is block 16 and finalized is genesis. | ⚠️ Differs · [Alloy #4442](https://github.com/alloy-rs/alloy/pull/4442) (partial fix) · [Alloy #4588](https://github.com/alloy-rs/alloy/pull/4588) (partial fix)<br>26 unassessed cases: Declared case not captured for this build.<br>[Filter earliest](../cases/filter-tags/filter-earliest.md) | Accept earliest, latest, safe and finalized in both filter bounds. Resolve each against the same view used for the trace.<br>[Batched call block default](https://github.com/foundry-rs/foundry/blob/e0d6316aac2da0abe0b29af502138629b30172f9/crates/anvil/src/eth/api.rs#L4566) |

## Open policy observations

These results record behavior whose policy is unresolved. Passing a checked part of a topic does not settle the remaining choices.

| Build | Decision | Observed | Example |
| --- | --- | --- | --- |
| 1.11.0-nightly · e0d6316a | [Raw-transaction block argument](../decisions/H12.md) | 6 extension cases. Selector block 0x0 by number: honored: the block 0x0 post-state, sender nonce 0. Selector latest: honored: the latest (block 0x30) post-state in the head (block 0x30) environment. Selector block 0x19 by number: honored: the block 0x19 post-state in the block 0x19 environment. Selector block 0x19 by hash: honored: the block 0x19 post-state in the block 0x19 environment. Selector block 0x19 as an EIP-1898 object: honored: the block 0x19 post-state in the block 0x19 environment. Selector pending: honored: the latest (block 0x30) post-state in the pending block 0x31 environment. | [Raw valid](../cases/initial/raw-valid.md) · [Raw state hash](../cases/raw-selector/raw-state-hash.md) |

## Assessment gaps

| Decision | Build | Reason | Example |
| --- | --- | --- | --- |
| [Filter composition and mode](../decisions/H03.md) | 1.11.0-nightly · e0d6316a | 2 unassessed cases: Declared case not captured for this build. | [Rewards window](../cases/probes-forks/rewards-window.md) · [Sender skip](../cases/probes-forks/sender-skip.md) |
| [Post-merge reward records](../decisions/H05.md) | 1.11.0-nightly · e0d6316a | 7 unassessed cases: Declared case not captured for this build. | [Withdrawal filter 52](../cases/fork-followup/withdrawal-filter-52.md) · [Genesis block](../cases/probes-forks/genesis-block.md) |
| [Missing transactions and paths](../decisions/H06.md) | 1.11.0-nightly · e0d6316a | 29 unassessed cases: Declared case not captured for this build. | [Range reversed](../cases/probes-forks/range-reversed.md) · [Old block](../cases/pruned-long/old-block.md) |
| [Failed frame results and error labels](../decisions/H09.md) | 1.11.0-nightly · e0d6316a | 7 unassessed cases: Declared case not captured for this build. | [Active push0](../cases/activation/active-push0.md) · [Before push0](../cases/activation/before-push0.md) |
| [Creation result field names](../decisions/H10.md) | 1.11.0-nightly · e0d6316a | 27 unassessed cases: Declared case not captured for this build.<br>🟡 Partially assessed · [Alloy #4669](https://github.com/alloy-rs/alloy/pull/4669) (partial fix) · [evm2 #1259](https://github.com/alloy-rs/evm2/pull/1259) (partial fix) | [Before/call create deposit](../cases/amsterdam/before/call-create-deposit.md) · [Before/call create revert](../cases/amsterdam/before/call-create-revert.md) |
| [Invalid parameters and rejected calls](../decisions/H14.md) | 1.11.0-nightly · e0d6316a | 22 unassessed cases: Declared case not captured for this build. | [Filter case variant member](../cases/probes-forks/filter-case-variant-member.md) · [Filter null fromblock](../cases/probes-forks/filter-null-fromBlock.md) |
| [vmTrace executing bytecode](../decisions/H19.md) | 1.11.0-nightly · e0d6316a | 7 unassessed cases: Declared case not captured for this build. | [Authorization](../cases/amsterdam-signed/authorization.md) · [Delegate refill](../cases/amsterdam-signed/delegate-refill.md) |
| [vmTrace numeric and optional metadata encoding](../decisions/H21.md) | 1.11.0-nightly · e0d6316a | 25 unassessed cases: Declared case not captured for this build.<br>🟡 Partially assessed · [Alloy #4669](https://github.com/alloy-rs/alloy/pull/4669) (partial fix) · [evm2 #1259](https://github.com/alloy-rs/evm2/pull/1259) (partial fix) | [Before/call create deposit](../cases/amsterdam/before/call-create-deposit.md) · [Before/call create revert](../cases/amsterdam/before/call-create-revert.md) |
| [Special-action address matching](../decisions/H23.md) | 1.11.0-nightly · e0d6316a | 4 unassessed cases: Declared case not captured for this build. | [Rewards intersection](../cases/probes-forks/rewards-intersection.md) · [Rewards intersection default](../cases/probes-forks/rewards-intersection-default.md) |
| [Account deletion across Cancun](../decisions/H26.md) | 1.11.0-nightly · e0d6316a | 2 unassessed cases: Declared case not captured for this build. | [Destroy trace 55](../cases/fork-followup/destroy-trace-55.md) · [Destroy trace 56](../cases/fork-followup/destroy-trace-56.md) |
| [Filter execution across fork boundaries](../decisions/H27.md) | 1.11.0-nightly · e0d6316a | 3 unassessed cases: Declared case not captured for this build. | [Filter across 36](../cases/forks/filter-across-36.md) · [Filter across 56](../cases/forks/filter-across-56.md) |
| [Historical state at system-operation boundaries](../decisions/H28.md) | 1.11.0-nightly · e0d6316a | 8 unassessed cases: Declared case not captured for this build. | [Beacon call 55](../cases/fork-followup/beacon-call-55.md) · [Beacon call 56](../cases/fork-followup/beacon-call-56.md) |
| [Precompile call-frame inclusion](../decisions/H29.md) | 1.11.0-nightly · e0d6316a | 9 unassessed cases: Declared case not captured for this build. | [Active cancun](../cases/activation/active-cancun.md) · [Before cancun](../cases/activation/before-cancun.md) |
| [Single-block hash selection in trace_filter](../decisions/H33.md) | 1.11.0-nightly · e0d6316a | 6 unassessed cases: Declared case not captured for this build. | [After/filter hash a](../cases/reorg-safe/after/filter-hash-a.md) · [After/filter hash b](../cases/reorg-safe/after/filter-hash-b.md) |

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
