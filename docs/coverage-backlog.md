# Coverage backlog

Rules the [pinned draft](../spec/trace-notes.md) states and this harness does not measure yet. A
decision that is green in the [matrix](../decisions/README.md) is green on its declared cases; the
rules below have no case, so no build is measured on them. Each entry says what exists, what a case
needs, and what it blocks. The [technical appendix](../reports/technical.md) lists the checks that
were evaluated and could not conclude, and the declared cases a build never ran.

| Area | Draft rule | Measured today | Blocks |
| --- | --- | --- | --- |
| Amsterdam gas | Two-dimensional gas from Amsterdam (EIP-8037) | Nothing: every chain stops at Prague | H09, H20 and H21 after the fork |
| Pruned history | Unavailable history is an error, 4444 recommended | Reth only | H06 harmonization |
| Reorgs | Noncanonical selection, `requireCanonical`, one chain view | Canonical switch and restoration, by number and by block hash | Simulation selectors and transaction lookups on side chains |
| Response integrity | One complete error, or an explicit abort | Malformed envelopes seen by accident | The error rules of every method |
| Simulation fees | Fee charge and gas of priced calls | Blocked without a gas witness or a root frame | Part of H15 for Besu and Reth |

## Amsterdam gas

The draft gives `action.gas` and `action.stateGasReservoir` at entry, `result.stateGasUsed`, and in
`vmTrace` the step's `stateGasCost` and `ex.stateUsed`, omitted when zero and absent before the
fork. It also moves the creation prechecks into the creating opcode, so a failed precheck no longer
has a frame of its own.

The six chains in [`fixtures/chains`](../fixtures/chains) activate Prague and nothing later, so the
assertions that say these members are absent are the only ones that run. The H21 member check
admits the pre-Amsterdam members alone and would reject a correct `stateGasCost`; it has to follow
the chain's fork when an Amsterdam chain exists.

A chain past the fork needs independent expectations for:

- the reservoir at entry, its spill into execution gas, its refill and signed consumption;
- nested calls, reverts, creation and code deposit;
- zero against omitted members, and absence before the fork on the same chain;
- the creation precheck that no longer opens a frame.

The draft's own fixtures `trace_call/trace-call-amsterdam-state-gas` and
`eth_call/call-gas-schedule-before-amsterdam` in
[execution-apis #895](https://github.com/ethereum/execution-apis/pull/895) are the starting point.
Client work is tracked as [Erigon #27346](https://github.com/erigontech/erigon/pull/27346) and
[Nethermind #16623](https://github.com/NethermindEth/nethermind/issues/16623).

## Pruned history

The `pruned` scenario prunes state before block 44 and asks for old traces. Only Reth has a
[verified retention adapter](scenarios.md#unavailable-historical-state): the scenario must prove
that old state is gone before a trace response counts, and enabling a pruning flag proves nothing.
Besu, Erigon and Nethermind need an adapter each that prunes the tiny chain and passes the same
controls (old headers and receipts readable, latest state executable, old state rejected).

H06 declares `old-transaction`, `old-replay`, `old-block` and `old-filter` as evidence, so it cannot
harmonize until every native build runs them.

## Reorgs

`reorg-safe` switches the canonical branch and restores it. In each phase it asks for `trace_block`
by number and `trace_filter` by range and by the `blockHash` of both branches' blocks, so an
abandoned block's hash is covered for the filter. Missing cases:

- `trace_call` and `trace_callMany` on a noncanonical block hash, which executes on that block,
  and the same hash with `requireCanonical: true`, which is an error (-32001);
- `trace_transaction`, `trace_get` and `trace_replayTransaction` for a transaction whose block was
  replaced, with and without the transaction being re-included in the new branch;
- a selector resolved while the head moves: the hash and the traced block come from one chain view.

## Response integrity

The draft requires one complete JSON-RPC error before result bytes are committed, and an explicit
transport abort after. The harness records `malformed_json` and `transport_error` when they happen,
which is how the [Nethermind truncated responses](nethermind-streamed-errors.md) were found, but no
case provokes a late failure on purpose. Missing cases:

- a `trace_callMany` bundle whose last call fails validation after earlier calls have output;
- a result large enough to cross a client's response or time limit, which must be an error and not a
  clamped or truncated result;
- a check that tells a deliberate abort from a response that completed malformed.

## Simulation fees

Two kinds of priced-call check cannot conclude. For Besu, two cases per build have no independent
gas to compare the fee accounting with ("No receipt gas or execution-gas witness was captured"): the
model derives gas from a receipt, the root frame or a simple transfer, and these calls offer none.
For Reth, eight cases per build return no root frame, so an execution halt cannot be told from
empty output. They count as unassessed, not as agreement. The Besu cases need a gas source the
model accepts; the Reth cases conclude once the build returns the root frame.
