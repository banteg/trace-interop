# Upstream fixtures

[All reports](README.md) · [Decision matrix](../decisions/README.md)

The draft's own `trace_*` fixtures ([execution-apis fafca604](https://github.com/ethereum/execution-apis/tree/fafca6049da399233f45ffbc2aa77358394a28ce/tests)) replayed by unmodified [Hive 3d79c094](https://github.com/ethereum/hive/tree/3d79c09493e2d22b771bfc5e321d64e652a1a3f4) against the Hive-hosted builds of the current matrix ([result](../evidence/2026-12-23/fixtures/hive/1798040211-0ee32e8526aa88b9be404373e6b244c7.json), [summary](../evidence/2026-12-23/fixtures/summary.json)). Hive compares each response with the fixture exactly, error messages aside, so a build passes only when it returns the pinned form, and a fixture a build never ran counts as failed. This is the suite upstream CI runs once the draft merges. Nimbus is absent because Hive's Nimbus adapter does not enable the `trace` namespace at this revision. The [decision matrix](../decisions/README.md) measures the same builds against this repository's cases and models, which cover more behaviour than the fixtures do.

| Build | Version | Passed |
| --- | --- | --- |
| Besu stable | 26.12.1 · fd5c6b04 | 11/26 |
| Besu dev | 26.12-develop · 7c0b3058 | 11/26 |
| Erigon stable | 3.9.0 · f18cfaa3 | 26/26 |
| Erigon dev | 3.10.0-dev · 06e6448f | 26/26 |
| Geth stable | 1.17.12-stable · d3ba1c85 | 26/26 |
| Geth master | 1.17.13-unstable · 9c1288ed | 26/26 |
| Nethermind stable | 2.3.0 · 8b187c8c | 22/26 |
| Nethermind dev | 2.4.0-preview · e891d126 | 23/26 |
| Reth stable | 2.12.1 · 749867fe | 22/26 |
| Reth dev | 2.12.1 · 9932dde7 | 22/26 |

## Fixtures

| Fixture | Besu stable | Besu dev | Erigon stable | Erigon dev | Geth stable | Geth master | Nethermind stable | Nethermind dev | Reth stable | Reth dev |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [trace_block/trace-block-call-tree](https://github.com/ethereum/execution-apis/blob/fafca6049da399233f45ffbc2aa77358394a28ce/tests/trace_block/trace-block-call-tree.io) | ❌ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| [trace_block/trace-block-rewards](https://github.com/ethereum/execution-apis/blob/fafca6049da399233f45ffbc2aa77358394a28ce/tests/trace_block/trace-block-rewards.io) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| [trace_block/trace-block-unknown](https://github.com/ethereum/execution-apis/blob/fafca6049da399233f45ffbc2aa77358394a28ce/tests/trace_block/trace-block-unknown.io) | ❌ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| [trace_call/trace-call-amsterdam-create-state-gas](https://github.com/ethereum/execution-apis/blob/fafca6049da399233f45ffbc2aa77358394a28ce/tests/trace_call/trace-call-amsterdam-create-state-gas.io) | ❌ | ❌ | ✅ | ✅ | ✅ | ✅ | ❌ | ❌ | ❌ | ❌ |
| [trace_call/trace-call-amsterdam-state-gas](https://github.com/ethereum/execution-apis/blob/fafca6049da399233f45ffbc2aa77358394a28ce/tests/trace_call/trace-call-amsterdam-state-gas.io) | ❌ | ❌ | ✅ | ✅ | ✅ | ✅ | ❌ | ❌ | ❌ | ❌ |
| [trace_call/trace-call-call-tree](https://github.com/ethereum/execution-apis/blob/fafca6049da399233f45ffbc2aa77358394a28ce/tests/trace_call/trace-call-call-tree.io) | ❌ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| [trace_call/trace-call-create](https://github.com/ethereum/execution-apis/blob/fafca6049da399233f45ffbc2aa77358394a28ce/tests/trace_call/trace-call-create.io) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| [trace_call/trace-call-create-vm-trace](https://github.com/ethereum/execution-apis/blob/fafca6049da399233f45ffbc2aa77358394a28ce/tests/trace_call/trace-call-create-vm-trace.io) | ❌ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ❌ |
| [trace_call/trace-call-state-diff](https://github.com/ethereum/execution-apis/blob/fafca6049da399233f45ffbc2aa77358394a28ce/tests/trace_call/trace-call-state-diff.io) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| [trace_callMany/trace-call-many-selfdestruct-storage](https://github.com/ethereum/execution-apis/blob/fafca6049da399233f45ffbc2aa77358394a28ce/tests/trace_callMany/trace-call-many-selfdestruct-storage.io) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ |
| [trace_callMany/trace-call-many-sequence](https://github.com/ethereum/execution-apis/blob/fafca6049da399233f45ffbc2aa77358394a28ce/tests/trace_callMany/trace-call-many-sequence.io) | ❌ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| [trace_filter/trace-filter-block-hash](https://github.com/ethereum/execution-apis/blob/fafca6049da399233f45ffbc2aa77358394a28ce/tests/trace_filter/trace-filter-block-hash.io) | ❌ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| [trace_filter/trace-filter-page](https://github.com/ethereum/execution-apis/blob/fafca6049da399233f45ffbc2aa77358394a28ce/tests/trace_filter/trace-filter-page.io) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| [trace_filter/trace-filter-range](https://github.com/ethereum/execution-apis/blob/fafca6049da399233f45ffbc2aa77358394a28ce/tests/trace_filter/trace-filter-range.io) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| [trace_filter/trace-filter-to-address](https://github.com/ethereum/execution-apis/blob/fafca6049da399233f45ffbc2aa77358394a28ce/tests/trace_filter/trace-filter-to-address.io) | ❌ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| [trace_get/trace-get-child](https://github.com/ethereum/execution-apis/blob/fafca6049da399233f45ffbc2aa77358394a28ce/tests/trace_get/trace-get-child.io) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| [trace_get/trace-get-missing-path](https://github.com/ethereum/execution-apis/blob/fafca6049da399233f45ffbc2aa77358394a28ce/tests/trace_get/trace-get-missing-path.io) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| [trace_get/trace-get-root](https://github.com/ethereum/execution-apis/blob/fafca6049da399233f45ffbc2aa77358394a28ce/tests/trace_get/trace-get-root.io) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| [trace_rawTransaction/trace-raw-transfer](https://github.com/ethereum/execution-apis/blob/fafca6049da399233f45ffbc2aa77358394a28ce/tests/trace_rawTransaction/trace-raw-transfer.io) | ❌ | ❌ | ✅ | ✅ | ✅ | ✅ | ❌ | ❌ | ❌ | ❌ |
| [trace_replayBlockTransactions/trace-replay-block](https://github.com/ethereum/execution-apis/blob/fafca6049da399233f45ffbc2aa77358394a28ce/tests/trace_replayBlockTransactions/trace-replay-block.io) | ❌ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| [trace_replayTransaction/trace-replay-call-tree](https://github.com/ethereum/execution-apis/blob/fafca6049da399233f45ffbc2aa77358394a28ce/tests/trace_replayTransaction/trace-replay-call-tree.io) | ❌ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| [trace_replayTransaction/trace-replay-unknown](https://github.com/ethereum/execution-apis/blob/fafca6049da399233f45ffbc2aa77358394a28ce/tests/trace_replayTransaction/trace-replay-unknown.io) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| [trace_replayTransaction/trace-replay-vm-trace](https://github.com/ethereum/execution-apis/blob/fafca6049da399233f45ffbc2aa77358394a28ce/tests/trace_replayTransaction/trace-replay-vm-trace.io) | ❌ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| [trace_transaction/trace-transaction-call-tree](https://github.com/ethereum/execution-apis/blob/fafca6049da399233f45ffbc2aa77358394a28ce/tests/trace_transaction/trace-transaction-call-tree.io) | ❌ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| [trace_transaction/trace-transaction-revert](https://github.com/ethereum/execution-apis/blob/fafca6049da399233f45ffbc2aa77358394a28ce/tests/trace_transaction/trace-transaction-revert.io) | ❌ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| [trace_transaction/trace-transaction-unknown](https://github.com/ethereum/execution-apis/blob/fafca6049da399233f45ffbc2aa77358394a28ce/tests/trace_transaction/trace-transaction-unknown.io) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
