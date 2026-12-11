# Coverage backlog

Rules the [pinned draft](../spec/trace-notes.md) states and this harness does not measure yet. A
decision that is green in the [matrix](../decisions/README.md) is green on its declared cases; the
rules below have no case, so no build is measured on them. Each entry says what exists, what a case
needs, and what it blocks. The [technical appendix](../reports/technical.md) lists the checks that
were evaluated and could not conclude, and the declared cases a build never ran.

| Area | Draft rule | Measured today | Still missing |
| --- | --- | --- | --- |
| Amsterdam gas | Two-dimensional gas from Amsterdam (EIP-8037) | Unsigned calls and one mined call on the draft's own chain, on both sides of the fork | A signed transaction with a reservoir, nested calls, negative consumption |
| Pruned history | Unavailable history is an error, 4444 recommended | Besu, Erigon, Nethermind and Reth | Geth, which needs a longer chain |
| Reorgs | Noncanonical selection, `requireCanonical`, one chain view | Simulation selectors and transaction lookups on both branches in every phase | Re-inclusion on the new branch, a moving head |
| Response integrity | One complete error, or an explicit abort | A bundle that fails after its first call has output | A result that crosses a resource limit |
| Simulation fees | Fee charge and gas of priced calls | Every priced call that returns a root frame | Part of H15 for Reth |

## Amsterdam gas

The draft gives `action.gas` and `action.stateGasReservoir` at entry, `result.stateGasUsed`, and in
`vmTrace` the step's `stateGasCost` and `ex.stateUsed`, omitted when zero and absent before the
fork. It also moves the creation prechecks into the creating opcode, so a failed precheck no longer
has a frame of its own.

The `amsterdam` corpus runs on the [`spec`](../fixtures/chains/spec) chain, the draft's own fixture
chain, whose last four blocks run Amsterdam. Each program runs at the head and at the last block
before the fork, through `trace_call` and `trace_callMany`, and
[`state_gas.py`](../trace_interop/state_gas.py) derives every expected frame and step from the EIPs
([assertion models](assertion-models.md#executable-models)). It covers a new and a cleared storage
slot, a reverted creation, a code deposit, gas above the transaction limit, the creation precheck
and a mined call. The H21 member check admits `stateGasCost` on these cases alone.

Missing:

- a signed transaction with gas above 2^24, whose reservoir is not zero: the chain's transactions
  stay below it, so this needs a chain from an Amsterdam-capable generator;
- state charges of the CALL family, SELFDESTRUCT and EIP-7702, and frames nested deeper than one
  creation;
- a frame that refills more than it charged, which reports a negative `stateGasUsed`.

Client work is tracked as [Erigon #27346](https://github.com/erigontech/erigon/pull/27346),
[Nethermind #16757](https://github.com/NethermindEth/nethermind/pull/16757),
[Nimbus #5297](https://github.com/status-im/nimbus-eth1/pull/5297) and
[Reth #28966](https://github.com/paradigmxyz/reth/issues/28966).

## Pruned history

The `pruned` scenario makes state before block 44 unavailable and asks for old traces. Besu,
Erigon, Nethermind and Reth each have a
[verified retention adapter](scenarios.md#unavailable-historical-state).

Geth has none, so H06 stays partially assessed for it. The 48-block chain cannot put a trace out of
Geth's reach: in the path scheme it holds the newest 128 states, and in the hash scheme it refuses
an old nonce ("state not available") but still traces the old block, by executing forward from the
nearest state it holds, here genesis. That is a correct result, not unavailable history. A Geth
case needs a chain that leaves the pruned state more than 128 blocks behind the head.

## Reorgs

`reorg-safe` switches the canonical branch and restores it. In each phase it asks for `trace_block`
by number, `trace_filter` by range and by the `blockHash` of both branches' blocks, `trace_call` and
`trace_callMany` on both branches' hashes with and without `requireCanonical`, and the transaction
lookups for a transaction of the replaced tail
([scenario](scenarios.md#canonical-reorg-and-restoration)). Missing:

- a replaced transaction that the new branch includes again, which the lookups must then report
  from the new block;
- a selector resolved while the head moves: the hash and the traced block come from one chain view.

## Response integrity

The draft requires one complete JSON-RPC error before result bytes are committed, and an explicit
transport abort after. `fee-policy/sequential-funding-large` provokes the late failure: its first
call runs a long loop, so its trace exists when the second call fails validation. One complete
error agrees, and so does an aborted transport once the capture shows that the response had begun:
the simulator records the status and the body bytes that arrived before the connection closed. A
refused connection, a reset before any status line and a timeout show no abort, so they stay
unjudged and leave the capture incomplete. A response that completed malformed, or more than one
reply, differs, as the [Nethermind truncated responses](nethermind-streamed-errors.md) did. A
client that accepts the bundle has no failure to report, and the acceptance is H15's. Missing:

- a result large enough to cross a client's response or time limit, which must be an error and not a
  clamped or truncated result.

## Simulation fees

For Reth, eight cases per build return no root frame, so an execution halt cannot be told from
empty output. They count as unassessed, not as agreement, and conclude once the build returns the
root frame.

Besu reports a reverted root with a null result (H09), which leaves the fee accounting of that call
without the root's gas. The accounting then takes the gas from the bounded VM model, which gives
the gas the other clients' roots report.

## Fixes without a case

Seven merged fixes change behaviour that no captured case isolates. The [client fixes](client-fixes.md)
report lists them without a verified stage.

- Besu #11352 preserves frame positions after an immediate `INVALID` or stack underflow in a child
  and after repeated failed calls at one program counter.
- Besu #12048 omits error bytes from output and revertReason when a root alt_bn128 or BLS
  precompile halts.
- Erigon #24352 needs a `trace_rawTransaction` whose code reads `GASLIMIT`.
- Erigon #24345 changes the error code for a rejected `pending` tag. The draft only recommends
  that code, so there is nothing to require.
- Nethermind #13847 needs a `vmTrace` check for a failing precompile called at the root.
  The `precompiles/root-failed` case requests it without an H20 check.
- Nethermind #14060 and Reth #29128 reject a signed gas limit above a configured RPC gas cap.
  A capture needs to set the cap below the signed limit.
