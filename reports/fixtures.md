# Upstream fixtures

[All reports](README.md) · [Decision matrix](../decisions/README.md)

The draft's own `trace_*` fixtures ([execution-apis 06461c88](https://github.com/ethereum/execution-apis/tree/06461c881ee0bddc1d7bbe2776ae091199e9fe32/tests)) replayed by unmodified [Hive 3d79c094](https://github.com/ethereum/hive/tree/3d79c09493e2d22b771bfc5e321d64e652a1a3f4) against the Hive-hosted builds of the current matrix ([result](../evidence/2026-12-10/eval/fixtures/hive/1796915386-1cce8a54884d3b3d2910a7094ce639be.json), [summary](../evidence/2026-12-10/eval/fixtures/summary.json)). Hive compares each response with the fixture exactly, error messages aside, so a build passes only when it returns the pinned form, and a fixture a build never ran counts as failed. This is the suite upstream CI runs once the draft merges. Nimbus is absent because Hive's Nimbus adapter does not enable the `trace` namespace at this revision. The [decision matrix](../decisions/README.md) measures the same builds against this repository's cases and models, which cover more behaviour than the fixtures do.

| Build | Version | Passed |
| --- | --- | --- |
| Besu stable | 26.11.3 · 88978bb4 | 11/25 |
| Besu dev | 26.12-develop · af034515 | 11/25 |
| Erigon stable | 3.8.3 · 0c8ba465 | 23/25 |
| Erigon dev | 3.10.0-dev · 6eb5bc7c | 25/25 |
| Geth | 1.17.12-unstable · a136837b | 25/25 |
| Nethermind stable | 2.3.0 · 8b187c8c | 22/25 |
| Nethermind dev | 2.4.0-preview · 167b641f | 23/25 |
| Reth stable | 2.12.1 · 749867fe | 22/25 |
| Reth dev | 2.12.1 · 94cda3c9 | 22/25 |

## Fixtures

| Fixture | Besu stable | Besu dev | Erigon stable | Erigon dev | Geth | Nethermind stable | Nethermind dev | Reth stable | Reth dev |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [trace_block/trace-block-call-tree](https://github.com/ethereum/execution-apis/blob/06461c881ee0bddc1d7bbe2776ae091199e9fe32/tests/trace_block/trace-block-call-tree.io) | ❌ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| [trace_block/trace-block-rewards](https://github.com/ethereum/execution-apis/blob/06461c881ee0bddc1d7bbe2776ae091199e9fe32/tests/trace_block/trace-block-rewards.io) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| [trace_block/trace-block-unknown](https://github.com/ethereum/execution-apis/blob/06461c881ee0bddc1d7bbe2776ae091199e9fe32/tests/trace_block/trace-block-unknown.io) | ❌ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| [trace_call/trace-call-amsterdam-state-gas](https://github.com/ethereum/execution-apis/blob/06461c881ee0bddc1d7bbe2776ae091199e9fe32/tests/trace_call/trace-call-amsterdam-state-gas.io) | ❌ | ❌ | ❌ | ✅ | ✅ | ❌ | ❌ | ❌ | ❌ |
| [trace_call/trace-call-call-tree](https://github.com/ethereum/execution-apis/blob/06461c881ee0bddc1d7bbe2776ae091199e9fe32/tests/trace_call/trace-call-call-tree.io) | ❌ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| [trace_call/trace-call-create](https://github.com/ethereum/execution-apis/blob/06461c881ee0bddc1d7bbe2776ae091199e9fe32/tests/trace_call/trace-call-create.io) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| [trace_call/trace-call-create-vm-trace](https://github.com/ethereum/execution-apis/blob/06461c881ee0bddc1d7bbe2776ae091199e9fe32/tests/trace_call/trace-call-create-vm-trace.io) | ❌ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ❌ |
| [trace_call/trace-call-state-diff](https://github.com/ethereum/execution-apis/blob/06461c881ee0bddc1d7bbe2776ae091199e9fe32/tests/trace_call/trace-call-state-diff.io) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| [trace_callMany/trace-call-many-selfdestruct-storage](https://github.com/ethereum/execution-apis/blob/06461c881ee0bddc1d7bbe2776ae091199e9fe32/tests/trace_callMany/trace-call-many-selfdestruct-storage.io) | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ |
| [trace_callMany/trace-call-many-sequence](https://github.com/ethereum/execution-apis/blob/06461c881ee0bddc1d7bbe2776ae091199e9fe32/tests/trace_callMany/trace-call-many-sequence.io) | ❌ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| [trace_filter/trace-filter-block-hash](https://github.com/ethereum/execution-apis/blob/06461c881ee0bddc1d7bbe2776ae091199e9fe32/tests/trace_filter/trace-filter-block-hash.io) | ❌ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| [trace_filter/trace-filter-page](https://github.com/ethereum/execution-apis/blob/06461c881ee0bddc1d7bbe2776ae091199e9fe32/tests/trace_filter/trace-filter-page.io) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| [trace_filter/trace-filter-range](https://github.com/ethereum/execution-apis/blob/06461c881ee0bddc1d7bbe2776ae091199e9fe32/tests/trace_filter/trace-filter-range.io) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| [trace_filter/trace-filter-to-address](https://github.com/ethereum/execution-apis/blob/06461c881ee0bddc1d7bbe2776ae091199e9fe32/tests/trace_filter/trace-filter-to-address.io) | ❌ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| [trace_get/trace-get-child](https://github.com/ethereum/execution-apis/blob/06461c881ee0bddc1d7bbe2776ae091199e9fe32/tests/trace_get/trace-get-child.io) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| [trace_get/trace-get-missing-path](https://github.com/ethereum/execution-apis/blob/06461c881ee0bddc1d7bbe2776ae091199e9fe32/tests/trace_get/trace-get-missing-path.io) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| [trace_get/trace-get-root](https://github.com/ethereum/execution-apis/blob/06461c881ee0bddc1d7bbe2776ae091199e9fe32/tests/trace_get/trace-get-root.io) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| [trace_rawTransaction/trace-raw-transfer](https://github.com/ethereum/execution-apis/blob/06461c881ee0bddc1d7bbe2776ae091199e9fe32/tests/trace_rawTransaction/trace-raw-transfer.io) | ❌ | ❌ | ❌ | ✅ | ✅ | ❌ | ❌ | ❌ | ❌ |
| [trace_replayBlockTransactions/trace-replay-block](https://github.com/ethereum/execution-apis/blob/06461c881ee0bddc1d7bbe2776ae091199e9fe32/tests/trace_replayBlockTransactions/trace-replay-block.io) | ❌ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| [trace_replayTransaction/trace-replay-call-tree](https://github.com/ethereum/execution-apis/blob/06461c881ee0bddc1d7bbe2776ae091199e9fe32/tests/trace_replayTransaction/trace-replay-call-tree.io) | ❌ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| [trace_replayTransaction/trace-replay-unknown](https://github.com/ethereum/execution-apis/blob/06461c881ee0bddc1d7bbe2776ae091199e9fe32/tests/trace_replayTransaction/trace-replay-unknown.io) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| [trace_replayTransaction/trace-replay-vm-trace](https://github.com/ethereum/execution-apis/blob/06461c881ee0bddc1d7bbe2776ae091199e9fe32/tests/trace_replayTransaction/trace-replay-vm-trace.io) | ❌ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| [trace_transaction/trace-transaction-call-tree](https://github.com/ethereum/execution-apis/blob/06461c881ee0bddc1d7bbe2776ae091199e9fe32/tests/trace_transaction/trace-transaction-call-tree.io) | ❌ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| [trace_transaction/trace-transaction-revert](https://github.com/ethereum/execution-apis/blob/06461c881ee0bddc1d7bbe2776ae091199e9fe32/tests/trace_transaction/trace-transaction-revert.io) | ❌ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| [trace_transaction/trace-transaction-unknown](https://github.com/ethereum/execution-apis/blob/06461c881ee0bddc1d7bbe2776ae091199e9fe32/tests/trace_transaction/trace-transaction-unknown.io) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
