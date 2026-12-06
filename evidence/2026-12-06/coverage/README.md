# Coverage additions — 2026-12-06

Focused captures for the cases the [coverage backlog](../../../docs/coverage-backlog.md) listed as
missing: block-hash selectors for simulations, lookups across a reorg, a failure after output
exists, pruned history on four clients and Amsterdam state gas. They run with the
[2026-12-05 eval](../../2026-12-05/eval/README.md)'s [build lock](../../2026-12-05/eval/clients.lock.json)
(`trace_interop run --lock`), so every build is that matrix's image.
[reports.lock.json](../../../reports.lock.json) selects each run in place of that matrix's run of
the same corpus, and adds `amsterdam`. Captured on Fedora.

| Corpus | Harness commit | Responses | Builds |
| --- | --- | --- | --- |
| [raw-selector](raw-selector/summary.json) | `cc7ab80e` | 352 | all eleven |
| [fee-policy](fee-policy/summary.json) | `556beddc` | 8404 | all eleven |
| [reorg-safe](reorg-safe/summary.json) | `e5ada2ec` | 585 | nine, without Anvil |
| [pruned](pruned/summary.json) | `e5ada2ec` | 120 | Besu, Erigon, Nethermind, Reth |
| [amsterdam](amsterdam/summary.json) | `e5ada2ec` | 243 | nine, without Anvil |

Every build passed the setup controls of every run, and every run is complete. `fee-policy` was
captured again the same day from `556beddc`, whose simulator records the status and the body bytes
that had arrived when a response is cut off. The first capture (`cc7ab80e`, in this folder's
history) recorded only a reset connection for both Nethermind builds on the `vmTrace` variants of
the late-failure bundle, which does not show whether a response had begun. The second shows it:
each sends status 200 and 3.6 MB of the first call's trace, then resets the connection, an abort
after output was committed, which the draft permits.

## Cases

- **Selectors** (`raw-selector`, H32 and H06): `trace_call` and `trace_callMany` by number, by hash
  and by EIP-1898 object, with `requireCanonical` true and false, and on an unknown hash.
- **Reorg** (`reorg-safe`, H32 and H06): the same simulations on both branches' block hashes in
  each phase, and `trace_transaction`, `trace_get` and `trace_replayTransaction` for a transaction
  of the replaced tail. A client that no longer serves an abandoned block may say so: the
  `block-a-held` and `block-b-held` controls ask `eth_getBlockByHash` for it.
- **Late failure** (`fee-policy/sequential-funding-large`, H25): the first call of a bundle runs a
  long loop, and the second fails validation after that trace exists.
- **Pruned history** (`pruned`, H06): the scenario now has an adapter for Besu, Erigon and
  Nethermind as well as Reth ([how each makes old state unavailable](../../../docs/scenarios.md#unavailable-historical-state)).
- **Amsterdam** (`amsterdam`, H09, H10, H20 and H21): on the draft's own fixture chain, each program
  runs at the Amsterdam head and at the last block before the fork. Expected frames and steps come
  from [`state_gas.py`](../../../trace_interop/state_gas.py), which follows EIP-8037, EIP-8038 and
  EIP-2780.

## Findings

| Client | Finding | Decision |
| --- | --- | --- |
| Besu, both builds | `trace_call` and `trace_callMany` reject every block hash and EIP-1898 object with -32602, a `{blockNumber}` object included | H32 |
| Besu, both builds | On pruned state `trace_transaction` and `trace_filter` return `[]`; `trace_block` returns `[]` on 26.11.3 and 4444 on develop | H06 |
| Besu, both builds | No state gas members from Amsterdam; vmTrace `used` leaves out the state gas drawn from the execution balance; a mined Amsterdam call replays as an out-of-gas root | H10, H20, H21, H09 |
| Erigon 3.8.3 | A noncanonical block hash is -32603, also with `requireCanonical`; fixed in development by #26090 | H32, H06 |
| Erigon, both builds | Every creation frame and step matches the model; a call action omits `stateGasReservoir` (#27346) | H10 |
| Nethermind, both builds | `requireCanonical` on a noncanonical hash is -32000, not -32001; `trace_transaction` of a replaced transaction is `[]`, not null | H06 |
| Nethermind, both builds | `trace_replayTransaction` of a replaced transaction returns `{"jsonrpc":"2.0","result":,"id":1}` | H25 |
| Nethermind, both builds | No state gas members from Amsterdam; the state charge is folded into the step's `cost` (#16623) | H10, H20, H21 |
| Reth 2.11.0 | `trace_call` runs on an abandoned block's hash even with `requireCanonical: true`, while `trace_callMany` reports the block as not found | H06, H32 |
| Reth, both builds | No state gas members from Amsterdam (#28966); a CREATE step's `cost` leaves out the forwarded gas (evm2 #876) | H10, H21, H20 |
| Reth 2.11.0 | Pruned history is an internal error (-32603); the nightly answers 4444 | H06 |
| Geth | Matches every case | — |

Erigon development, Nethermind and the Reth nightly refuse pruned state with an error (4444, -32002
and 4444), and Erigon 3.8.3 with -32000.

An unsigned call with gas above the transaction limit may lift the limit, as `eth_call` does, or
keep it, and the case accepts both. Geth and both Erigon builds lift it and report a zero
reservoir. Nethermind and Reth keep it, but report no reservoir member.

## Totals

Decisions that agree, against the 2026-12-05 eval as it stood on `main`:

| Build | Before | After | Changed |
| --- | --- | --- | --- |
| Besu 26.11.3 / 26.12-develop | 20 / 21 | 18 / 20 | H10 and H32 differ; H15 agrees in develop, once a reverted root without gas is priced by the VM model |
| Erigon 3.8.3 / 3.10.0-dev | 31 / 32 | 29 / 32 | H10 and H32 differ; H06 agrees in development |
| Nethermind 2.3.0 / 2.4.0-preview | 30 / 30 | 26 / 26 | H06, H10, H20, H21, H25 |
| Reth 2.11.0 / nightly | 25 / 29 | 23 / 27 | H10, H21 |
| Anvil 1.10.1 / nightly | 20 / 20 | 18 / 18 | H10 and H21 are partially assessed: the Amsterdam chain is not replayed |
| Geth | 32 | 32 | — |

The build matrix is unchanged, so this is not a new eval.
