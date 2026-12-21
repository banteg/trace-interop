# Technical appendix

[Back to the maintainer overview](README.md)

Published builds checked at **2026-12-10T14:35:02.208047+00:00**. [Freshness preflight](../evidence/2026-12-10/eval/preflight.json) · [Build lock](../evidence/2026-12-10/eval/clients.lock.json). All corpora use this snapshot; later upstream changes require a new capture.

The human reports summarize selected assertions against a proposed specification. Agreement is not full conformance, and an RPC error can be the correct result for an invalid-input case. Setup failures are excluded from semantic assessment. Version and commit labels identify captured builds; channel identifiers in raw artifacts describe how updates are discovered.

Geth’s and Nimbus’s implementations were written against the draft, so their agreement is not an independent vote for the decisions. The [long history scenario](../docs/scenarios.md#unavailable-historical-state) includes Geth. Nimbus has no verified retention adapter. Its master reports the version of its latest release, so its commit identifies the build.

Anvil has no Engine API, so it is captured by [replaying each chain](../docs/usage.md#replica-captures) rather than through Hive. Every replayed block is compared with the fixture header; chains whose forks activate after genesis, reorgs and pruning are not captured for it.

## Test status key

- ✅ **Checked cases agree:** the evaluated cases match the proposed contract; not full conformance.
- ⚠️ **Differs:** at least one checked assertion differs from the proposal.
- 🛠️ **Fix submitted:** the build differs, lacks the method or is partially assessed, and linked PRs for its client and decision cover the measured difference. Each is open, or merged but not yet in the build: its commit, or for a library its release, is not in the build’s source or lockfile. The captured checks are unchanged; the marker leaves a build once the recorded uptake facts show the fix in it. A difference with only partial fixes keeps ⚠️, ⛔ or 🟡 and links them as “partial fix”. [Related PRs](../docs/client-fixes.md).
- ⛔ **Method unavailable:** the tested method is unsupported.
- 🟡 **Partially assessed:** some declared cases or topics were not evaluated.
- ⚪ **Not assessed:** no evaluated assertion establishes an outcome.
- 🚧 **Blocked:** a missing response, failed setup or earlier failure prevents this check.
- 🔎 **Control / not applicable:** reference evidence or a property that does not apply; never a semantic pass.
- ❔ **Policy open:** observed behavior is recorded without a settled assertion.

Build labels show versions and source commits. Test outcomes are separate from [policy agreement and harmonization](../decisions/README.md#status-key).

## Reproduction and machine-readable results

See [usage](../docs/usage.md) for commands and [stateful scenarios](../docs/scenarios.md) for setup requirements. [checks.json](checks.json) retains every assertion; [comparisons.json](comparisons.json) groups exact responses; [assessment.json](assessment.json) pins the specification and assessment source hashes. Each case links its original response and run manifest.

To reproduce one case, use its linked manifest and the exact client, corpus and case name:

```sh
uv run trace-interop run --lock evidence/2026-09-21/RUN/manifest.json \
  --clients CLIENT --corpus CORPUS --case "^CASE$" --output runs/reproduce
```

## Assertion coverage

Coverage below counts all selected trace observations, including missing responses and failed setup, separately from schema validation. Partially assessed means at least one assertion has a verdict and another is blocked or unassessed. This includes follow-on properties blocked by a client defect, unsupported methods, and missing independent evidence; it is a coverage label, not a client verdict. A checked assertion is not proof of the rest of the topic.

| Coverage | Observations |
| --- | --- |
| 🔎 Assessed | 19969 |
| 🟡 Partial | 31 |
| ⚪ Unassessed | 0 |
| 🚧 Blocked | 59 |
| 🔎 Control | 32 |


Of the partial observations, 31 already have a differing assertion; 0 have only support or evidence gaps alongside their checked assertions. Result-schema validation is reported separately.


### Unevaluated properties

Each row names the reason; controls and inapplicable properties do not count as passes. Counts are topic obligations, so one response may appear more than once.

| Topic | Disposition | Reason | Observations |
| --- | --- | --- | --- |
| H02 | not_applicable | The transaction is not in the chain: a missing transaction lookup is H06’s rule, not path selection. | 12 |
| H05 | blocked | No frames for 5 of the 5 selected transactions, first 0x827f578f78815feb24e5d992addb5d6d184958aad72d02c213271f4b4ac780ae; the result cannot show that rewards are omitted. | 1 |
| H05 | blocked | Scenario setup stopped: canonical RPC head did not become 0x05bc0a7b0dd6043ccebbe6a47d619277babc664a5b264641abb26efeffeb28db (last observed 0xd7e70d24537f8f821605fcfb4c155ff2dea60bd4f6681c94049cee82286bfdaf) | 2 |
| H06 | blocked | Cannot inspect this property: malformed_json. | 2 |
| H06 | blocked | Scenario setup stopped: canonical RPC head did not become 0x05bc0a7b0dd6043ccebbe6a47d619277babc664a5b264641abb26efeffeb28db (last observed 0xd7e70d24537f8f821605fcfb4c155ff2dea60bd4f6681c94049cee82286bfdaf) | 9 |
| H06 | blocked | Scenario setup stopped: canonical RPC head did not become 0xf0b1510b2a9c8d4c4bd1ff2c578ddbffc04741aa06b3cc8680a343741ef15e84 | 15 |
| H06 | control | Ledger reference; executable requirements are assessed by the linked topic cases. | 49 |
| H06 | not_applicable | The transaction exists: which frame a path selects, including null for a missing path, is H02’s rule. | 24 |
| H07 | control | Ledger reference; executable requirements are assessed by the linked topic cases. | 12 |
| H09 | blocked | Address selection differs from its reference; failure-bearing frame selection is not established. | 2 |
| H09 | blocked | No failed attempts ['call', 'create'] under the deepest executed frame at depth 1024. | 1 |
| H09 | blocked | No failed attempts ['call', 'create'] under the deepest executed frame at depth 1025. | 2 |
| H09 | blocked | No frame matches {'action': {'value': '0x1'}, 'traceAddress': [0], 'type': 'call'}. | 3 |
| H09 | blocked | No frame matches {'action': {'value': '0x1'}, 'traceAddress': [0], 'type': 'create'}. | 3 |
| H09 | blocked | No frame matches {'traceAddress': [1], 'type': 'create'}. | 1 |
| H14 | blocked | Cannot inspect this property: transport_error. | 1 |
| H14 | control | Ledger reference; executable requirements are assessed by the linked topic cases. | 44 |
| H14 | not_applicable | H03 owns this request’s rejection. 'garbage' is not valid under any of the given schemas | 12 |
| H14 | not_applicable | H32 owns this request’s rejection. '0xf5de2a84c954882baa45ac90c79baa2a966ddf7d8ea14d8a87e1e17c449d123e' is not valid under any of the given schemas; '0xf5de2a84c954882baa45ac90c79baa2a966ddf7d8ea14d8a87e1e17c449d123e' is not valid under any of the given schemas | 12 |
| H14 | not_applicable | H32 owns this request’s rejection. 'pending' is not valid under any of the given schemas; 'pending' is not valid under any of the given schemas | 12 |
| H14 | not_applicable | H32 owns this request’s rejection. {'blockHash': '0xf5de2a84c954882baa45ac90c79baa2a966ddf7d8ea14d8a87e1e17c449d123e'} is not valid under any of the given schemas; {'blockHash': '0xf5de2a84c954882baa45ac90c79baa2a966ddf7d8ea14d8a87e1e17c449d123e'} is not valid under any of the given schemas | 12 |
| H14 | not_applicable | H33 owns this request’s rejection. '0x2' is not of type 'null' | 12 |
| H14 | not_applicable | H33 owns this request’s rejection. '0xf5de2a84' is not valid under any of the given schemas | 12 |
| H14 | not_applicable | H33 owns this request’s rejection. {'blockHash': '0xf5de2a84c954882baa45ac90c79baa2a966ddf7d8ea14d8a87e1e17c449d123e'} is not valid under any of the given schemas | 12 |
| H15 | blocked | eth_call: funds execution halt; trace_call: This selection omits the root. Empty bytes alone cannot distinguish a halt from an empty return. | 16 |
| H15 | not_applicable | Rejected for funds, so there is no executed result to judge: rpc_error -32004 Upfront gas cost exceeds account balance (transaction up-front gas cost 0x1b1ae4d6e2ef500000 exceeds transaction sender. | 4 |
| H15 | not_applicable | Rejected for funds, so there is no executed result to judge: rpc_error -38014 call 0: insufficient funds for gas * price + value: address 0x7E5F4552091A69125d5DfCb7b8C2659029395Bdf have 100000000000. | 1 |
| H15 | not_applicable | Rejected for funds, so there is no executed result to judge: rpc_error -38014 first run for txIndex 0 error: insufficient funds for gas * price + value: address 0x7E5F4552091A69125d5DfCb7b8C26590293. | 2 |
| H15 | not_applicable | Rejected for funds, so there is no executed result to judge: rpc_error -38014 insufficient funds for gas * price + value: address 0x7E5F4552091A69125d5DfCb7b8C2659029395Bdf have 1000000000000000000. | 7 |
| H16 | not_applicable | For unsigned calls H16 defers to H15’s policy; this call’s fee accounting is judged under H15. | 36 |
| H16 | not_applicable | H15 owns this error, a funds validation rejection: Upfront gas cost exceeds account balance (transaction up-front gas cost 0x1b1ae4d6e2ef500000 exceeds transaction sender . There is no executed result to inspect. | 2 |
| H16 | not_applicable | H15 owns this error, a funds validation rejection: call 0: insufficient funds for gas * price + value: address 0x7E5F4552091A69125d5DfCb7b8C2659029395Bdf have 100000000000. There is no executed result to inspect. | 1 |
| H16 | not_applicable | H15 owns this error, a funds validation rejection: first run for txIndex 0 error: insufficient funds for gas * price + value: address 0x7E5F4552091A69125d5DfCb7b8C26590293. There is no executed result to inspect. | 2 |
| H16 | not_applicable | H15 owns this error, a funds validation rejection: insufficient funds for gas * price + value: address 0x7E5F4552091A69125d5DfCb7b8C2659029395Bdf have 1000000000000000000 . There is no executed result to inspect. | 2 |
| H16 | not_applicable | The signed transaction was correctly rejected before execution; execution-result properties do not apply. | 12 |
| H17 | not_applicable | The explicit block-selector extension is outside the two-argument baseline; H12 records which state it selects. | 12 |
| H17 | not_applicable | The signed transaction was correctly rejected before execution; execution-result properties do not apply. | 12 |
| H20 | not_applicable | The client rejected the large response, so there are no VM operations to inspect. | 2 |
| H23 | control | Ledger reference; executable requirements are assessed by the linked topic cases. | 12 |
| H25 | not_applicable | Completed the bundle, so no failure occurred after output existed. | 34 |
| H27 | control | Ledger reference; executable requirements are assessed by the linked topic cases. | 20 |
| H27 | control | Per-block reference response for the filter comparison. | 174 |
| H30 | control | Explicit-range reference for the earliest/default-range comparison; not a standalone default-selection assertion. | 12 |
| H32 | blocked | Scenario setup stopped: canonical RPC head did not become 0x05bc0a7b0dd6043ccebbe6a47d619277babc664a5b264641abb26efeffeb28db (last observed 0xd7e70d24537f8f821605fcfb4c155ff2dea60bd4f6681c94049cee82286bfdaf) | 2 |
| H32 | blocked | Scenario setup stopped: canonical RPC head did not become 0xf0b1510b2a9c8d4c4bd1ff2c578ddbffc04741aa06b3cc8680a343741ef15e84 | 20 |
| H32 | control | Explicit-range reference for the earliest/default-range comparison; not a standalone default-selection assertion. | 12 |
| H33 | blocked | Scenario setup stopped: canonical RPC head did not become 0xf0b1510b2a9c8d4c4bd1ff2c578ddbffc04741aa06b3cc8680a343741ef15e84 | 9 |
| H33 | control | Ledger reference; executable requirements are assessed by the linked topic cases. | 111 |

Eligibility is recomputed from the frozen head and independent scenario controls. `capture_eligible` in checks.json preserves the original capture decision; original summaries and wire observations are unchanged.

## Uncaptured declared cases

A decision declares the cases that are its evidence. A build that never ran one of them is not fully measured on that decision, whatever its other cases show, and the decision cannot harmonize until every native build has run them.

| Decision | Scenario | Cases | Builds without a capture |
| --- | --- | --- | --- |
| [H03](decisions/H03.md) | probes-forks | [rewards-window](cases/probes-forks/rewards-window.md), [sender-skip](cases/probes-forks/sender-skip.md) | Anvil 1.10.2-nightly · ebcdcce9, Anvil 1.10.1 · 7c15a1dd |
| [H05](decisions/H05.md) | fork-followup | [withdrawal-filter-52](cases/fork-followup/withdrawal-filter-52.md) | Anvil 1.10.2-nightly · ebcdcce9, Anvil 1.10.1 · 7c15a1dd |
| [H05](decisions/H05.md) | probes-forks | [genesis-block](cases/probes-forks/genesis-block.md), [genesis-filter](cases/probes-forks/genesis-filter.md), [genesis-range-rewards](cases/probes-forks/genesis-range-rewards.md), [genesis-replay](cases/probes-forks/genesis-replay.md) | Anvil 1.10.2-nightly · ebcdcce9, Anvil 1.10.1 · 7c15a1dd |
| [H05](decisions/H05.md) | reinclude | [moving/restore](cases/reinclude/moving/restore.md), [moving/switch](cases/reinclude/moving/switch.md) | Anvil 1.10.2-nightly · ebcdcce9, Anvil 1.10.1 · 7c15a1dd |
| [H06](decisions/H06.md) | probes-forks | [range-reversed](cases/probes-forks/range-reversed.md) | Anvil 1.10.2-nightly · ebcdcce9, Anvil 1.10.1 · 7c15a1dd |
| [H06](decisions/H06.md) | pruned-long | [old-block](cases/pruned-long/old-block.md), [old-filter](cases/pruned-long/old-filter.md), [old-replay](cases/pruned-long/old-replay.md), [old-transaction](cases/pruned-long/old-transaction.md) | Anvil 1.10.2-nightly · ebcdcce9, Anvil 1.10.1 · 7c15a1dd, Nimbus 0.4.5 · e2f4acfe |
| [H06](decisions/H06.md) | reinclude | [after/get](cases/reinclude/after/get.md), [after/replay](cases/reinclude/after/replay.md), [after/transaction](cases/reinclude/after/transaction.md), [before/get](cases/reinclude/before/get.md), [before/replay](cases/reinclude/before/replay.md), [before/transaction](cases/reinclude/before/transaction.md), [restored/get](cases/reinclude/restored/get.md), [restored/replay](cases/reinclude/restored/replay.md), [restored/transaction](cases/reinclude/restored/transaction.md) | Anvil 1.10.2-nightly · ebcdcce9, Anvil 1.10.1 · 7c15a1dd |
| [H06](decisions/H06.md) | reorg-safe | [after/call-hash-a-canonical](cases/reorg-safe/after/call-hash-a-canonical.md), [after/get-tail](cases/reorg-safe/after/get-tail.md), [after/many-hash-a-canonical](cases/reorg-safe/after/many-hash-a-canonical.md), [after/replay-tail](cases/reorg-safe/after/replay-tail.md), [after/transaction-tail](cases/reorg-safe/after/transaction-tail.md), [before/call-hash-b](cases/reorg-safe/before/call-hash-b.md), [before/get-tail](cases/reorg-safe/before/get-tail.md), [before/many-hash-b](cases/reorg-safe/before/many-hash-b.md), [before/replay-tail](cases/reorg-safe/before/replay-tail.md), [before/transaction-tail](cases/reorg-safe/before/transaction-tail.md), [restored/call-hash-b-canonical](cases/reorg-safe/restored/call-hash-b-canonical.md), [restored/get-tail](cases/reorg-safe/restored/get-tail.md), [restored/many-hash-b-canonical](cases/reorg-safe/restored/many-hash-b-canonical.md), [restored/replay-tail](cases/reorg-safe/restored/replay-tail.md), [restored/transaction-tail](cases/reorg-safe/restored/transaction-tail.md) | Anvil 1.10.2-nightly · ebcdcce9, Anvil 1.10.1 · 7c15a1dd |
| [H09](decisions/H09.md) | activation | [active-push0](cases/activation/active-push0.md), [before-push0](cases/activation/before-push0.md) | Anvil 1.10.2-nightly · ebcdcce9, Anvil 1.10.1 · 7c15a1dd |
| [H09](decisions/H09.md) | amsterdam | [before/call-create-precheck](cases/amsterdam/before/call-create-precheck.md), [before/many-create-precheck](cases/amsterdam/before/many-create-precheck.md), [fork/call-create-precheck](cases/amsterdam/fork/call-create-precheck.md), [fork/many-create-precheck](cases/amsterdam/fork/many-create-precheck.md) | Anvil 1.10.2-nightly · ebcdcce9, Anvil 1.10.1 · 7c15a1dd |
| [H09](decisions/H09.md) | probes-forks | [depth-limit](cases/probes-forks/depth-limit.md) | Anvil 1.10.2-nightly · ebcdcce9, Anvil 1.10.1 · 7c15a1dd |
| [H10](decisions/H10.md) | amsterdam | [before/call-create-deposit](cases/amsterdam/before/call-create-deposit.md), [before/call-create-revert](cases/amsterdam/before/call-create-revert.md), [before/call-sstore-clear](cases/amsterdam/before/call-sstore-clear.md), [before/call-sstore-new](cases/amsterdam/before/call-sstore-new.md), [before/many-create-deposit](cases/amsterdam/before/many-create-deposit.md), [before/many-create-revert](cases/amsterdam/before/many-create-revert.md), [before/many-sstore-clear](cases/amsterdam/before/many-sstore-clear.md), [before/many-sstore-new](cases/amsterdam/before/many-sstore-new.md), [before/transaction-call](cases/amsterdam/before/transaction-call.md), [fork/call-create-deposit](cases/amsterdam/fork/call-create-deposit.md), [fork/call-create-revert](cases/amsterdam/fork/call-create-revert.md), [fork/call-reservoir](cases/amsterdam/fork/call-reservoir.md), [fork/call-sstore-clear](cases/amsterdam/fork/call-sstore-clear.md), [fork/call-sstore-new](cases/amsterdam/fork/call-sstore-new.md), [fork/many-create-deposit](cases/amsterdam/fork/many-create-deposit.md), [fork/many-create-revert](cases/amsterdam/fork/many-create-revert.md), [fork/many-reservoir](cases/amsterdam/fork/many-reservoir.md), [fork/many-sstore-clear](cases/amsterdam/fork/many-sstore-clear.md), [fork/many-sstore-new](cases/amsterdam/fork/many-sstore-new.md), [fork/transaction-call](cases/amsterdam/fork/transaction-call.md) | Anvil 1.10.2-nightly · ebcdcce9, Anvil 1.10.1 · 7c15a1dd |
| [H10](decisions/H10.md) | amsterdam-signed | [authorization](cases/amsterdam-signed/authorization.md), [delegate-refill](cases/amsterdam-signed/delegate-refill.md), [delegate-spill](cases/amsterdam-signed/delegate-spill.md), [nested-create](cases/amsterdam-signed/nested-create.md), [selfdestruct](cases/amsterdam-signed/selfdestruct.md), [signed-reservoir](cases/amsterdam-signed/signed-reservoir.md), [value-call](cases/amsterdam-signed/value-call.md) | Anvil 1.10.2-nightly · ebcdcce9, Anvil 1.10.1 · 7c15a1dd |
| [H14](decisions/H14.md) | probes-forks | [filter-case-variant-member](cases/probes-forks/filter-case-variant-member.md), [filter-null-fromBlock](cases/probes-forks/filter-null-fromBlock.md), [filter-null-members](cases/probes-forks/filter-null-members.md), [filter-null-toBlock](cases/probes-forks/filter-null-toBlock.md), [fork-access-list-at](cases/probes-forks/fork-access-list-at.md), [fork-access-list-before](cases/probes-forks/fork-access-list-before.md), [fork-authorization-at](cases/probes-forks/fork-authorization-at.md), [fork-authorization-before](cases/probes-forks/fork-authorization-before.md), [fork-blob-at](cases/probes-forks/fork-blob-at.md), [fork-blob-before](cases/probes-forks/fork-blob-before.md), [fork-blob-empty-at](cases/probes-forks/fork-blob-empty-at.md), [fork-blob-empty-before](cases/probes-forks/fork-blob-empty-before.md), [fork-blob-fee-only-at](cases/probes-forks/fork-blob-fee-only-at.md), [fork-blob-fee-only-before](cases/probes-forks/fork-blob-fee-only-before.md), [fork-dynamic-fees-at](cases/probes-forks/fork-dynamic-fees-at.md), [fork-dynamic-fees-before](cases/probes-forks/fork-dynamic-fees-before.md), [fork-dynamic-fees-priced-at](cases/probes-forks/fork-dynamic-fees-priced-at.md), [fork-dynamic-fees-priced-before](cases/probes-forks/fork-dynamic-fees-priced-before.md), [fork-type1-before](cases/probes-forks/fork-type1-before.md), [fork-type2-before](cases/probes-forks/fork-type2-before.md), [fork-type3-before](cases/probes-forks/fork-type3-before.md), [fork-type4-before](cases/probes-forks/fork-type4-before.md) | Anvil 1.10.2-nightly · ebcdcce9, Anvil 1.10.1 · 7c15a1dd |
| [H19](decisions/H19.md) | amsterdam-signed | [authorization](cases/amsterdam-signed/authorization.md), [delegate-refill](cases/amsterdam-signed/delegate-refill.md), [delegate-spill](cases/amsterdam-signed/delegate-spill.md), [nested-create](cases/amsterdam-signed/nested-create.md), [selfdestruct](cases/amsterdam-signed/selfdestruct.md), [signed-reservoir](cases/amsterdam-signed/signed-reservoir.md), [value-call](cases/amsterdam-signed/value-call.md) | Anvil 1.10.2-nightly · ebcdcce9, Anvil 1.10.1 · 7c15a1dd |
| [H20](decisions/H20.md) | amsterdam | [fork/call-create-deposit](cases/amsterdam/fork/call-create-deposit.md), [fork/call-create-revert](cases/amsterdam/fork/call-create-revert.md), [fork/call-reservoir](cases/amsterdam/fork/call-reservoir.md), [fork/call-sstore-clear](cases/amsterdam/fork/call-sstore-clear.md), [fork/call-sstore-new](cases/amsterdam/fork/call-sstore-new.md), [fork/many-create-deposit](cases/amsterdam/fork/many-create-deposit.md), [fork/many-create-revert](cases/amsterdam/fork/many-create-revert.md), [fork/many-reservoir](cases/amsterdam/fork/many-reservoir.md), [fork/many-sstore-clear](cases/amsterdam/fork/many-sstore-clear.md), [fork/many-sstore-new](cases/amsterdam/fork/many-sstore-new.md) | Anvil 1.10.2-nightly · ebcdcce9, Anvil 1.10.1 · 7c15a1dd |
| [H20](decisions/H20.md) | amsterdam-signed | [authorization](cases/amsterdam-signed/authorization.md), [delegate-refill](cases/amsterdam-signed/delegate-refill.md), [delegate-spill](cases/amsterdam-signed/delegate-spill.md), [nested-create](cases/amsterdam-signed/nested-create.md), [selfdestruct](cases/amsterdam-signed/selfdestruct.md), [signed-reservoir](cases/amsterdam-signed/signed-reservoir.md), [value-call](cases/amsterdam-signed/value-call.md) | Anvil 1.10.2-nightly · ebcdcce9, Anvil 1.10.1 · 7c15a1dd |
| [H21](decisions/H21.md) | amsterdam | [before/call-create-deposit](cases/amsterdam/before/call-create-deposit.md), [before/call-create-revert](cases/amsterdam/before/call-create-revert.md), [before/call-sstore-clear](cases/amsterdam/before/call-sstore-clear.md), [before/call-sstore-new](cases/amsterdam/before/call-sstore-new.md), [before/many-create-deposit](cases/amsterdam/before/many-create-deposit.md), [before/many-create-revert](cases/amsterdam/before/many-create-revert.md), [before/many-sstore-clear](cases/amsterdam/before/many-sstore-clear.md), [before/many-sstore-new](cases/amsterdam/before/many-sstore-new.md), [fork/call-create-deposit](cases/amsterdam/fork/call-create-deposit.md), [fork/call-create-revert](cases/amsterdam/fork/call-create-revert.md), [fork/call-reservoir](cases/amsterdam/fork/call-reservoir.md), [fork/call-sstore-clear](cases/amsterdam/fork/call-sstore-clear.md), [fork/call-sstore-new](cases/amsterdam/fork/call-sstore-new.md), [fork/many-create-deposit](cases/amsterdam/fork/many-create-deposit.md), [fork/many-create-revert](cases/amsterdam/fork/many-create-revert.md), [fork/many-reservoir](cases/amsterdam/fork/many-reservoir.md), [fork/many-sstore-clear](cases/amsterdam/fork/many-sstore-clear.md), [fork/many-sstore-new](cases/amsterdam/fork/many-sstore-new.md) | Anvil 1.10.2-nightly · ebcdcce9, Anvil 1.10.1 · 7c15a1dd |
| [H21](decisions/H21.md) | amsterdam-signed | [authorization](cases/amsterdam-signed/authorization.md), [delegate-refill](cases/amsterdam-signed/delegate-refill.md), [delegate-spill](cases/amsterdam-signed/delegate-spill.md), [nested-create](cases/amsterdam-signed/nested-create.md), [selfdestruct](cases/amsterdam-signed/selfdestruct.md), [signed-reservoir](cases/amsterdam-signed/signed-reservoir.md), [value-call](cases/amsterdam-signed/value-call.md) | Anvil 1.10.2-nightly · ebcdcce9, Anvil 1.10.1 · 7c15a1dd |
| [H23](decisions/H23.md) | probes-forks | [rewards-intersection](cases/probes-forks/rewards-intersection.md), [rewards-intersection-default](cases/probes-forks/rewards-intersection-default.md), [rewards-to](cases/probes-forks/rewards-to.md), [rewards-union](cases/probes-forks/rewards-union.md) | Anvil 1.10.2-nightly · ebcdcce9, Anvil 1.10.1 · 7c15a1dd |
| [H26](decisions/H26.md) | fork-followup | [destroy-trace-55](cases/fork-followup/destroy-trace-55.md), [destroy-trace-56](cases/fork-followup/destroy-trace-56.md) | Anvil 1.10.2-nightly · ebcdcce9, Anvil 1.10.1 · 7c15a1dd |
| [H27](decisions/H27.md) | forks | [filter-across-36](cases/forks/filter-across-36.md), [filter-across-56](cases/forks/filter-across-56.md), [filter-across-60](cases/forks/filter-across-60.md) | Anvil 1.10.2-nightly · ebcdcce9, Anvil 1.10.1 · 7c15a1dd |
| [H28](decisions/H28.md) | fork-followup | [beacon-call-55](cases/fork-followup/beacon-call-55.md), [beacon-call-56](cases/fork-followup/beacon-call-56.md) | Anvil 1.10.2-nightly · ebcdcce9, Anvil 1.10.1 · 7c15a1dd |
| [H28](decisions/H28.md) | probes-forks | [_control/beacon-root-55](cases/probes-forks/_control/beacon-root-55.md), [_control/beacon-timestamp-55](cases/probes-forks/_control/beacon-timestamp-55.md), [beacon-many-55](cases/probes-forks/beacon-many-55.md), [beacon-many-56](cases/probes-forks/beacon-many-56.md), [beacon-trace-55](cases/probes-forks/beacon-trace-55.md), [beacon-trace-56](cases/probes-forks/beacon-trace-56.md) | Anvil 1.10.2-nightly · ebcdcce9, Anvil 1.10.1 · 7c15a1dd |
| [H29](decisions/H29.md) | activation | [active-cancun](cases/activation/active-cancun.md), [before-cancun](cases/activation/before-cancun.md) | Anvil 1.10.2-nightly · ebcdcce9, Anvil 1.10.1 · 7c15a1dd |
| [H29](decisions/H29.md) | activation-osaka | [active-osaka](cases/activation-osaka/active-osaka.md), [before-osaka](cases/activation-osaka/before-osaka.md) | Anvil 1.10.2-nightly · ebcdcce9, Anvil 1.10.1 · 7c15a1dd |
| [H29](decisions/H29.md) | amsterdam | [before/call-create-precheck](cases/amsterdam/before/call-create-precheck.md), [before/many-create-precheck](cases/amsterdam/before/many-create-precheck.md), [fork/call-create-precheck](cases/amsterdam/fork/call-create-precheck.md), [fork/many-create-precheck](cases/amsterdam/fork/many-create-precheck.md) | Anvil 1.10.2-nightly · ebcdcce9, Anvil 1.10.1 · 7c15a1dd |
| [H29](decisions/H29.md) | probes-forks | [depth-limit](cases/probes-forks/depth-limit.md) | Anvil 1.10.2-nightly · ebcdcce9, Anvil 1.10.1 · 7c15a1dd |
| [H32](decisions/H32.md) | pending | [trace/block](cases/pending/trace/block.md), [trace/replay](cases/pending/trace/replay.md) | Anvil 1.10.2-nightly · ebcdcce9, Anvil 1.10.1 · 7c15a1dd |
| [H32](decisions/H32.md) | pending-state | [simulate/call](cases/pending-state/simulate/call.md), [simulate/many](cases/pending-state/simulate/many.md) | Anvil 1.10.2-nightly · ebcdcce9, Anvil 1.10.1 · 7c15a1dd |
| [H32](decisions/H32.md) | reinclude | [moving/restore](cases/reinclude/moving/restore.md), [moving/switch](cases/reinclude/moving/switch.md) | Anvil 1.10.2-nightly · ebcdcce9, Anvil 1.10.1 · 7c15a1dd |
| [H32](decisions/H32.md) | reorg-safe | [after/call-hash-a](cases/reorg-safe/after/call-hash-a.md), [after/call-hash-a-object](cases/reorg-safe/after/call-hash-a-object.md), [after/call-hash-b](cases/reorg-safe/after/call-hash-b.md), [after/call-hash-b-canonical](cases/reorg-safe/after/call-hash-b-canonical.md), [after/many-hash-a](cases/reorg-safe/after/many-hash-a.md), [after/many-hash-a-object](cases/reorg-safe/after/many-hash-a-object.md), [after/many-hash-b](cases/reorg-safe/after/many-hash-b.md), [after/many-hash-b-canonical](cases/reorg-safe/after/many-hash-b-canonical.md), [before/call-hash-a](cases/reorg-safe/before/call-hash-a.md), [before/call-hash-a-canonical](cases/reorg-safe/before/call-hash-a-canonical.md), [before/many-hash-a](cases/reorg-safe/before/many-hash-a.md), [before/many-hash-a-canonical](cases/reorg-safe/before/many-hash-a-canonical.md), [restored/call-hash-a](cases/reorg-safe/restored/call-hash-a.md), [restored/call-hash-a-canonical](cases/reorg-safe/restored/call-hash-a-canonical.md), [restored/call-hash-b](cases/reorg-safe/restored/call-hash-b.md), [restored/call-hash-b-object](cases/reorg-safe/restored/call-hash-b-object.md), [restored/many-hash-a](cases/reorg-safe/restored/many-hash-a.md), [restored/many-hash-a-canonical](cases/reorg-safe/restored/many-hash-a-canonical.md), [restored/many-hash-b](cases/reorg-safe/restored/many-hash-b.md), [restored/many-hash-b-object](cases/reorg-safe/restored/many-hash-b-object.md) | Anvil 1.10.2-nightly · ebcdcce9, Anvil 1.10.1 · 7c15a1dd |
| [H33](decisions/H33.md) | reorg-safe | [after/filter-hash-a](cases/reorg-safe/after/filter-hash-a.md), [after/filter-hash-b](cases/reorg-safe/after/filter-hash-b.md), [before/filter-hash-a](cases/reorg-safe/before/filter-hash-a.md), [before/filter-hash-b](cases/reorg-safe/before/filter-hash-b.md), [restored/filter-hash-a](cases/reorg-safe/restored/filter-hash-a.md), [restored/filter-hash-b](cases/reorg-safe/restored/filter-hash-b.md) | Anvil 1.10.2-nightly · ebcdcce9, Anvil 1.10.1 · 7c15a1dd |

## Setup gaps

| Build | Scenario | Run evidence |
| --- | --- | --- |
| Nimbus · 0.4.5 · e2f4acfe | reinclude | [reinclude](../evidence/2026-12-11/supplement/reinclude/summary.json) |
| Nimbus · 0.4.5 · e2f4acfe | reorg-safe | [reorg-safe](../evidence/2026-12-10/eval/reorg-safe/summary.json) |

## Result-shape checks

These cases returned results that differ from the draft schema. The case pages retain the validation details; an unclassified schema failure is not silently counted as agreement.

| Case | Affected builds |
| --- | --- |
| [a/auth-replace](cases/a/auth-replace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [a/auth-set](cases/a/auth-set.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [a/auth-set-revert](cases/a/auth-set-revert.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [a/block-2](cases/a/block-2.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [a/call-destroy](cases/a/call-destroy.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [a/call-gas7400](cases/a/call-gas7400.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [a/call-mcopy](cases/a/call-mcopy.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [a/call-mixed-create](cases/a/call-mixed-create.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [a/call-return42](cases/a/call-return42.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [a/call-siblings-ok-revert](cases/a/call-siblings-ok-revert.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [a/call-siblings-revert-ok](cases/a/call-siblings-revert-ok.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [a/filter-all](cases/a/filter-all.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [a/filter-both-null](cases/a/filter-both-null.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [a/filter-creator-from](cases/a/filter-creator-from.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [a/filter-from-null](cases/a/filter-from-null.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [a/filter-from-only-intersection](cases/a/filter-from-only-intersection.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [a/filter-from-only-union](cases/a/filter-from-only-union.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [a/filter-page-0](cases/a/filter-page-0.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [a/filter-page-1](cases/a/filter-page-1.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [a/filter-snapshot](cases/a/filter-snapshot.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [a/filter-to-empty-from-set](cases/a/filter-to-empty-from-set.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [a/filter-to-null](cases/a/filter-to-null.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [a/filter-two-blocks](cases/a/filter-two-blocks.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [a/many-storage-write-revert-read](cases/a/many-storage-write-revert-read.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [a/transaction-tree](cases/a/transaction-tree.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [a/vm-only-nonempty-output](cases/a/vm-only-nonempty-output.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [activation/before-push0](cases/activation/before-push0.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [amsterdam/before/call-create-deposit](cases/amsterdam/before/call-create-deposit.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [amsterdam/before/call-create-revert](cases/amsterdam/before/call-create-revert.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [amsterdam/before/call-sstore-clear](cases/amsterdam/before/call-sstore-clear.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [amsterdam/before/call-sstore-new](cases/amsterdam/before/call-sstore-new.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [amsterdam/before/many-create-deposit](cases/amsterdam/before/many-create-deposit.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [amsterdam/before/many-create-revert](cases/amsterdam/before/many-create-revert.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [amsterdam/before/many-sstore-clear](cases/amsterdam/before/many-sstore-clear.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [amsterdam/before/many-sstore-new](cases/amsterdam/before/many-sstore-new.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [amsterdam/fork/call-create-deposit](cases/amsterdam/fork/call-create-deposit.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [amsterdam/fork/call-create-revert](cases/amsterdam/fork/call-create-revert.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [amsterdam/fork/call-reservoir](cases/amsterdam/fork/call-reservoir.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [amsterdam/fork/call-sstore-clear](cases/amsterdam/fork/call-sstore-clear.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [amsterdam/fork/call-sstore-new](cases/amsterdam/fork/call-sstore-new.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [amsterdam/fork/many-create-deposit](cases/amsterdam/fork/many-create-deposit.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [amsterdam/fork/many-create-revert](cases/amsterdam/fork/many-create-revert.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [amsterdam/fork/many-reservoir](cases/amsterdam/fork/many-reservoir.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [amsterdam/fork/many-sstore-clear](cases/amsterdam/fork/many-sstore-clear.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [amsterdam/fork/many-sstore-new](cases/amsterdam/fork/many-sstore-new.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [amsterdam/fork/transaction-call](cases/amsterdam/fork/transaction-call.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [amsterdam-signed/delegate-refill](cases/amsterdam-signed/delegate-refill.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [amsterdam-signed/delegate-spill](cases/amsterdam-signed/delegate-spill.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [amsterdam-signed/nested-create](cases/amsterdam-signed/nested-create.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [amsterdam-signed/selfdestruct](cases/amsterdam-signed/selfdestruct.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [amsterdam-signed/signed-reservoir](cases/amsterdam-signed/signed-reservoir.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [amsterdam-signed/value-call](cases/amsterdam-signed/value-call.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [callmany-isolation/write-revert-read/many-storage-write-revert-read](cases/callmany-isolation/write-revert-read/many-storage-write-revert-read.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [coverage/model-empty-runtime](cases/coverage/model-empty-runtime.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [coverage/model-environment](cases/coverage/model-environment.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [coverage/model-environment-free](cases/coverage/model-environment-free.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [coverage/model-mcopy](cases/coverage/model-mcopy.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [coverage/model-mcopy-overlap](cases/coverage/model-mcopy-overlap.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [coverage/model-mcopy-zero](cases/coverage/model-mcopy-zero.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [coverage/model-mload-existing](cases/coverage/model-mload-existing.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [coverage/model-mload-expansion](cases/coverage/model-mload-expansion.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [coverage/model-return42](cases/coverage/model-return42.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [coverage/model-revert](cases/coverage/model-revert.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/defaults-cap-only-positive/trace/stateDiff-vmTrace](cases/fee-compat/defaults-cap-only-positive/trace/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/defaults-cap-only-positive/trace/trace-stateDiff-vmTrace](cases/fee-compat/defaults-cap-only-positive/trace/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/defaults-cap-only-positive/trace/trace-vmTrace](cases/fee-compat/defaults-cap-only-positive/trace/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/defaults-cap-only-positive/trace/vmTrace](cases/fee-compat/defaults-cap-only-positive/trace/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/defaults-cap-only-zero/trace/stateDiff-vmTrace](cases/fee-compat/defaults-cap-only-zero/trace/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/defaults-cap-only-zero/trace/trace-stateDiff-vmTrace](cases/fee-compat/defaults-cap-only-zero/trace/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/defaults-cap-only-zero/trace/trace-vmTrace](cases/fee-compat/defaults-cap-only-zero/trace/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/defaults-cap-only-zero/trace/vmTrace](cases/fee-compat/defaults-cap-only-zero/trace/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/defaults-omitted/trace/stateDiff-vmTrace](cases/fee-compat/defaults-omitted/trace/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/defaults-omitted/trace/trace-stateDiff-vmTrace](cases/fee-compat/defaults-omitted/trace/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/defaults-omitted/trace/trace-vmTrace](cases/fee-compat/defaults-omitted/trace/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/defaults-omitted/trace/vmTrace](cases/fee-compat/defaults-omitted/trace/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/defaults-tip-only-zero/trace/stateDiff-vmTrace](cases/fee-compat/defaults-tip-only-zero/trace/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/defaults-tip-only-zero/trace/trace-stateDiff-vmTrace](cases/fee-compat/defaults-tip-only-zero/trace/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/defaults-tip-only-zero/trace/trace-vmTrace](cases/fee-compat/defaults-tip-only-zero/trace/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/defaults-tip-only-zero/trace/vmTrace](cases/fee-compat/defaults-tip-only-zero/trace/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/empty-sender-free/trace/stateDiff-vmTrace](cases/fee-compat/empty-sender-free/trace/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/empty-sender-free/trace/trace-stateDiff-vmTrace](cases/fee-compat/empty-sender-free/trace/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/empty-sender-free/trace/trace-vmTrace](cases/fee-compat/empty-sender-free/trace/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/empty-sender-free/trace/vmTrace](cases/fee-compat/empty-sender-free/trace/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/funding-free-exact/trace/stateDiff-vmTrace](cases/fee-compat/funding-free-exact/trace/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/funding-free-exact/trace/trace-stateDiff-vmTrace](cases/fee-compat/funding-free-exact/trace/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/funding-free-exact/trace/trace-vmTrace](cases/fee-compat/funding-free-exact/trace/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/funding-free-exact/trace/vmTrace](cases/fee-compat/funding-free-exact/trace/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/funding-legacy-exact/trace/stateDiff-vmTrace](cases/fee-compat/funding-legacy-exact/trace/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/funding-legacy-exact/trace/trace-stateDiff-vmTrace](cases/fee-compat/funding-legacy-exact/trace/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/funding-legacy-exact/trace/trace-vmTrace](cases/fee-compat/funding-legacy-exact/trace/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/funding-legacy-exact/trace/vmTrace](cases/fee-compat/funding-legacy-exact/trace/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/funding-typed-exact/trace/stateDiff-vmTrace](cases/fee-compat/funding-typed-exact/trace/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/funding-typed-exact/trace/trace-stateDiff-vmTrace](cases/fee-compat/funding-typed-exact/trace/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/funding-typed-exact/trace/trace-vmTrace](cases/fee-compat/funding-typed-exact/trace/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/funding-typed-exact/trace/vmTrace](cases/fee-compat/funding-typed-exact/trace/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/funding-typed-free-exact/trace/stateDiff-vmTrace](cases/fee-compat/funding-typed-free-exact/trace/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/funding-typed-free-exact/trace/trace-stateDiff-vmTrace](cases/fee-compat/funding-typed-free-exact/trace/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/funding-typed-free-exact/trace/trace-vmTrace](cases/fee-compat/funding-typed-free-exact/trace/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/funding-typed-free-exact/trace/vmTrace](cases/fee-compat/funding-typed-free-exact/trace/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/legacy-above-base/trace/stateDiff-vmTrace](cases/fee-compat/legacy-above-base/trace/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/legacy-above-base/trace/trace-stateDiff-vmTrace](cases/fee-compat/legacy-above-base/trace/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/legacy-above-base/trace/trace-vmTrace](cases/fee-compat/legacy-above-base/trace/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/legacy-above-base/trace/vmTrace](cases/fee-compat/legacy-above-base/trace/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/legacy-at-base/trace/stateDiff-vmTrace](cases/fee-compat/legacy-at-base/trace/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/legacy-at-base/trace/trace-stateDiff-vmTrace](cases/fee-compat/legacy-at-base/trace/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/legacy-at-base/trace/trace-vmTrace](cases/fee-compat/legacy-at-base/trace/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/legacy-at-base/trace/vmTrace](cases/fee-compat/legacy-at-base/trace/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/legacy-zero/trace/stateDiff-vmTrace](cases/fee-compat/legacy-zero/trace/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/legacy-zero/trace/trace-stateDiff-vmTrace](cases/fee-compat/legacy-zero/trace/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/legacy-zero/trace/trace-vmTrace](cases/fee-compat/legacy-zero/trace/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/legacy-zero/trace/vmTrace](cases/fee-compat/legacy-zero/trace/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/typed-at-base/trace/stateDiff-vmTrace](cases/fee-compat/typed-at-base/trace/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/typed-at-base/trace/trace-stateDiff-vmTrace](cases/fee-compat/typed-at-base/trace/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/typed-at-base/trace/trace-vmTrace](cases/fee-compat/typed-at-base/trace/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/typed-at-base/trace/vmTrace](cases/fee-compat/typed-at-base/trace/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/typed-cap-limited/trace/stateDiff-vmTrace](cases/fee-compat/typed-cap-limited/trace/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/typed-cap-limited/trace/trace-stateDiff-vmTrace](cases/fee-compat/typed-cap-limited/trace/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/typed-cap-limited/trace/trace-vmTrace](cases/fee-compat/typed-cap-limited/trace/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/typed-cap-limited/trace/vmTrace](cases/fee-compat/typed-cap-limited/trace/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/typed-tip-equals-cap/trace/stateDiff-vmTrace](cases/fee-compat/typed-tip-equals-cap/trace/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/typed-tip-equals-cap/trace/trace-stateDiff-vmTrace](cases/fee-compat/typed-tip-equals-cap/trace/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/typed-tip-equals-cap/trace/trace-vmTrace](cases/fee-compat/typed-tip-equals-cap/trace/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/typed-tip-equals-cap/trace/vmTrace](cases/fee-compat/typed-tip-equals-cap/trace/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/typed-tip-limited/trace/stateDiff-vmTrace](cases/fee-compat/typed-tip-limited/trace/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/typed-tip-limited/trace/trace-stateDiff-vmTrace](cases/fee-compat/typed-tip-limited/trace/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/typed-tip-limited/trace/trace-vmTrace](cases/fee-compat/typed-tip-limited/trace/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/typed-tip-limited/trace/vmTrace](cases/fee-compat/typed-tip-limited/trace/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/typed-zero-tip/trace/stateDiff-vmTrace](cases/fee-compat/typed-zero-tip/trace/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/typed-zero-tip/trace/trace-stateDiff-vmTrace](cases/fee-compat/typed-zero-tip/trace/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/typed-zero-tip/trace/trace-vmTrace](cases/fee-compat/typed-zero-tip/trace/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/typed-zero-tip/trace/vmTrace](cases/fee-compat/typed-zero-tip/trace/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/typed-zero/trace/stateDiff-vmTrace](cases/fee-compat/typed-zero/trace/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/typed-zero/trace/trace-stateDiff-vmTrace](cases/fee-compat/typed-zero/trace/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/typed-zero/trace/trace-vmTrace](cases/fee-compat/typed-zero/trace/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-compat/typed-zero/trace/vmTrace](cases/fee-compat/typed-zero/trace/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/defaults-cap-only-positive/call/stateDiff-vmTrace](cases/fee-policy/defaults-cap-only-positive/call/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/defaults-cap-only-positive/call/trace-stateDiff-vmTrace](cases/fee-policy/defaults-cap-only-positive/call/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/defaults-cap-only-positive/call/trace-vmTrace](cases/fee-policy/defaults-cap-only-positive/call/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/defaults-cap-only-positive/call/vmTrace](cases/fee-policy/defaults-cap-only-positive/call/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/defaults-cap-only-positive/many/stateDiff-vmTrace](cases/fee-policy/defaults-cap-only-positive/many/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/defaults-cap-only-positive/many/trace-stateDiff-vmTrace](cases/fee-policy/defaults-cap-only-positive/many/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/defaults-cap-only-positive/many/trace-vmTrace](cases/fee-policy/defaults-cap-only-positive/many/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/defaults-cap-only-positive/many/vmTrace](cases/fee-policy/defaults-cap-only-positive/many/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/defaults-cap-only-zero/call/stateDiff-vmTrace](cases/fee-policy/defaults-cap-only-zero/call/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/defaults-cap-only-zero/call/trace-stateDiff-vmTrace](cases/fee-policy/defaults-cap-only-zero/call/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/defaults-cap-only-zero/call/trace-vmTrace](cases/fee-policy/defaults-cap-only-zero/call/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/defaults-cap-only-zero/call/vmTrace](cases/fee-policy/defaults-cap-only-zero/call/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/defaults-cap-only-zero/many/stateDiff-vmTrace](cases/fee-policy/defaults-cap-only-zero/many/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/defaults-cap-only-zero/many/trace-stateDiff-vmTrace](cases/fee-policy/defaults-cap-only-zero/many/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/defaults-cap-only-zero/many/trace-vmTrace](cases/fee-policy/defaults-cap-only-zero/many/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/defaults-cap-only-zero/many/vmTrace](cases/fee-policy/defaults-cap-only-zero/many/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/defaults-omitted/call/stateDiff-vmTrace](cases/fee-policy/defaults-omitted/call/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/defaults-omitted/call/trace-stateDiff-vmTrace](cases/fee-policy/defaults-omitted/call/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/defaults-omitted/call/trace-vmTrace](cases/fee-policy/defaults-omitted/call/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/defaults-omitted/call/vmTrace](cases/fee-policy/defaults-omitted/call/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/defaults-omitted/many/stateDiff-vmTrace](cases/fee-policy/defaults-omitted/many/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/defaults-omitted/many/trace-stateDiff-vmTrace](cases/fee-policy/defaults-omitted/many/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/defaults-omitted/many/trace-vmTrace](cases/fee-policy/defaults-omitted/many/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/defaults-omitted/many/vmTrace](cases/fee-policy/defaults-omitted/many/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/defaults-tip-only-zero/call/stateDiff-vmTrace](cases/fee-policy/defaults-tip-only-zero/call/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/defaults-tip-only-zero/call/trace-stateDiff-vmTrace](cases/fee-policy/defaults-tip-only-zero/call/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/defaults-tip-only-zero/call/trace-vmTrace](cases/fee-policy/defaults-tip-only-zero/call/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/defaults-tip-only-zero/call/vmTrace](cases/fee-policy/defaults-tip-only-zero/call/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/defaults-tip-only-zero/many/stateDiff-vmTrace](cases/fee-policy/defaults-tip-only-zero/many/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/defaults-tip-only-zero/many/trace-stateDiff-vmTrace](cases/fee-policy/defaults-tip-only-zero/many/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/defaults-tip-only-zero/many/trace-vmTrace](cases/fee-policy/defaults-tip-only-zero/many/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/defaults-tip-only-zero/many/vmTrace](cases/fee-policy/defaults-tip-only-zero/many/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/empty-sender-free/call/stateDiff-vmTrace](cases/fee-policy/empty-sender-free/call/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/empty-sender-free/call/trace-stateDiff-vmTrace](cases/fee-policy/empty-sender-free/call/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/empty-sender-free/call/trace-vmTrace](cases/fee-policy/empty-sender-free/call/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/empty-sender-free/call/vmTrace](cases/fee-policy/empty-sender-free/call/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/empty-sender-free/many/stateDiff-vmTrace](cases/fee-policy/empty-sender-free/many/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/empty-sender-free/many/trace-stateDiff-vmTrace](cases/fee-policy/empty-sender-free/many/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/empty-sender-free/many/trace-vmTrace](cases/fee-policy/empty-sender-free/many/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/empty-sender-free/many/vmTrace](cases/fee-policy/empty-sender-free/many/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/funding-free-exact/call/stateDiff-vmTrace](cases/fee-policy/funding-free-exact/call/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/funding-free-exact/call/trace-stateDiff-vmTrace](cases/fee-policy/funding-free-exact/call/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/funding-free-exact/call/trace-vmTrace](cases/fee-policy/funding-free-exact/call/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/funding-free-exact/call/vmTrace](cases/fee-policy/funding-free-exact/call/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/funding-free-exact/many/stateDiff-vmTrace](cases/fee-policy/funding-free-exact/many/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/funding-free-exact/many/trace-stateDiff-vmTrace](cases/fee-policy/funding-free-exact/many/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/funding-free-exact/many/trace-vmTrace](cases/fee-policy/funding-free-exact/many/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/funding-free-exact/many/vmTrace](cases/fee-policy/funding-free-exact/many/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/funding-legacy-exact/call/stateDiff-vmTrace](cases/fee-policy/funding-legacy-exact/call/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/funding-legacy-exact/call/trace-stateDiff-vmTrace](cases/fee-policy/funding-legacy-exact/call/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/funding-legacy-exact/call/trace-vmTrace](cases/fee-policy/funding-legacy-exact/call/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/funding-legacy-exact/call/vmTrace](cases/fee-policy/funding-legacy-exact/call/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/funding-legacy-exact/many/stateDiff-vmTrace](cases/fee-policy/funding-legacy-exact/many/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/funding-legacy-exact/many/trace-stateDiff-vmTrace](cases/fee-policy/funding-legacy-exact/many/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/funding-legacy-exact/many/trace-vmTrace](cases/fee-policy/funding-legacy-exact/many/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/funding-legacy-exact/many/vmTrace](cases/fee-policy/funding-legacy-exact/many/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/funding-typed-exact/call/stateDiff-vmTrace](cases/fee-policy/funding-typed-exact/call/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/funding-typed-exact/call/trace-stateDiff-vmTrace](cases/fee-policy/funding-typed-exact/call/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/funding-typed-exact/call/trace-vmTrace](cases/fee-policy/funding-typed-exact/call/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/funding-typed-exact/call/vmTrace](cases/fee-policy/funding-typed-exact/call/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/funding-typed-exact/many/stateDiff-vmTrace](cases/fee-policy/funding-typed-exact/many/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/funding-typed-exact/many/trace-stateDiff-vmTrace](cases/fee-policy/funding-typed-exact/many/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/funding-typed-exact/many/trace-vmTrace](cases/fee-policy/funding-typed-exact/many/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/funding-typed-exact/many/vmTrace](cases/fee-policy/funding-typed-exact/many/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/funding-typed-free-exact/call/stateDiff-vmTrace](cases/fee-policy/funding-typed-free-exact/call/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/funding-typed-free-exact/call/trace-stateDiff-vmTrace](cases/fee-policy/funding-typed-free-exact/call/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/funding-typed-free-exact/call/trace-vmTrace](cases/fee-policy/funding-typed-free-exact/call/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/funding-typed-free-exact/call/vmTrace](cases/fee-policy/funding-typed-free-exact/call/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/funding-typed-free-exact/many/stateDiff-vmTrace](cases/fee-policy/funding-typed-free-exact/many/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/funding-typed-free-exact/many/trace-stateDiff-vmTrace](cases/fee-policy/funding-typed-free-exact/many/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/funding-typed-free-exact/many/trace-vmTrace](cases/fee-policy/funding-typed-free-exact/many/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/funding-typed-free-exact/many/vmTrace](cases/fee-policy/funding-typed-free-exact/many/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-above-base/call/stateDiff-vmTrace](cases/fee-policy/legacy-above-base/call/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-above-base/call/trace-stateDiff-vmTrace](cases/fee-policy/legacy-above-base/call/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-above-base/call/trace-vmTrace](cases/fee-policy/legacy-above-base/call/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-above-base/call/vmTrace](cases/fee-policy/legacy-above-base/call/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-above-base/many/stateDiff-vmTrace](cases/fee-policy/legacy-above-base/many/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-above-base/many/trace-stateDiff-vmTrace](cases/fee-policy/legacy-above-base/many/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-above-base/many/trace-vmTrace](cases/fee-policy/legacy-above-base/many/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-above-base/many/vmTrace](cases/fee-policy/legacy-above-base/many/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-at-base/call/stateDiff-vmTrace](cases/fee-policy/legacy-at-base/call/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-at-base/call/trace-stateDiff-vmTrace](cases/fee-policy/legacy-at-base/call/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-at-base/call/trace-vmTrace](cases/fee-policy/legacy-at-base/call/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-at-base/call/vmTrace](cases/fee-policy/legacy-at-base/call/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-at-base/many/stateDiff-vmTrace](cases/fee-policy/legacy-at-base/many/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-at-base/many/trace-stateDiff-vmTrace](cases/fee-policy/legacy-at-base/many/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-at-base/many/trace-vmTrace](cases/fee-policy/legacy-at-base/many/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-at-base/many/vmTrace](cases/fee-policy/legacy-at-base/many/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-out-of-gas-then-observe/many/stateDiff-vmTrace](cases/fee-policy/legacy-out-of-gas-then-observe/many/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-out-of-gas-then-observe/many/trace](cases/fee-policy/legacy-out-of-gas-then-observe/many/trace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-out-of-gas-then-observe/many/trace-stateDiff](cases/fee-policy/legacy-out-of-gas-then-observe/many/trace-stateDiff.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-out-of-gas-then-observe/many/trace-stateDiff-vmTrace](cases/fee-policy/legacy-out-of-gas-then-observe/many/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-out-of-gas-then-observe/many/trace-vmTrace](cases/fee-policy/legacy-out-of-gas-then-observe/many/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-out-of-gas-then-observe/many/vmTrace](cases/fee-policy/legacy-out-of-gas-then-observe/many/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-out-of-gas/call/stateDiff-vmTrace](cases/fee-policy/legacy-out-of-gas/call/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-out-of-gas/call/trace](cases/fee-policy/legacy-out-of-gas/call/trace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-out-of-gas/call/trace-stateDiff](cases/fee-policy/legacy-out-of-gas/call/trace-stateDiff.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-out-of-gas/call/trace-stateDiff-vmTrace](cases/fee-policy/legacy-out-of-gas/call/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-out-of-gas/call/trace-vmTrace](cases/fee-policy/legacy-out-of-gas/call/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-out-of-gas/call/vmTrace](cases/fee-policy/legacy-out-of-gas/call/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-out-of-gas/many/stateDiff-vmTrace](cases/fee-policy/legacy-out-of-gas/many/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-out-of-gas/many/trace](cases/fee-policy/legacy-out-of-gas/many/trace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-out-of-gas/many/trace-stateDiff](cases/fee-policy/legacy-out-of-gas/many/trace-stateDiff.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-out-of-gas/many/trace-stateDiff-vmTrace](cases/fee-policy/legacy-out-of-gas/many/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-out-of-gas/many/trace-vmTrace](cases/fee-policy/legacy-out-of-gas/many/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-out-of-gas/many/vmTrace](cases/fee-policy/legacy-out-of-gas/many/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-refund-then-observe/many/stateDiff-vmTrace](cases/fee-policy/legacy-refund-then-observe/many/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-refund-then-observe/many/trace-stateDiff-vmTrace](cases/fee-policy/legacy-refund-then-observe/many/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-refund-then-observe/many/trace-vmTrace](cases/fee-policy/legacy-refund-then-observe/many/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-refund-then-observe/many/vmTrace](cases/fee-policy/legacy-refund-then-observe/many/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-refund/call/stateDiff-vmTrace](cases/fee-policy/legacy-refund/call/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-refund/call/trace-stateDiff-vmTrace](cases/fee-policy/legacy-refund/call/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-refund/call/trace-vmTrace](cases/fee-policy/legacy-refund/call/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-refund/call/vmTrace](cases/fee-policy/legacy-refund/call/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-refund/many/stateDiff-vmTrace](cases/fee-policy/legacy-refund/many/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-refund/many/trace-stateDiff-vmTrace](cases/fee-policy/legacy-refund/many/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-refund/many/trace-vmTrace](cases/fee-policy/legacy-refund/many/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-refund/many/vmTrace](cases/fee-policy/legacy-refund/many/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-revert-then-observe/many/stateDiff-vmTrace](cases/fee-policy/legacy-revert-then-observe/many/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-revert-then-observe/many/trace](cases/fee-policy/legacy-revert-then-observe/many/trace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-revert-then-observe/many/trace-stateDiff](cases/fee-policy/legacy-revert-then-observe/many/trace-stateDiff.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-revert-then-observe/many/trace-stateDiff-vmTrace](cases/fee-policy/legacy-revert-then-observe/many/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-revert-then-observe/many/trace-vmTrace](cases/fee-policy/legacy-revert-then-observe/many/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-revert-then-observe/many/vmTrace](cases/fee-policy/legacy-revert-then-observe/many/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-revert/call/stateDiff-vmTrace](cases/fee-policy/legacy-revert/call/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-revert/call/trace](cases/fee-policy/legacy-revert/call/trace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-revert/call/trace-stateDiff](cases/fee-policy/legacy-revert/call/trace-stateDiff.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-revert/call/trace-stateDiff-vmTrace](cases/fee-policy/legacy-revert/call/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-revert/call/trace-vmTrace](cases/fee-policy/legacy-revert/call/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-revert/call/vmTrace](cases/fee-policy/legacy-revert/call/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-revert/many/stateDiff-vmTrace](cases/fee-policy/legacy-revert/many/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-revert/many/trace](cases/fee-policy/legacy-revert/many/trace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-revert/many/trace-stateDiff](cases/fee-policy/legacy-revert/many/trace-stateDiff.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-revert/many/trace-stateDiff-vmTrace](cases/fee-policy/legacy-revert/many/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-revert/many/trace-vmTrace](cases/fee-policy/legacy-revert/many/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-revert/many/vmTrace](cases/fee-policy/legacy-revert/many/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-zero/call/stateDiff-vmTrace](cases/fee-policy/legacy-zero/call/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-zero/call/trace-stateDiff-vmTrace](cases/fee-policy/legacy-zero/call/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-zero/call/trace-vmTrace](cases/fee-policy/legacy-zero/call/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-zero/call/vmTrace](cases/fee-policy/legacy-zero/call/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-zero/many/stateDiff-vmTrace](cases/fee-policy/legacy-zero/many/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-zero/many/trace-stateDiff-vmTrace](cases/fee-policy/legacy-zero/many/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-zero/many/trace-vmTrace](cases/fee-policy/legacy-zero/many/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/legacy-zero/many/vmTrace](cases/fee-policy/legacy-zero/many/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/mixed-legacy-free-priced-free/many/stateDiff-vmTrace](cases/fee-policy/mixed-legacy-free-priced-free/many/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/mixed-legacy-free-priced-free/many/trace-stateDiff-vmTrace](cases/fee-policy/mixed-legacy-free-priced-free/many/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/mixed-legacy-free-priced-free/many/trace-vmTrace](cases/fee-policy/mixed-legacy-free-priced-free/many/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/mixed-legacy-free-priced-free/many/vmTrace](cases/fee-policy/mixed-legacy-free-priced-free/many/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/mixed-legacy-priced-free-priced/many/stateDiff-vmTrace](cases/fee-policy/mixed-legacy-priced-free-priced/many/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/mixed-legacy-priced-free-priced/many/trace-stateDiff-vmTrace](cases/fee-policy/mixed-legacy-priced-free-priced/many/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/mixed-legacy-priced-free-priced/many/trace-vmTrace](cases/fee-policy/mixed-legacy-priced-free-priced/many/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/mixed-legacy-priced-free-priced/many/vmTrace](cases/fee-policy/mixed-legacy-priced-free-priced/many/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/mixed-legacy-selections/many/stateDiff](cases/fee-policy/mixed-legacy-selections/many/stateDiff.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/mixed-legacy-selections/many/stateDiff-vmTrace](cases/fee-policy/mixed-legacy-selections/many/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/mixed-legacy-selections/many/trace](cases/fee-policy/mixed-legacy-selections/many/trace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/mixed-legacy-selections/many/trace-stateDiff](cases/fee-policy/mixed-legacy-selections/many/trace-stateDiff.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/mixed-legacy-selections/many/trace-stateDiff-vmTrace](cases/fee-policy/mixed-legacy-selections/many/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/mixed-legacy-selections/many/trace-vmTrace](cases/fee-policy/mixed-legacy-selections/many/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/mixed-legacy-selections/many/vmTrace](cases/fee-policy/mixed-legacy-selections/many/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/mixed-typed-free-priced-free/many/stateDiff-vmTrace](cases/fee-policy/mixed-typed-free-priced-free/many/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/mixed-typed-free-priced-free/many/trace-stateDiff-vmTrace](cases/fee-policy/mixed-typed-free-priced-free/many/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/mixed-typed-free-priced-free/many/trace-vmTrace](cases/fee-policy/mixed-typed-free-priced-free/many/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/mixed-typed-free-priced-free/many/vmTrace](cases/fee-policy/mixed-typed-free-priced-free/many/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/mixed-typed-priced-free-priced/many/stateDiff-vmTrace](cases/fee-policy/mixed-typed-priced-free-priced/many/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/mixed-typed-priced-free-priced/many/trace-stateDiff-vmTrace](cases/fee-policy/mixed-typed-priced-free-priced/many/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/mixed-typed-priced-free-priced/many/trace-vmTrace](cases/fee-policy/mixed-typed-priced-free-priced/many/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/mixed-typed-priced-free-priced/many/vmTrace](cases/fee-policy/mixed-typed-priced-free-priced/many/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/mixed-typed-selections/many/stateDiff](cases/fee-policy/mixed-typed-selections/many/stateDiff.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/mixed-typed-selections/many/stateDiff-vmTrace](cases/fee-policy/mixed-typed-selections/many/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/mixed-typed-selections/many/trace](cases/fee-policy/mixed-typed-selections/many/trace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/mixed-typed-selections/many/trace-stateDiff](cases/fee-policy/mixed-typed-selections/many/trace-stateDiff.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/mixed-typed-selections/many/trace-stateDiff-vmTrace](cases/fee-policy/mixed-typed-selections/many/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/mixed-typed-selections/many/trace-vmTrace](cases/fee-policy/mixed-typed-selections/many/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/mixed-typed-selections/many/vmTrace](cases/fee-policy/mixed-typed-selections/many/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-at-base/call/stateDiff-vmTrace](cases/fee-policy/typed-at-base/call/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-at-base/call/trace-stateDiff-vmTrace](cases/fee-policy/typed-at-base/call/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-at-base/call/trace-vmTrace](cases/fee-policy/typed-at-base/call/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-at-base/call/vmTrace](cases/fee-policy/typed-at-base/call/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-at-base/many/stateDiff-vmTrace](cases/fee-policy/typed-at-base/many/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-at-base/many/trace-stateDiff-vmTrace](cases/fee-policy/typed-at-base/many/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-at-base/many/trace-vmTrace](cases/fee-policy/typed-at-base/many/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-at-base/many/vmTrace](cases/fee-policy/typed-at-base/many/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-cap-limited/call/stateDiff-vmTrace](cases/fee-policy/typed-cap-limited/call/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-cap-limited/call/trace-stateDiff-vmTrace](cases/fee-policy/typed-cap-limited/call/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-cap-limited/call/trace-vmTrace](cases/fee-policy/typed-cap-limited/call/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-cap-limited/call/vmTrace](cases/fee-policy/typed-cap-limited/call/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-cap-limited/many/stateDiff-vmTrace](cases/fee-policy/typed-cap-limited/many/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-cap-limited/many/trace-stateDiff-vmTrace](cases/fee-policy/typed-cap-limited/many/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-cap-limited/many/trace-vmTrace](cases/fee-policy/typed-cap-limited/many/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-cap-limited/many/vmTrace](cases/fee-policy/typed-cap-limited/many/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-out-of-gas-then-observe/many/stateDiff-vmTrace](cases/fee-policy/typed-out-of-gas-then-observe/many/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-out-of-gas-then-observe/many/trace](cases/fee-policy/typed-out-of-gas-then-observe/many/trace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-out-of-gas-then-observe/many/trace-stateDiff](cases/fee-policy/typed-out-of-gas-then-observe/many/trace-stateDiff.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-out-of-gas-then-observe/many/trace-stateDiff-vmTrace](cases/fee-policy/typed-out-of-gas-then-observe/many/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-out-of-gas-then-observe/many/trace-vmTrace](cases/fee-policy/typed-out-of-gas-then-observe/many/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-out-of-gas-then-observe/many/vmTrace](cases/fee-policy/typed-out-of-gas-then-observe/many/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-out-of-gas/call/stateDiff-vmTrace](cases/fee-policy/typed-out-of-gas/call/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-out-of-gas/call/trace](cases/fee-policy/typed-out-of-gas/call/trace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-out-of-gas/call/trace-stateDiff](cases/fee-policy/typed-out-of-gas/call/trace-stateDiff.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-out-of-gas/call/trace-stateDiff-vmTrace](cases/fee-policy/typed-out-of-gas/call/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-out-of-gas/call/trace-vmTrace](cases/fee-policy/typed-out-of-gas/call/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-out-of-gas/call/vmTrace](cases/fee-policy/typed-out-of-gas/call/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-out-of-gas/many/stateDiff-vmTrace](cases/fee-policy/typed-out-of-gas/many/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-out-of-gas/many/trace](cases/fee-policy/typed-out-of-gas/many/trace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-out-of-gas/many/trace-stateDiff](cases/fee-policy/typed-out-of-gas/many/trace-stateDiff.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-out-of-gas/many/trace-stateDiff-vmTrace](cases/fee-policy/typed-out-of-gas/many/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-out-of-gas/many/trace-vmTrace](cases/fee-policy/typed-out-of-gas/many/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-out-of-gas/many/vmTrace](cases/fee-policy/typed-out-of-gas/many/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-refund-then-observe/many/stateDiff-vmTrace](cases/fee-policy/typed-refund-then-observe/many/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-refund-then-observe/many/trace-stateDiff-vmTrace](cases/fee-policy/typed-refund-then-observe/many/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-refund-then-observe/many/trace-vmTrace](cases/fee-policy/typed-refund-then-observe/many/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-refund-then-observe/many/vmTrace](cases/fee-policy/typed-refund-then-observe/many/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-refund/call/stateDiff-vmTrace](cases/fee-policy/typed-refund/call/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-refund/call/trace-stateDiff-vmTrace](cases/fee-policy/typed-refund/call/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-refund/call/trace-vmTrace](cases/fee-policy/typed-refund/call/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-refund/call/vmTrace](cases/fee-policy/typed-refund/call/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-refund/many/stateDiff-vmTrace](cases/fee-policy/typed-refund/many/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-refund/many/trace-stateDiff-vmTrace](cases/fee-policy/typed-refund/many/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-refund/many/trace-vmTrace](cases/fee-policy/typed-refund/many/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-refund/many/vmTrace](cases/fee-policy/typed-refund/many/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-revert-then-observe/many/stateDiff-vmTrace](cases/fee-policy/typed-revert-then-observe/many/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-revert-then-observe/many/trace](cases/fee-policy/typed-revert-then-observe/many/trace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-revert-then-observe/many/trace-stateDiff](cases/fee-policy/typed-revert-then-observe/many/trace-stateDiff.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-revert-then-observe/many/trace-stateDiff-vmTrace](cases/fee-policy/typed-revert-then-observe/many/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-revert-then-observe/many/trace-vmTrace](cases/fee-policy/typed-revert-then-observe/many/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-revert-then-observe/many/vmTrace](cases/fee-policy/typed-revert-then-observe/many/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-revert/call/stateDiff-vmTrace](cases/fee-policy/typed-revert/call/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-revert/call/trace](cases/fee-policy/typed-revert/call/trace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-revert/call/trace-stateDiff](cases/fee-policy/typed-revert/call/trace-stateDiff.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-revert/call/trace-stateDiff-vmTrace](cases/fee-policy/typed-revert/call/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-revert/call/trace-vmTrace](cases/fee-policy/typed-revert/call/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-revert/call/vmTrace](cases/fee-policy/typed-revert/call/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-revert/many/stateDiff-vmTrace](cases/fee-policy/typed-revert/many/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-revert/many/trace](cases/fee-policy/typed-revert/many/trace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-revert/many/trace-stateDiff](cases/fee-policy/typed-revert/many/trace-stateDiff.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-revert/many/trace-stateDiff-vmTrace](cases/fee-policy/typed-revert/many/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-revert/many/trace-vmTrace](cases/fee-policy/typed-revert/many/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-revert/many/vmTrace](cases/fee-policy/typed-revert/many/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-tip-equals-cap/call/stateDiff-vmTrace](cases/fee-policy/typed-tip-equals-cap/call/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-tip-equals-cap/call/trace-stateDiff-vmTrace](cases/fee-policy/typed-tip-equals-cap/call/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-tip-equals-cap/call/trace-vmTrace](cases/fee-policy/typed-tip-equals-cap/call/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-tip-equals-cap/call/vmTrace](cases/fee-policy/typed-tip-equals-cap/call/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-tip-equals-cap/many/stateDiff-vmTrace](cases/fee-policy/typed-tip-equals-cap/many/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-tip-equals-cap/many/trace-stateDiff-vmTrace](cases/fee-policy/typed-tip-equals-cap/many/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-tip-equals-cap/many/trace-vmTrace](cases/fee-policy/typed-tip-equals-cap/many/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-tip-equals-cap/many/vmTrace](cases/fee-policy/typed-tip-equals-cap/many/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-tip-limited/call/stateDiff-vmTrace](cases/fee-policy/typed-tip-limited/call/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-tip-limited/call/trace-stateDiff-vmTrace](cases/fee-policy/typed-tip-limited/call/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-tip-limited/call/trace-vmTrace](cases/fee-policy/typed-tip-limited/call/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-tip-limited/call/vmTrace](cases/fee-policy/typed-tip-limited/call/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-tip-limited/many/stateDiff-vmTrace](cases/fee-policy/typed-tip-limited/many/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-tip-limited/many/trace-stateDiff-vmTrace](cases/fee-policy/typed-tip-limited/many/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-tip-limited/many/trace-vmTrace](cases/fee-policy/typed-tip-limited/many/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-tip-limited/many/vmTrace](cases/fee-policy/typed-tip-limited/many/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-zero-tip/call/stateDiff-vmTrace](cases/fee-policy/typed-zero-tip/call/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-zero-tip/call/trace-stateDiff-vmTrace](cases/fee-policy/typed-zero-tip/call/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-zero-tip/call/trace-vmTrace](cases/fee-policy/typed-zero-tip/call/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-zero-tip/call/vmTrace](cases/fee-policy/typed-zero-tip/call/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-zero-tip/many/stateDiff-vmTrace](cases/fee-policy/typed-zero-tip/many/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-zero-tip/many/trace-stateDiff-vmTrace](cases/fee-policy/typed-zero-tip/many/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-zero-tip/many/trace-vmTrace](cases/fee-policy/typed-zero-tip/many/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-zero-tip/many/vmTrace](cases/fee-policy/typed-zero-tip/many/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-zero/call/stateDiff-vmTrace](cases/fee-policy/typed-zero/call/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-zero/call/trace-stateDiff-vmTrace](cases/fee-policy/typed-zero/call/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-zero/call/trace-vmTrace](cases/fee-policy/typed-zero/call/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-zero/call/vmTrace](cases/fee-policy/typed-zero/call/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-zero/many/stateDiff-vmTrace](cases/fee-policy/typed-zero/many/stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-zero/many/trace-stateDiff-vmTrace](cases/fee-policy/typed-zero/many/trace-stateDiff-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-zero/many/trace-vmTrace](cases/fee-policy/typed-zero/many/trace-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fee-policy/typed-zero/many/vmTrace](cases/fee-policy/typed-zero/many/vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [filter-tags/_reference/block/0x2](cases/filter-tags/_reference/block/0x2.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [filter-tags/filter-earliest](cases/filter-tags/filter-earliest.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fork-followup/_reference/block/0x33](cases/fork-followup/_reference/block/0x33.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fork-followup/_reference/block/0x35](cases/fork-followup/_reference/block/0x35.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fork-followup/beacon-call-55](cases/fork-followup/beacon-call-55.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fork-followup/destroy-trace-55](cases/fork-followup/destroy-trace-55.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [fork-followup/destroy-trace-56](cases/fork-followup/destroy-trace-56.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [forks/block-36](cases/forks/block-36.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [forks/block-48](cases/forks/block-48.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [forks/block-51](cases/forks/block-51.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [forks/block-60](cases/forks/block-60.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [forks/destroy-trace-55](cases/forks/destroy-trace-55.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [forks/destroy-trace-56](cases/forks/destroy-trace-56.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [forks/filter-36](cases/forks/filter-36.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [forks/filter-48](cases/forks/filter-48.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [forks/filter-51](cases/forks/filter-51.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [forks/filter-60](cases/forks/filter-60.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [forks/filter-across-36](cases/forks/filter-across-36.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [forks/filter-across-48](cases/forks/filter-across-48.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [forks/filter-across-52](cases/forks/filter-across-52.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [forks/filter-across-56](cases/forks/filter-across-56.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [forks/filter-across-60](cases/forks/filter-across-60.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [forks/mcopy-trace-55](cases/forks/mcopy-trace-55.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [forks/mcopy-trace-56](cases/forks/mcopy-trace-56.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [forks/replay-36](cases/forks/replay-36.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [forks/replay-48](cases/forks/replay-48.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [forks/replay-51](cases/forks/replay-51.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [forks/replay-60](cases/forks/replay-60.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [h30/_reference/block/0x2](cases/h30/_reference/block/0x2.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [h30/filter-block-2](cases/h30/filter-block-2.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [h30/filter-block-2-address-from](cases/h30/filter-block-2-address-from.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [h30/filter-block-2-address-to](cases/h30/filter-block-2-address-to.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [h30/filter-block-2-union](cases/h30/filter-block-2-union.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [h30/filter-blockhash](cases/h30/filter-blockhash.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [h30/filter-blockhash-address-from](cases/h30/filter-blockhash-address-from.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [h30/filter-blockhash-address-to](cases/h30/filter-blockhash-address-to.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [h30/filter-blockhash-null](cases/h30/filter-blockhash-null.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [h30/filter-blockhash-null-bounds](cases/h30/filter-blockhash-null-bounds.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [h30/filter-blockhash-union](cases/h30/filter-blockhash-union.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [initial/block-tree](cases/initial/block-tree.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [initial/call-constructor](cases/initial/call-constructor.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [initial/call-constructor-priced](cases/initial/call-constructor-priced.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [initial/call-many](cases/initial/call-many.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [initial/call-many-priced](cases/initial/call-many-priced.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [initial/call-tree-trace](cases/initial/call-tree-trace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [initial/call-tree-trace-priced](cases/initial/call-tree-trace-priced.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [initial/call-tree-vmTrace](cases/initial/call-tree-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [initial/call-tree-vmTrace-priced](cases/initial/call-tree-vmTrace-priced.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [initial/filter-all](cases/initial/filter-all.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [initial/filter-empty](cases/initial/filter-empty.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [initial/filter-from](cases/initial/filter-from.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [initial/filter-union](cases/initial/filter-union.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [initial/get-one](cases/initial/get-one.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [initial/replay-block-tree](cases/initial/replay-block-tree.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [initial/replay-revert-trace](cases/initial/replay-revert-trace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [initial/replay-revert-vmTrace](cases/initial/replay-revert-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [initial/replay-tree-trace](cases/initial/replay-tree-trace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [initial/replay-tree-vmTrace](cases/initial/replay-tree-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [initial/transaction-revert](cases/initial/transaction-revert.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [initial/transaction-tree](cases/initial/transaction-tree.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [mined-probes/block-2](cases/mined-probes/block-2.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [mined-probes/block-3](cases/mined-probes/block-3.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [mined-probes/filter-failed-create-creator](cases/mined-probes/filter-failed-create-creator.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [mined-probes/filter-failed-create-union](cases/mined-probes/filter-failed-create-union.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [mined-probes/filter-failed-nested-create-creator](cases/mined-probes/filter-failed-nested-create-creator.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [mined-probes/replay-beacon-root-read](cases/mined-probes/replay-beacon-root-read.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [mined-probes/replay-block-2](cases/mined-probes/replay-block-2.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [mined-probes/replay-block-3](cases/mined-probes/replay-block-3.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [mined-probes/replay-create-destroy-absent](cases/mined-probes/replay-create-destroy-absent.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [mined-probes/replay-create-destroy-prefunded](cases/mined-probes/replay-create-destroy-prefunded.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [mined-probes/replay-create-revert](cases/mined-probes/replay-create-revert.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [mined-probes/replay-factory-create-revert](cases/mined-probes/replay-factory-create-revert.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [mined-probes/replay-history-read](cases/mined-probes/replay-history-read.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [mined-probes/replay-refund-capped](cases/mined-probes/replay-refund-capped.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [mined-probes/replay-refund-clear](cases/mined-probes/replay-refund-clear.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [mined-probes/replay-selfdestruct-self](cases/mined-probes/replay-selfdestruct-self.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [mined-probes/transaction-beacon-root-read](cases/mined-probes/transaction-beacon-root-read.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [mined-probes/transaction-create-revert](cases/mined-probes/transaction-create-revert.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [mined-probes/transaction-factory-create-revert](cases/mined-probes/transaction-factory-create-revert.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [precompile-values/nested-call-outer0-value1-failed](cases/precompile-values/nested-call-outer0-value1-failed.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [precompile-values/nested-call-outer0-value1-success](cases/precompile-values/nested-call-outer0-value1-success.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [precompile-values/nested-call-outer1-value0-failed](cases/precompile-values/nested-call-outer1-value0-failed.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [precompile-values/nested-call-outer1-value0-success](cases/precompile-values/nested-call-outer1-value0-success.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [precompile-values/nested-callcode-outer0-value1-failed](cases/precompile-values/nested-callcode-outer0-value1-failed.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [precompile-values/nested-callcode-outer0-value1-success](cases/precompile-values/nested-callcode-outer0-value1-success.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [precompile-values/nested-callcode-outer1-value0-failed](cases/precompile-values/nested-callcode-outer1-value0-failed.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [precompile-values/nested-callcode-outer1-value0-success](cases/precompile-values/nested-callcode-outer1-value0-success.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [precompiles/nested-call-value0-failed](cases/precompiles/nested-call-value0-failed.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [precompiles/nested-call-value0-success](cases/precompiles/nested-call-value0-success.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [precompiles/nested-call-value1-failed](cases/precompiles/nested-call-value1-failed.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [precompiles/nested-call-value1-success](cases/precompiles/nested-call-value1-success.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [precompiles/nested-callcode-value0-failed](cases/precompiles/nested-callcode-value0-failed.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [precompiles/nested-callcode-value0-success](cases/precompiles/nested-callcode-value0-success.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [precompiles/nested-callcode-value1-failed](cases/precompiles/nested-callcode-value1-failed.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [precompiles/nested-callcode-value1-success](cases/precompiles/nested-callcode-value1-success.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [precompiles/nested-delegatecall-value0-failed](cases/precompiles/nested-delegatecall-value0-failed.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [precompiles/nested-delegatecall-value0-success](cases/precompiles/nested-delegatecall-value0-success.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [precompiles/nested-delegatecall-value1-failed](cases/precompiles/nested-delegatecall-value1-failed.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [precompiles/nested-delegatecall-value1-success](cases/precompiles/nested-delegatecall-value1-success.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [precompiles/nested-staticcall-value0-failed](cases/precompiles/nested-staticcall-value0-failed.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [precompiles/nested-staticcall-value0-success](cases/precompiles/nested-staticcall-value0-success.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [precompiles/root-failed](cases/precompiles/root-failed.md) | Besu 26.12-develop · af034515 |
| [probes-forks/beacon-many-55](cases/probes-forks/beacon-many-55.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [probes-forks/beacon-trace-55](cases/probes-forks/beacon-trace-55.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [probes-forks/filter-null-toBlock](cases/probes-forks/filter-null-toBlock.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [probes-forks/filter-omitted-toBlock](cases/probes-forks/filter-omitted-toBlock.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [probes-forks/many-rewrite-delete-storage](cases/probes-forks/many-rewrite-delete-storage.md) | Nethermind 2.3.0 · 8b187c8c |
| [probes-prague/create-code-deposit-oog](cases/probes-prague/create-code-deposit-oog.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [probes-prague/create-code-size-limit](cases/probes-prague/create-code-size-limit.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [probes-prague/create-ef-prefix](cases/probes-prague/create-ef-prefix.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [probes-prague/create-reverted](cases/probes-prague/create-reverted.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [probes-prague/create2-collision](cases/probes-prague/create2-collision.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [probes-prague/precheck-call-value](cases/probes-prague/precheck-call-value.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [probes-prague/precheck-create-value](cases/probes-prague/precheck-create-value.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [probes-prague/vm-mcopy-deposit-oog](cases/probes-prague/vm-mcopy-deposit-oog.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [probes-prague/vm-mcopy-deposit-oog-nested](cases/probes-prague/vm-mcopy-deposit-oog-nested.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [probes-prague/vm-off-end](cases/probes-prague/vm-off-end.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [probes-prague/vm-push-order](cases/probes-prague/vm-push-order.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [probes-prague/vm-push2-short](cases/probes-prague/vm-push2-short.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [probes-prague/vm-push32-empty](cases/probes-prague/vm-push32-empty.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [probes-prague/vm-push32-short](cases/probes-prague/vm-push32-short.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [probes-prague/vm-return-deposit-oog](cases/probes-prague/vm-return-deposit-oog.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [probes-prague/vm-return-deposit-oog-nested](cases/probes-prague/vm-return-deposit-oog-nested.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [probes-prague/vm-return-oog](cases/probes-prague/vm-return-oog.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [probes-prague/vm-return-oog-nested](cases/probes-prague/vm-return-oog-nested.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [probes-prague/vm-store](cases/probes-prague/vm-store.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [probes-prague/vm-store-vm-only](cases/probes-prague/vm-store-vm-only.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [raw-validation/raw-validation-create-valid-all](cases/raw-validation/raw-validation-create-valid-all.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [raw-validation/raw-validation-create-valid-vmTrace](cases/raw-validation/raw-validation-create-valid-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [raw-validation/raw-validation-delegated-sender-valid-all](cases/raw-validation/raw-validation-delegated-sender-valid-all.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [raw-validation/raw-validation-delegated-sender-valid-vmTrace](cases/raw-validation/raw-validation-delegated-sender-valid-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [raw-validation/raw-validation-execution-oog-valid-all](cases/raw-validation/raw-validation-execution-oog-valid-all.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [raw-validation/raw-validation-execution-oog-valid-trace](cases/raw-validation/raw-validation-execution-oog-valid-trace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [raw-validation/raw-validation-execution-oog-valid-vmTrace](cases/raw-validation/raw-validation-execution-oog-valid-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [raw-validation/raw-validation-valid-all](cases/raw-validation/raw-validation-valid-all.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [raw-validation/raw-validation-valid-vmTrace](cases/raw-validation/raw-validation-valid-vmTrace.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [reorg-safe/before/filter-tail](cases/reorg-safe/before/filter-tail.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [reorg-safe/restored/filter-tail](cases/reorg-safe/restored/filter-tail.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [repeat/auth-set-revert](cases/repeat/auth-set-revert.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [repeat/call-gas7400](cases/repeat/call-gas7400.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [repeat/call-mcopy](cases/repeat/call-mcopy.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [repeat/call-mixed-create](cases/repeat/call-mixed-create.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [repeat/call-return42](cases/repeat/call-return42.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [repeat/call-siblings-revert-ok](cases/repeat/call-siblings-revert-ok.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [repeat/constructor](cases/repeat/constructor.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [repeat/many-storage-write-revert-read](cases/repeat/many-storage-write-revert-read.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [rpc-limits/response-large](cases/rpc-limits/response-large.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [rpc-limits/response-small](cases/rpc-limits/response-small.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [transition/builtin-halt](cases/transition/builtin-halt.md) | Besu 26.12-develop · af034515 |
| [transition/delegate-marker](cases/transition/delegate-marker.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [transition/delegate-one-hop](cases/transition/delegate-one-hop.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [transition/filter-credit](cases/transition/filter-credit.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [transition/nested-call](cases/transition/nested-call.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [transition/nested-delegatecall](cases/transition/nested-delegatecall.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [transition/static-write](cases/transition/static-write.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [vm-edges/call-window-0](cases/vm-edges/call-window-0.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [vm-edges/call-window-0-mstore8](cases/vm-edges/call-window-0-mstore8.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [vm-edges/call-window-1](cases/vm-edges/call-window-1.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [vm-edges/call-window-1-mstore8](cases/vm-edges/call-window-1-mstore8.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [vm-edges/call-window-4](cases/vm-edges/call-window-4.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [vm-edges/call-window-4-mstore8](cases/vm-edges/call-window-4-mstore8.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [vm-edges/delegatecall-window-0](cases/vm-edges/delegatecall-window-0.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [vm-edges/delegatecall-window-0-mstore8](cases/vm-edges/delegatecall-window-0-mstore8.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [vm-edges/delegatecall-window-1](cases/vm-edges/delegatecall-window-1.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [vm-edges/delegatecall-window-1-mstore8](cases/vm-edges/delegatecall-window-1-mstore8.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [vm-edges/delegatecall-window-4](cases/vm-edges/delegatecall-window-4.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [vm-edges/delegatecall-window-4-mstore8](cases/vm-edges/delegatecall-window-4-mstore8.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [vm-edges/empty-account](cases/vm-edges/empty-account.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [vm-edges/funded-eoa](cases/vm-edges/funded-eoa.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [vm-edges/repeat-invalid](cases/vm-edges/repeat-invalid.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [vm-edges/repeat-underflow](cases/vm-edges/repeat-underflow.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [vm-edges/root-bls](cases/vm-edges/root-bls.md) | Besu 26.12-develop · af034515 |
| [vm-edges/root-bn254](cases/vm-edges/root-bn254.md) | Besu 26.12-develop · af034515 |
| [vm-edges/zero-calldatacopy](cases/vm-edges/zero-calldatacopy.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [vm-edges/zero-codecopy](cases/vm-edges/zero-codecopy.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [vm-edges/zero-extcodecopy](cases/vm-edges/zero-extcodecopy.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [vm-edges/zero-mcopy](cases/vm-edges/zero-mcopy.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |
| [vm-edges/zero-returndatacopy](cases/vm-edges/zero-returndatacopy.md) | Besu 26.12-develop · af034515, Besu 26.11.3 · 88978bb4 |

## Runs

Capture completeness records whether requests finished, not whether their results match the proposal.

| Run | Corpus | Capture complete |
| --- | --- | --- |
| [initial](../evidence/2026-12-10/eval/initial/manifest.json) | initial | ✅ Yes |
| [a](../evidence/2026-12-11/recapture/a/manifest.json) | a | ⚠️ No |
| [repeat](../evidence/2026-12-10/eval/repeat/manifest.json) | repeat | ✅ Yes |
| [forks](../evidence/2026-12-10/eval/forks/manifest.json) | forks | ✅ Yes |
| [fork-followup](../evidence/2026-12-10/eval/fork-followup/manifest.json) | fork-followup | ✅ Yes |
| [precompiles](../evidence/2026-12-10/eval/precompiles/manifest.json) | precompiles | ✅ Yes |
| [precompile-values](../evidence/2026-12-10/eval/precompile-values/manifest.json) | precompile-values | ✅ Yes |
| [raw-validation](../evidence/2026-12-10/eval/raw-validation/manifest.json) | raw-validation | ✅ Yes |
| [coverage](../evidence/2026-12-10/eval/coverage/manifest.json) | coverage | ✅ Yes |
| [fee-policy](../evidence/2026-12-10/eval/fee-policy/manifest.json) | fee-policy | ✅ Yes |
| [fee-compat](../evidence/2026-12-10/eval/fee-compat/manifest.json) | fee-compat | ✅ Yes |
| [callmany-isolation](../evidence/2026-12-10/eval/callmany-isolation/manifest.json) | callmany-isolation | ✅ Yes |
| [h30](../evidence/2026-12-10/eval/h30/manifest.json) | h30 | ✅ Yes |
| [pending](../evidence/2026-12-10/eval/pending/manifest.json) | pending | ✅ Yes |
| [raw-selector](../evidence/2026-12-10/eval/raw-selector/manifest.json) | raw-selector | ✅ Yes |
| [probes-prague](../evidence/2026-12-21/recapture/probes-prague/manifest.json) | probes-prague | ✅ Yes |
| [probes-forks](../evidence/2026-12-10/eval/probes-forks/manifest.json) | probes-forks | ✅ Yes |
| [mined-probes](../evidence/2026-12-10/eval/mined-probes/manifest.json) | mined-probes | ✅ Yes |
| [reorg-safe](../evidence/2026-12-10/eval/reorg-safe/manifest.json) | reorg-safe | ⚠️ No |
| [pruned](../evidence/2026-12-10/eval/pruned/manifest.json) | pruned | ✅ Yes |
| [amsterdam](../evidence/2026-12-10/eval/amsterdam/manifest.json) | amsterdam | ✅ Yes |
| [vm-edges](../evidence/2026-12-11/supplement/vm-edges/manifest.json) | vm-edges | ✅ Yes |
| [rpc-limits](../evidence/2026-12-11/supplement/rpc-limits/manifest.json) | rpc-limits | ✅ Yes |
| [pruned-long](../evidence/2026-12-11/supplement/pruned-long/manifest.json) | pruned-long | ✅ Yes |
| [reinclude](../evidence/2026-12-11/supplement/reinclude/manifest.json) | reinclude | ⚠️ No |
| [amsterdam-signed](../evidence/2026-12-11/supplement/amsterdam-signed/manifest.json) | amsterdam-signed | ✅ Yes |
| [transition](../evidence/2026-12-11/supplement/transition/manifest.json) | transition | ✅ Yes |
| [activation](../evidence/2026-12-11/supplement/activation/manifest.json) | activation | ✅ Yes |
| [activation-osaka](../evidence/2026-12-11/supplement/activation-osaka/manifest.json) | activation-osaka | ✅ Yes |
| [pending-state](../evidence/2026-12-11/supplement/pending-state/manifest.json) | pending-state | ✅ Yes |
| [filter-tags](../evidence/2026-12-11/supplement/filter-tags/manifest.json) | filter-tags | ✅ Yes |
