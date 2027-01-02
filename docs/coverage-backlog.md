# Coverage backlog

The [December 11 checks](../evidence/2026-12-11/supplement/README.md) exercise all five areas
from the previous backlog. The [technical appendix](../reports/technical.md) lists missing
cases and inconclusive checks per build. An agreement covers the measured cases only.

## Amsterdam gas

[Signed transactions](../reports/cases/amsterdam-signed/delegate-refill.md) now exercise
the execution cap, a nonzero state gas reservoir, nested creation, signed negative refills,
the value stipend, a fresh SELFDESTRUCT beneficiary and an EIP-7702 authorization. The
[model](assertion-models.md#signed-amsterdam-execution) checks each frame and VM step.
The original unsigned probes still check both sides of activation. The signed probes
use `trace_rawTransaction` at the Amsterdam head. A mined transaction above the cap
would also let us compare block, transaction and replay paths for exactly that execution.

Both Geth and Erigon builds pass all seven signed cases. Erigon v3.9.0 includes
the [#27346 backport](https://github.com/erigontech/erigon/pull/27656).
[Nethermind #16757](https://github.com/NethermindEth/nethermind/pull/16757) also passed
[all seven signed cases](../evidence/2027-01-01/nethermind/README.md) on the PR build,
including both ways a child can credit its parent for clearing a fresh slot.
Other implementation threads include
[Nimbus #5297](https://github.com/status-im/nimbus-eth1/pull/5297) and
[Reth #28966](https://github.com/paradigmxyz/reth/issues/28966).

## Re-creating a contract at the same address

The draft fixture checks storage on deletion. A [separate Shanghai replay](../evidence/2026-12-26/erigon-recreation/README.md)
also re-creates the account with `CREATE2` and writes its old value again. Erigon 3.8.3 and 3.9.0
read the previous slot with `stateDiff` enabled. The December 23 development build reads zero.
The other 12 December 23 builds, including [both Anvil replicas](../evidence/2026-12-26/erigon-recreation/anvil/summary.json),
pass both writes in block replay, individual replay and `trace_callMany`.
The fixes merged into [3.9](https://github.com/erigontech/erigon/pull/28467) and
[3.8](https://github.com/erigontech/erigon/pull/28562). Verify the next published releases.
The replay remains a separate regression check.

## Pruned history

[Long history](scenarios.md#unavailable-historical-state) now exercises block 2 at head 160
on Besu, Erigon, Geth, Nethermind, Nimbus and Reth. All four old trace methods on Geth return 4444.
H06 requires the long cases. The 48-block results remain evidence wherever captured and can
still reveal disagreements. A short history cannot establish that Geth has lost the state.
The [Nimbus comparison](../evidence/2026-12-30/nimbus/README.md#pruned-state) verifies
unavailable state through the nonce and proof before assessing traces. After
[#5439](https://github.com/status-im/nimbus-eth1/pull/5439), all four methods return 4444.
The fixture retains block bodies and receipts. Missing bodies and uncles still need separate
coverage. Anvil replays the chain and has no pruning adapter.

## Reorgs

[Re-inclusion](scenarios.md#re-inclusion-and-a-moving-head) checks the same transaction on
both branches, including its location and execution. A concurrent trace must describe one
complete branch. The HTTP timings show overlap at the simulator. To force a switch at a
specific point inside a lookup would require client instrumentation.

- On the December 23 Nimbus build the [re-inclusion receipt](../evidence/2026-12-23/eval/reinclude/summary.json)
  still identifies B after restoration to A, excluding that scenario. After [transaction removal](../reports/cases/reorg-safe/restored/transaction-tail.md)
  lookup by hash still returns null on return to A. [Nimbus #5404](https://github.com/status-im/nimbus-eth1/pull/5404)
  restored the receipt and all three trace lookups in both [paired replays](../evidence/2026-12-24/nimbus/README.md).
  [Master 848248e0](../evidence/2026-12-29/nimbus/README.md) confirms the fix.
  [Master 3c5b9161](../evidence/2026-12-31/nimbus/README.md) returns `-32001` for both
  simulations before B is known. Four simulations with `requireCanonical: true` on a
  displaced hash and two displaced-block filters still differ.
- Nethermind development returns null for [replay of a removed transaction](../reports/cases/reorg-safe/after/replay-tail.md).
  Version 2.3.0 still sends incomplete JSON. H25 records the malformed response.
- The same Reth 2.12.1 image returned -32001 and then an empty array across matrices
  for the [displaced block hash](../reports/cases/reorg-safe/after/filter-hash-a.md).
  [Five follow-ups](../evidence/2026-12-23/reth-h33/README.md) reproduced both outcomes.
  Check when the trace filter observes the canonical chain after a branch switch.
- Anvil has no Engine API. Its missing fork transitions and stateful scenarios count as
  missing coverage.

## Response integrity

The [large CODECOPY](../reports/cases/rpc-limits/response-large.md) crosses a configured
1 MiB limit on Reth. Both pins return a complete -32008 error. Peers without this setting
exercise the full response path. The smaller control must succeed. Extend the limit test
to another server when it has a reproducible response-size setting.

The existing large sequential bundle covers a failure after useful output was computed.
A complete error or an explicit abort after response bytes began is acceptable. A timeout,
a refusal or a reset before headers leaves the result unjudged. A completed malformed
response fails. See the [streaming examples](nethermind-streamed-errors.md).

## Pending state and filter tags

[Reth #27593 against its parent](../evidence/2026-12-11/reth-pending/README.md)
verifies the pending transfer in both trace simulations and `eth_call`.
The [December 29 replay](../evidence/2026-12-29/reth-pending/README.md) also checks that
`eth_createAccessList` finds a storage key on retry using the pending header and state.
The matrix still measures the old balance on both Reth builds. Nimbus uses the
latest head. The [paired probes](../reports/cases/pending-state/simulate/call.md)
check the header and the state together.

Both Anvil and Reth builds reject all four tested `trace_filter` range tags.
[Finalized](../reports/cases/filter-tags/filter-finalized.md) resolves to genesis
on the Anvil replicas and block 28 on the Hive clients. Future checks must use
each build's own independent header for the requested tag.

## Simulation fees

[Nimbus #5460](https://github.com/status-im/nimbus-eth1/pull/5460) landed after the
v0.4.6 release commit. [The January 2 comparison](../evidence/2027-01-02/nimbus/README.md)
shows master rejecting all 32 overdrawn zero-fee calls and accepting their exact-balance
controls. H15 still differs on other checks, including a positive gas price below the
block’s base fee in `trace_callMany`.

Both Foundry builds include [#19166](https://github.com/foundry-rs/foundry/pull/19166).
Anvil deliberately uses the base fee plus the tip to support callers that omit the cap.
The draft defaults the cap to zero and rejects a positive tip. The difference covers all
16 `defaults-tip-only-positive` fee-policy cases and eight corresponding fee-compat cases.
Resolve the default in the draft discussion before proposing a client change.

The [paired Reth builds](../evidence/2026-12-11/reth-fees/README.md) distinguish
fee charging in [#27977](https://github.com/paradigmxyz/reth/pull/27977) from
defaults and validation in [#28773](https://github.com/paradigmxyz/reth/pull/28773).
Their local combination passes all 752 H15 fee-policy cases and all 256 paired cases.
Check the combination again on an upstream build once both changes land.

Eight cases on each Reth build remain inconclusive. The `funding-free-short` and
`funding-typed-free-short` probes each request four selections without `trace` (none,
`stateDiff`, `vmTrace`, or both). An empty output alone cannot distinguish a halt from an
empty return. The variants requesting a trace provide context, but substituting their root
would assume the very selection independence being checked. A marker visible in the
requested result is needed. These requests do not require a root frame.

Several Besu and Nimbus failure checks are blocked by absent frames. The failed shape or
missing frame is scored independently wherever it is observable. For a Besu reverted root
without gas, the bounded VM model can still determine fee accounting in the supported cases.

## VM memory

Both [Besu patches](../evidence/2026-12-11/besu-vm/README.md) clear their targeted
cases independently. Besu development now passes all 23. Version 26.12.1 predates both.
The unrelated Reth CREATE step at PC 328 still
omits forwarded gas in [all three local fee builds](../evidence/2026-12-11/reth-fees/README.md),
as on the matrix pins. [evm2 #876](https://github.com/alloy-rs/evm2/pull/876) merged.
Foundry [pinned a Git revision](https://github.com/foundry-rs/foundry/blob/098c7bb60c3a5503b8d9b5fb050c3433b5d896e0/Cargo.toml)
based on 1.0.0. Its [Parity builder](https://github.com/alloy-rs/evm2/blob/5f08be94f9d4a922a697d3bf2d69e029b3538531/crates/inspectors/src/tracing/builder/parity.rs)
still uses `step.gas_cost`. Recheck Reth and Anvil once their lockfiles include #876.

## Verification of merged fixes

Every merged behavior change in the [fix tracker](client-fixes.md) now has a way to check it.

| Change | Evidence |
| --- | --- |
| Besu #11352 | Repeated calls at one PC with INVALID and stack underflow |
| Besu #12048 and Nethermind #13847 | Root BN254 and BLS failures, including output and VM shape |
| Erigon #24352 | Signed transaction returning GASLIMIT |
| Erigon #24345 | Five pending selectors. Check -32602 for this patch only. The draft recommends it. |
| Nethermind #14060 and Reth #29128 | Signed budgets one gas below, exactly at and one above 2,000,000 |

The [Reth follow-up](../evidence/2026-12-11/reth-followup/README.md) first verified #29128.
The matrix nightly now passes those three checks. Version 2.12.1 still executes above the cap.
