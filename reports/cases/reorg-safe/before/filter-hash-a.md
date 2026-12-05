# Before/filter hash a

`trace_filter` · reorg-safe · [All reports](../../../README.md)

**What this checks:** Reward and SELFDESTRUCT records carry result null. Reward records carry null transactionHash and transactionPosition. Before the switch, branch A’s block 0x2d is canonical: its hash selects A’s records, as the numeric range does.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.11.3 · 88978bb4](../../../clients/besu_release.md) | 3 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-06/coverage/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/reorg-safe/manifest.json) |
| [Besu · 26.12-develop · affbd0b3](../../../clients/besu_development.md) | 3 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-06/coverage/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/reorg-safe/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../../clients/erigon_release.md) | 2 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-06/coverage/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/reorg-safe/manifest.json) |
| [Erigon · 3.10.0-dev · b7164237](../../../clients/erigon_development.md) | 2 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-06/coverage/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/reorg-safe/manifest.json) |
| [Geth · 1.17.12-unstable · 91bc0a94](../../../clients/go-ethereum_trace.md) | 2 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-06/coverage/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/reorg-safe/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../../clients/nethermind_release.md) | 2 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-06/coverage/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/reorg-safe/manifest.json) |
| [Nethermind · 2.4.0-preview · 7f868247](../../../clients/nethermind_development.md) | 2 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-06/coverage/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/reorg-safe/manifest.json) |
| [Reth · 2.11.0 · b9abbcc1](../../../clients/reth_release.md) | RPC error `-32602` | ⚠️ Differs | [Response](../../../../evidence/2026-12-06/coverage/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/reorg-safe/manifest.json) |
| [Reth · 2.11.0 · e8dbfd2f](../../../clients/reth_development.md) | 2 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-06/coverage/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/reorg-safe/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "trace_filter",
  "params": [
    {
      "blockHash": "0xe6d9078b4964bc1b329fb12242254e21cf88ffa9a88058e515d6e79f7d8fce0d"
    }
  ]
}
```

**Reth · 2.11.0 · b9abbcc1** (`Reth Version: 2.11.0+b9abbcc1`)

- [H33](../../../decisions/H33.md): Before the switch, branch A’s block 0x2d is canonical: its hash selects A’s records, as the numeric range does. Rejected (-32602: Invalid params), where the numeric equivalent before/filter-tail has 2 records from block 0x2d.

</details>
