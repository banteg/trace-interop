# Stateful scenarios

All mutations below target disposable Hive databases. They never connect to an existing node.

The explicit dated locks below reproduce historical builds. For a current comparison,
use `uv run python scripts/run_matrix.py --output runs/current-matrix`; it refreshes
and checks all builds before running these scenarios.

## Canonical reorg and restoration

```sh
uv run trace-interop run --lock locks/clients-2026-09-21.json \
  --corpus reorg-safe --output runs/reorg
```

The small adapter imports branch A, queries it, submits branch B's alternate tail through
the Engine API, changes forkchoice, queries B, then restores A and queries it again. The
safe marker is on the common prefix. The runner waits for both RPC ports at startup and for the canonical RPC head after each accepted forkchoice. All three phase controls are mandatory, so a case
selector selects the complete scenario. `reorg` retains the earlier strict-marker variant.

Each phase must expose the expected canonical hash. An Engine rejection or an unverified
switch is a setup/coverage failure, not evidence that a client returned a wrong trace.
Rejected Engine transitions remain setup failures and are retained as coverage gaps.

Each phase runs the same requests against both branches:

- `trace_call` and `trace_callMany` on the hash of each branch's block, bare and as an EIP-1898
  object. A hash selects its block even when it is not canonical, as in `eth_call`. A client may
  stop serving an abandoned block: the phase's `block-a-held` or `block-b-held` control asks
  `eth_getBlockByHash` for it, and an unknown-block error (-32001) agrees only when that control
  returned null.
- the same hash with `requireCanonical: true`. Both simulation methods must reject the
  noncanonical block. The probe accepts -32001 and also accepts -32000 when the phase's
  `eth_getBlockByHash` control returns that exact hash. An unknown block requires -32001.
- `trace_transaction`, `trace_get` and `trace_replayTransaction` for a transaction of branch A's
  replaced tail: its traces while A is canonical, null while B is.

### Re-inclusion and a moving head

`reinclude` forks after block 5. Each candidate block 6 contains the same 32 signed
transactions in the same order. Their code returns NUMBER and TIMESTAMP. The block
hashes and timestamps differ. Each phase checks the public head and receipt for the
first transaction before using its location and independent output to assess
`trace_transaction`, `trace_get` and `trace_replayTransaction`. Both payloads are supplied
to the Engine before selecting their respective heads, including restoration.

During each switch the simulator also issues `trace_block("latest")`. It records both
HTTP writes and the end of the trace response on one monotonic clock. A reply is
assessable when the trace write precedes the forkchoice write and the latter precedes
the completed response. Either branch is possible. The full ordered inventory, hash,
positions, block number and returned timestamp must describe the same branch.
The simulator separately records whether it saw the new public head before the reply.
The [December 11 results](../evidence/2026-12-11/supplement/README.md) give both counts.

## Unavailable historical state

```sh
uv run trace-interop run --lock runs/current-matrix/clients.lock.json --corpus pruned --output runs/pruned
uv run trace-interop run --lock runs/current-matrix/clients.lock.json --corpus pruned-long --output runs/pruned-long
```

The short scenario imports the 48-block chain and leaves the node without state before block 44. Old
headers and receipts must remain readable and a latest-state call must succeed. A separate state
read at block 2 must establish that the old state is unavailable: the sender's nonce is refused
with a recognized unavailable-state code or the client's pruning diagnostic. Historical trace responses do not control eligibility: null, empty results and
unexpected errors remain eligible and are assessed by H06 against the draft. Merely enabling a
pruning flag is not proof.

| Client | Adapter | Old state |
| --- | --- | --- |
| Reth | `reth prune` of account and storage history before block 44, after the import | deleted |
| Nethermind | flat-state settings that persist all but the newest four blocks (`FlatDb.MaxReorgDepth: 4` with long finality off) | deleted: the persisted base moves to block 44 |
| Erigon | started after the import with `--prune.distance=4 --prune.receipts.distance=keep-all` | refused by the retention window |
| Besu | `--bonsai-limit-trie-logs-enabled=false --bonsai-historical-block-limit=5` | refused by the retention window |

Erigon and Besu cannot delete state this close to the head. Erigon retires history a whole
aggregator step (390,625 transactions) at a time, and Besu keeps at least 512 blocks of trie logs
and prunes them only outside full sync. Their adapters narrow the window the node serves instead,
which is the check a stock node applies to a block behind its own window: the responses are those
of a pruned node, while the data is still on disk and a restart with a wider window serves it again.

Besu answers the old nonce with zero instead of an error, so its eligibility rests on the refused
account proof at the same block, which an unpruned Besu serves. Reth refuses a proof for any
block outside its proof window, so the harness uses the nonce alone for Reth.

The long scenario imports 160 blocks with one state change per block. It reuses the
four adapters above and sets `--gcmode=full --history.state=2` **before import** on Geth.
Block 2 is now more than 128 layers behind the head. The nonce read there must fail.
The old transaction hash and receipt must match the retained header, the latest sender
nonce must be 160 and the latest call must return 160. Only then can the four old
traces be judged. Geth and Nimbus remain excluded from the short scenario, where their recent
states can still serve the request. Both runs contribute evidence on clients that
support them. Only the long run is required for H06.

Nimbus keeps at least 128 recent blocks of state. The long chain finalizes block 3.
The default four-block batch would leave the state at block 2 readable. For this run
Hive uses `--debug-dynamic-batch-size:false --debug-persist-batch-size:1` to let Nimbus
advance the persisted base to block 3. The harness requires both a refused nonce and
a refused proof at block 2. For the nonce it recognizes Nimbus's specific
`-32000` diagnostic with `error.data` equal to `Historical data not available`.

## Tested matrix

See the [current assessments](../reports/technical.md) for per-build eligibility.
The observations below refer to the September captures.

### September reorg and pruning results

Both release and development builds of Besu and Nethermind, plus the release build of
Erigon, complete the canonical switch and restoration. Scenario runs whose setup fails
are excluded from trace assessments; the Engine and head-control logs are retained with
their runs.

The Erigon development build fails deterministically at the first branch switch: every
`engine_newPayloadV4` is VALID, then `engine_forkchoiceUpdatedV3` to the sibling head
returns -38002 `Invalid forkchoice state`. All nine captured runs of `c25b8e47` and
`e26d9bd4` fail there, and 3.6.1 passes. In source, Erigon
[#23612](https://github.com/erigontech/erigon/pull/23612) (`de2a956a`) marks the imported
tip as safe and finalized; Hive's startup forkchoice update with an earlier finalized
block takes a short-circuit path that does not commit it, and the new finality guard
then rejects a sibling branch forking below the imported tip. The update's own
finalized block is an ancestor of its head, so -38002 is the wrong response. The root
cause is a same-head forkchoice update discarding the new safe and finalized blocks
([#24028](https://github.com/erigontech/erigon/issues/24028)); the fix is
[#24292](https://github.com/erigontech/erigon/pull/24292).

Reth accepts the restoring forkchoice update as VALID but intermittently never moves its
head back, on identical builds: development failed five of eight captures and release
three of eight. The source suggests a race between restoration and the background removal
of the abandoned branch's blocks, during which a stale on-disk header is treated as
already canonical. The failure is intermittent, not a property of a particular build. The fix,
[#27429](https://github.com/paradigmxyz/reth/pull/27429), checks that a persisted head is
canonical at its height and not above the canonical head, extending the guard
[#27247](https://github.com/paradigmxyz/reth/pull/27247) added for safe and finalized blocks.

Both pinned Reth builds retain old headers and receipts after pruning, allow latest-state
execution, and reject old state access. Their trace errors use -32603 with an insufficient
changesets message; the draft proposes the existing execution-apis pruned-history code 4444.

### Crossed precompile values

`precompile-values` uses the same frozen chain as `precompiles`, with separate
CALL/CALLCODE operands and outer creation values: `(outer=1, child=0)` and
`(outer=0, child=1)`, for successful and failed BN254 addition. The latter is a
`trace_callMany` sequence: fund the future creation address with one wei, then
create with zero outer value. The constructor returns the call success bit as its
runtime bytes, so insufficient funds cannot masquerade as successful execution.

The first simulated transfer uses sender nonce 133 and the creation uses nonce 134.
`cast compute-address 0x7435ed30a8b4aeb0877cef0c6e8cffe834eb865f --nonce 134`
computes `0x93216e4a663e3a680a0fe006285935f47caa5738`. Independent nonce, balance and
code controls require that sender nonce and an empty unfunded target before scoring.
The H29 rule uses the fixture's explicit precompile value, verifies the funding
transfer and actual creation address, and checks the returned success bit. This is
separate from the inherited DELEGATECALL compatibility rule.

### Signed transaction validation

`raw-validation` uses independent chain ID, nonce, balance, sender code, base fee and
marker storage controls. Actual output, storage writes and CREATE ADDRESS bytes
distinguish execution from result-shaped failures. See the [H13 study](h13-validation.md)
for the client matrix, fixture generator and reproduction commands.

### Multi-call simulation isolation

`callmany-isolation` uses an explicit phase plan on the frozen chain-a head:
independent nonce, contract code and storage controls; write/read simulation;
`eth_getStorageAt`; write/revert/read simulation; another `eth_getStorageAt`.
The same disposable client handles all phases, synchronously. Selecting one case
retains the whole scenario. The recorded plan and requests are required for setup
eligibility; a missing or failed simulation leaves its isolation check unassessed.
An after-read returning changed storage is a behavior failure, not a setup failure.

```sh
uv run trace-interop run --lock locks/clients-2026-09-21.json \
  --corpus callmany-isolation --output runs/callmany-isolation
```

The older `a/control-storage-after-many` observation runs before the multi-call
probes in Hive's lexical order and has no isolation assertion. It remains in the
historical evidence but is not used as proof that simulations leave state unchanged.
The new scenario also checks per-call nonce progression and storage transitions;
fee amounts and warm-access/refund semantics remain outside these assertions.

### Pending block

`pending` is an ordered scenario on the frozen chain-a head. Its `send` phase submits one
signed EIP-1559 transfer from Hive's public hivechain key 0x84E75c28…, whose nonce is 0,
and its `pool` phase checks that the transaction is pooled and not mined. Hive runs a
phase's cases in lexical order, so the check is a phase of its own. The `trace` phase then calls
trace_block and trace_replayBlockTransactions at `pending`. Without a pooled transaction a
pending block is empty and traces as `[]`, which cannot show which block was traced. Here a
pending block is block 0x31 holding that transaction (H32). Block 0x30 has transactions, so
answering with latest returns canonical records. A rejection (-32602 recommended) also
agrees. Replica clients are excluded, because Anvil would mine the transaction at once. A
failed send or a mined transaction blocks the scenario as a setup failure.

```sh
uv run trace-interop run --lock locks/clients-2026-09-21.json \
  --corpus pending --output runs/pending
```

The separate `pending-state` scenario submits the same one-wei transfer. An independent
`eth_call` on latest returns NUMBER 48 and zero for the recipient. Each pending simulation
reads both words in one execution. The expected result is 49 and one wei. Header and
balance reads bracket the simulations. If the number advances but the balance stays zero,
both pending headers must show the transfer on the expected parent to establish a mismatch.
Pooling alone is insufficient. A permitted rejection can meet H32 but cannot verify a patch
that promises to execute pending simulations. See the [captured results](../evidence/2026-12-11/supplement/README.md).

### Filter tags

`filter-tags` asks for each tag’s header with `eth_getBlockByNumber` and checks it against
the frozen chain. The filter must return each selected transaction root once, in canonical
order. Every nested frame must also identify a selected transaction. For earliest, the range
extends through block 2 so a missing response cannot pass as an empty genesis. Safe and
finalized are taken from the client’s independent header controls. Anvil uses heights 16
and 0, while the Hive clients use 48 and 28. The tag test leaves synthetic rewards to H05.
