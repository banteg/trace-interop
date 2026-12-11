# Old transaction

`trace_transaction` · pruned-long · [All reports](../../README.md)

**What this checks:** Unavailable historical state returns an error (4444, pruned history, recommended), never a result or null.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.11.3 · 88978bb4](../../clients/besu_release.md) | `[]` | ⚠️ Differs | [Response](../../../evidence/2026-12-11/supplement/pruned-long/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/pruned-long/manifest.json) |
| [Besu · 26.12-develop · af034515](../../clients/besu_development.md) | `[]` | ⚠️ Differs | [Response](../../../evidence/2026-12-11/supplement/pruned-long/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/pruned-long/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../clients/erigon_release.md) | RPC error `-32000` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/pruned-long/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/pruned-long/manifest.json) |
| [Erigon · 3.10.0-dev · 6eb5bc7c](../../clients/erigon_development.md) | RPC error `4444` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/pruned-long/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/pruned-long/manifest.json) |
| [Geth · 1.17.12-unstable · a136837b](../../clients/go-ethereum_trace.md) | RPC error `4444` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/pruned-long/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/pruned-long/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | RPC error `-32002` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/pruned-long/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/pruned-long/manifest.json) |
| [Nethermind · 2.4.0-preview · 167b641f](../../clients/nethermind_development.md) | RPC error `-32002` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/pruned-long/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/pruned-long/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | RPC error `4444` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/pruned-long/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/pruned-long/manifest.json) |
| [Reth · 2.12.1 · 94cda3c9](../../clients/reth_development.md) | RPC error `4444` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/pruned-long/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/pruned-long/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "trace_transaction",
  "params": [
    "0xcd375ad516bbeeaea924b6e78e80f308a6e43b77bdf1ab96ad903a2f06f9437f"
  ]
}
```

**Besu · 26.12-develop · af034515** (`besu/v26.12-develop-af03451/linux-x86_64/openjdk-java-25`)

- [H06](../../decisions/H06.md): Unavailable historical state returns an error (4444, pruned history, recommended), never a result or null.

**Besu · 26.11.3 · 88978bb4** (`besu/v26.11.3/linux-x86_64/openjdk-java-25`)

- [H06](../../decisions/H06.md): Unavailable historical state returns an error (4444, pruned history, recommended), never a result or null.

</details>
