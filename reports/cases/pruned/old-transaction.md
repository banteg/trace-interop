# Old transaction

`trace_transaction` · pruned · [All reports](../../README.md)

**What this checks:** Unavailable historical state returns an error (4444, pruned history, recommended), never a result or null.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.11.3 · 88978bb4](../../clients/besu_release.md) | `[]` | ⚠️ Differs | [Response](../../../evidence/2026-12-06/coverage/pruned/observations.json.gz) · [Build/run](../../../evidence/2026-12-06/coverage/pruned/manifest.json) |
| [Besu · 26.12-develop · affbd0b3](../../clients/besu_development.md) | `[]` | ⚠️ Differs | [Response](../../../evidence/2026-12-06/coverage/pruned/observations.json.gz) · [Build/run](../../../evidence/2026-12-06/coverage/pruned/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../clients/erigon_release.md) | RPC error `-32000` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-06/coverage/pruned/observations.json.gz) · [Build/run](../../../evidence/2026-12-06/coverage/pruned/manifest.json) |
| [Erigon · 3.10.0-dev · b7164237](../../clients/erigon_development.md) | RPC error `4444` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-06/coverage/pruned/observations.json.gz) · [Build/run](../../../evidence/2026-12-06/coverage/pruned/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | RPC error `-32002` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-06/coverage/pruned/observations.json.gz) · [Build/run](../../../evidence/2026-12-06/coverage/pruned/manifest.json) |
| [Nethermind · 2.4.0-preview · 7f868247](../../clients/nethermind_development.md) | RPC error `-32002` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-06/coverage/pruned/observations.json.gz) · [Build/run](../../../evidence/2026-12-06/coverage/pruned/manifest.json) |
| [Reth · 2.11.0 · b9abbcc1](../../clients/reth_release.md) | RPC error `-32603` | ⚠️ Differs | [Response](../../../evidence/2026-12-06/coverage/pruned/observations.json.gz) · [Build/run](../../../evidence/2026-12-06/coverage/pruned/manifest.json) |
| [Reth · 2.11.0 · e8dbfd2f](../../clients/reth_development.md) | RPC error `4444` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-06/coverage/pruned/observations.json.gz) · [Build/run](../../../evidence/2026-12-06/coverage/pruned/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "trace_transaction",
  "params": [
    "0x55d219e322321525fb6d15c388d730e0f6d0ae119e68163ffcea6d3ee50fa738"
  ]
}
```

**Besu · 26.12-develop · affbd0b3** (`besu/v26.12-develop-affbd0b/linux-x86_64/openjdk-java-25`)

- [H06](../../decisions/H06.md): Unavailable historical state returns an error (4444, pruned history, recommended), never a result or null.

**Besu · 26.11.3 · 88978bb4** (`besu/v26.11.3/linux-x86_64/openjdk-java-25`)

- [H06](../../decisions/H06.md): Unavailable historical state returns an error (4444, pruned history, recommended), never a result or null.

**Reth · 2.11.0 · b9abbcc1** (`Reth Version: 2.11.0+b9abbcc1`)

- [H06](../../decisions/H06.md): Unavailable historical state returns an error (4444, pruned history, recommended), never a result or null. Code -32603 (4444 recommended).

</details>
