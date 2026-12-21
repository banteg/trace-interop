# Erigon: changes to review

The development build agrees on every measured decision, including the signed Amsterdam transactions. The stable build still differs on noncanonical selectors, an invalid override member and the state gas reservoir on call frames. Keep these cases in the release check.

[All clients](../README.md) · [Client fixes](../../docs/client-fixes.md) · [Source guide](../sources.md)

**Progress on 3.10.0-dev · 6eb5bc7c** (of 33 decisions): ✅ 33 agree (+1 since the previous capture). 4 of these agreements are not yet in 3.8.3 · 0c8ba465. Upstream fix PRs: 32 merged, 0 open ([client fixes](../../docs/client-fixes.md)).

![Erigon decisions by outcome, with fix PRs](erigon-work.svg)

Each decision on the development build, grouped as in the [progress chart](../README.md#progress), with the client’s fix PRs ([client fixes](../../docs/client-fixes.md)), styled by stage as its legend shows: in the measured development build, merged but not in that build yet, or open, with a dashed edge when a PR covers only part of the decision.

| Tested version | Commit | Commit date (UTC) | Tested (UTC) |
| --- | --- | --- | --- |
| `3.8.3` | [`0c8ba465`](https://github.com/erigontech/erigon/commit/0c8ba465bd6377e548dc7ab573adb43c1d6f0cd0) | 2026-12-02 | [2026-12-10](../../evidence/2026-12-10/eval/initial/manifest.json)<br>[2026-12-11](../../evidence/2026-12-11/recapture/a/manifest.json)<br>[2026-12-21](../../evidence/2026-12-21/recapture/probes-prague/manifest.json) |
| `3.10.0-dev` | [`6eb5bc7c`](https://github.com/erigontech/erigon/commit/6eb5bc7c15794e0dc2230059f2b03ae5c0e8e8c8) | 2026-12-10 | [2026-12-10](../../evidence/2026-12-10/eval/initial/manifest.json)<br>[2026-12-11](../../evidence/2026-12-11/recapture/a/manifest.json)<br>[2026-12-21](../../evidence/2026-12-21/recapture/probes-prague/manifest.json) |

Code links use the tested development sources (master for Geth and Nimbus). These are proposed changes for the tested builds. “Checked cases agree” refers to the linked examples, not every behavior of a method. [Test status key](../technical.md#test-status-key).

## Changes to discuss

| Behavior | 3.8.3 · 0c8ba465 | 3.10.0-dev · 6eb5bc7c | Proposed change |
| --- | --- | --- | --- |
| [Missing transactions and paths](../decisions/H06.md)<br>The stable build returns -32603 for a noncanonical block hash with requireCanonical. The development build agrees. | 🛠️ Fix submitted: [Erigon #25030](https://github.com/erigontech/erigon/pull/25030) · [Erigon #26090](https://github.com/erigontech/erigon/pull/26090)<br>[After/call hash a canonical](../cases/reorg-safe/after/call-hash-a-canonical.md) | ✅ Checked cases agree<br>[Missing block block](../cases/a/missing-block-block.md) | Reject a known noncanonical hash with requireCanonical using -32000 or -32001. An unknown block requires -32001. Checked requirements: requireCanonical true rejects branch A’s noncanonical block 0x2d. Accept -32001, or -32000 if eth_getBlockByHash still returns that block. requireCanonical true rejects branch B’s noncanonical block 0x2d. Accept -32001, or -32000 if eth_getBlockByHash still returns that block.<br>[Trace lookup](https://github.com/erigontech/erigon/blob/6eb5bc7c15794e0dc2230059f2b03ae5c0e8e8c8/rpc/jsonrpc/trace_filtering.go#L134) · [Replay results](https://github.com/erigontech/erigon/blob/6eb5bc7c15794e0dc2230059f2b03ae5c0e8e8c8/rpc/jsonrpc/trace_adhoc.go#L1178) |
| [Creation result field names](../decisions/H10.md)<br>The stable build omits action.stateGasReservoir on Amsterdam call frames, including the nested call that refunds state gas. The development build includes #27346 and agrees. | 🛠️ Fix submitted: [Erigon #27346](https://github.com/erigontech/erigon/pull/27346)<br>[Fork/transaction call](../cases/amsterdam/fork/transaction-call.md) | ✅ Checked cases agree<br>[Call mixed create](../cases/a/call-mixed-create.md) | Include the reservoir on every Amsterdam call and creation frame, including zero at entry. Checked requirements: A mined call’s root frame enters with the transaction gas less the intrinsic gas of EIP-2780 and an empty state reservoir. The signed execution budget is capped at 2^24 before intrinsic gas. The delegate clears its parent’s fresh slot and reports negative stateGasUsed. The refill repays outstanding execution gas before increasing the reservoir. The signed execution budget is capped at 2^24 before intrinsic gas. The CALL creates the recipient before entry and gives the child its stipend. The signed execution budget is capped at 2^24 before intrinsic gas. A new EIP-7702 authority pays for its account and delegation before root entry, outside frame usage.<br>[Call frames and precompiles](https://github.com/erigontech/erigon/blob/6eb5bc7c15794e0dc2230059f2b03ae5c0e8e8c8/rpc/jsonrpc/trace_adhoc.go#L536) |
| [Invalid parameters and rejected calls](../decisions/H14.md)<br>The stable build accepts an unknown override member. The development build rejects it. | 🛠️ Fix submitted: [Erigon #24990](https://github.com/erigontech/erigon/pull/24990) · [Erigon #27205](https://github.com/erigontech/erigon/pull/27205) (partial fix)<br>[Fork blob empty before](../cases/probes-forks/fork-blob-empty-before.md) | ✅ Checked cases agree<br>[Call null mode](../cases/a/call-null-mode.md) | Reject an unknown override member as invalid parameters. Checked requirements: Malformed input returns an error (-32602 recommended). An override object with an unknown member is rejected (-32602 recommended). An empty blobVersionedHashes list at block 55, before Cancun (block 56) describes no transaction, so the call is rejected for that defect (-32602 recommended), never run with the field ignored. The defect is invalid regardless of state, so it takes precedence over the inactive blob feature.<br>[Signed transaction replay](https://github.com/erigontech/erigon/blob/6eb5bc7c15794e0dc2230059f2b03ae5c0e8e8c8/rpc/jsonrpc/trace_adhoc.go#L2003) · [Call simulation](https://github.com/erigontech/erigon/blob/6eb5bc7c15794e0dc2230059f2b03ae5c0e8e8c8/rpc/jsonrpc/trace_adhoc.go#L1341) |
| [Trace block tags and pending state](../decisions/H32.md)<br>The stable release answers a noncanonical hash with -32603. The development build includes #26090. | 🛠️ Fix submitted: [Erigon #26090](https://github.com/erigontech/erigon/pull/26090) · [Erigon #27517](https://github.com/erigontech/erigon/pull/27517) (partial fix)<br>[After/call hash a](../cases/reorg-safe/after/call-hash-a.md) | ✅ Checked cases agree<br>[Filter earliest](../cases/filter-tags/filter-earliest.md) | Carry the noncanonical selector handling of #26090 into a release.<br>[Filter pending-tag check](https://github.com/erigontech/erigon/blob/6eb5bc7c15794e0dc2230059f2b03ae5c0e8e8c8/rpc/jsonrpc/trace_filtering.go#L309) · [Batched call block default](https://github.com/erigontech/erigon/blob/6eb5bc7c15794e0dc2230059f2b03ae5c0e8e8c8/rpc/jsonrpc/trace_adhoc.go#L1567) |

## Open policy observations

These results record behavior whose policy is unresolved. Passing a checked part of a topic does not settle the remaining choices.

| Build | Decision | Observed | Example |
| --- | --- | --- | --- |
| 3.8.3 · 0c8ba465 | [Raw-transaction block argument](../decisions/H12.md) | 6 extension cases. Selector block 0x0 by number: rejected as invalid params (-32602: too many arguments, want at most 2). Selector latest: rejected as invalid params (-32602: too many arguments, want at most 2). Selector block 0x19 by number: rejected as invalid params (-32602: too many arguments, want at most 2). Selector block 0x19 by hash: rejected as invalid params (-32602: too many arguments, want at most 2). Selector block 0x19 as an EIP-1898 object: rejected as invalid params (-32602: too many arguments, want at most 2). Selector pending: rejected as invalid params (-32602: too many arguments, want at most 2). | [Raw valid](../cases/initial/raw-valid.md) · [Raw state hash](../cases/raw-selector/raw-state-hash.md) |
| 3.10.0-dev · 6eb5bc7c | [Raw-transaction block argument](../decisions/H12.md) | 6 extension cases. Selector block 0x0 by number: rejected as invalid params (-32602: too many arguments, want at most 2). Selector latest: rejected as invalid params (-32602: too many arguments, want at most 2). Selector block 0x19 by number: rejected as invalid params (-32602: too many arguments, want at most 2). Selector block 0x19 by hash: rejected as invalid params (-32602: too many arguments, want at most 2). Selector block 0x19 as an EIP-1898 object: rejected as invalid params (-32602: too many arguments, want at most 2). Selector pending: rejected as invalid params (-32602: too many arguments, want at most 2). | [Raw valid](../cases/initial/raw-valid.md) · [Raw state hash](../cases/raw-selector/raw-state-hash.md) |

<details><summary>✅ Behaviors with no difference in the checked cases</summary>

| Behavior | Examples |
| --- | --- |
| [trace_get selector and return shape](../decisions/H02.md) | [_reference/block/0x30](../cases/a/_reference/block/0x30.md) · [Block 2](../cases/a/block-2.md) |
| [Filter composition and mode](../decisions/H03.md) | [Filter all](../cases/a/filter-all.md) · [Filter both unknown mode](../cases/a/filter-both-unknown-mode.md) |
| [Empty address lists](../decisions/H04.md) | [Filter both null](../cases/a/filter-both-null.md) · [Filter from empty to set](../cases/a/filter-from-empty-to-set.md) |
| [Post-merge reward records](../decisions/H05.md) | [_reference/block/0x30](../cases/a/_reference/block/0x30.md) · [Block 2](../cases/a/block-2.md) |
| [Missing transactions and paths](../decisions/H06.md) (3.10.0-dev · 6eb5bc7c) | [Missing block block](../cases/a/missing-block-block.md) · [Missing block call](../cases/a/missing-block-call.md) |
| [Replay transactionHash field](../decisions/H07.md) | [Replay 35](../cases/forks/replay-35.md) · [Replay 36](../cases/forks/replay-36.md) |
| [Empty output and unrequested components](../decisions/H08.md) | [Auth clear](../cases/a/auth-clear.md) · [Auth replace](../cases/a/auth-replace.md) |
| [Failed frame results and error labels](../decisions/H09.md) | [Auth replace](../cases/a/auth-replace.md) · [Auth set revert](../cases/a/auth-set-revert.md) |
| [Creation result field names](../decisions/H10.md) (3.10.0-dev · 6eb5bc7c) | [Call mixed create](../cases/a/call-mixed-create.md) · [Active cancun](../cases/activation/active-cancun.md) |
| [Empty trace-type selection](../decisions/H11.md) | [Empty types](../cases/a/empty-types.md) · [Call empty types](../cases/initial/call-empty-types.md) |
| [Raw-transaction block argument](../decisions/H12.md) | [Raw valid current nonce](../cases/initial/raw-valid-current-nonce.md) · [Raw state default](../cases/raw-selector/raw-state-default.md) |
| [Signed transaction execution validity](../decisions/H13.md) | [Raw below basefee](../cases/a/raw-below-basefee.md) · [Raw insufficient funds](../cases/a/raw-insufficient-funds.md) |
| [Invalid parameters and rejected calls](../decisions/H14.md) (3.10.0-dev · 6eb5bc7c) | [Call null mode](../cases/a/call-null-mode.md) · [Call scalar mode](../cases/a/call-scalar-mode.md) |
| [Unsigned simulation fees and block environment](../decisions/H15.md) | [Many storage write read](../cases/a/many-storage-write-read.md) · [Many storage write revert read](../cases/a/many-storage-write-revert-read.md) |
| [Fee accounting and sequential state diffs](../decisions/H16.md) | [Many storage write read](../cases/a/many-storage-write-read.md) · [Many storage write revert read](../cases/a/many-storage-write-revert-read.md) |
| [New-account stateDiff encoding](../decisions/H17.md) | [Prefunded empty](../cases/a/prefunded-empty.md) · [Model empty runtime](../cases/coverage/model-empty-runtime.md) |
| [EIP-7702 code changes in stateDiff](../decisions/H18.md) | [Auth clear](../cases/a/auth-clear.md) · [Auth replace](../cases/a/auth-replace.md) |
| [vmTrace executing bytecode](../decisions/H19.md) | [Auth clear](../cases/a/auth-clear.md) · [Auth replace](../cases/a/auth-replace.md) |
| [vmTrace step timing and deltas](../decisions/H20.md) | [Call gas7400](../cases/a/call-gas7400.md) · [Call mcopy](../cases/a/call-mcopy.md) |
| [vmTrace numeric and optional metadata encoding](../decisions/H21.md) | [Auth clear](../cases/a/auth-clear.md) · [Auth replace](../cases/a/auth-replace.md) |
| [Precompile return bytes](../decisions/H22.md) | [Call identity](../cases/initial/call-identity.md) |
| [Special-action address matching](../decisions/H23.md) | [Filter all](../cases/a/filter-all.md) · [Filter both null](../cases/a/filter-both-null.md) |
| [Sibling failure isolation](../decisions/H24.md) | [Call siblings revert ok](../cases/a/call-siblings-revert-ok.md) · [Nested call outer0 value1 failed](../cases/precompile-values/nested-call-outer0-value1-failed.md) |
| [Well-formed errors for rejected raw transactions](../decisions/H25.md) | [Auth clear](../cases/a/auth-clear.md) · [Auth replace](../cases/a/auth-replace.md) |
| [Account deletion across Cancun](../decisions/H26.md) | [Destroy trace 55](../cases/fork-followup/destroy-trace-55.md) · [Destroy trace 56](../cases/fork-followup/destroy-trace-56.md) |
| [Filter execution across fork boundaries](../decisions/H27.md) | [Filter two blocks](../cases/a/filter-two-blocks.md) · [Filter 35](../cases/forks/filter-35.md) |
| [Historical state at system-operation boundaries](../decisions/H28.md) | [Beacon call 55](../cases/fork-followup/beacon-call-55.md) · [Beacon call 56](../cases/fork-followup/beacon-call-56.md) |
| [Precompile call-frame inclusion](../decisions/H29.md) | [Block 2](../cases/a/block-2.md) · [Filter all](../cases/a/filter-all.md) |
| [Omitted trace_filter range bounds](../decisions/H30.md) | [Filter no bounds](../cases/h30/filter-no-bounds.md) · [Filter to 2 implicit from](../cases/h30/filter-to-2-implicit-from.md) |
| [Omitted trace_callMany block](../decisions/H31.md) | [Call number default](../cases/h30/call-number-default.md) · [Call number latest](../cases/h30/call-number-latest.md) |
| [Trace block tags and pending state](../decisions/H32.md) (3.10.0-dev · 6eb5bc7c) | [Filter earliest](../cases/filter-tags/filter-earliest.md) · [Filter finalized](../cases/filter-tags/filter-finalized.md) |
| [Single-block hash selection in trace_filter](../decisions/H33.md) | [Filter blockhash](../cases/h30/filter-blockhash.md) · [Filter blockhash address from](../cases/h30/filter-blockhash-address-from.md) |

</details>

[Method availability](../decisions/H01.md) · [All decisions](../../decisions/README.md)

For setup gaps, exact run inventories and reproduction, see the [technical appendix](../technical.md).
