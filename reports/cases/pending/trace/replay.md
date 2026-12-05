# Trace/replay

`trace_replayBlockTransactions` · pending · [All reports](../../../README.md)

**What this checks:** Accept pending only with a real pending environment, the block after the head; otherwise reject it (-32602 recommended), never evaluating latest instead.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.11.3 · 88978bb4](../../../clients/besu_release.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-05/eval/pending/observations.json.gz) · [Build/run](../../../../evidence/2026-12-05/eval/pending/manifest.json) |
| [Besu · 26.12-develop · affbd0b3](../../../clients/besu_development.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-05/eval/pending/observations.json.gz) · [Build/run](../../../../evidence/2026-12-05/eval/pending/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../../clients/erigon_release.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-05/eval/pending/observations.json.gz) · [Build/run](../../../../evidence/2026-12-05/eval/pending/manifest.json) |
| [Erigon · 3.10.0-dev · b7164237](../../../clients/erigon_development.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-05/eval/pending/observations.json.gz) · [Build/run](../../../../evidence/2026-12-05/eval/pending/manifest.json) |
| [Geth · 1.17.12-unstable · 91bc0a94](../../../clients/go-ethereum_trace.md) | 1 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-05/eval/pending/observations.json.gz) · [Build/run](../../../../evidence/2026-12-05/eval/pending/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../../clients/nethermind_release.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-05/eval/pending/observations.json.gz) · [Build/run](../../../../evidence/2026-12-05/eval/pending/manifest.json) |
| [Nethermind · 2.4.0-preview · 7f868247](../../../clients/nethermind_development.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-05/eval/pending/observations.json.gz) · [Build/run](../../../../evidence/2026-12-05/eval/pending/manifest.json) |
| [Reth · 2.11.0 · b9abbcc1](../../../clients/reth_release.md) | 1 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-05/eval/pending/observations.json.gz) · [Build/run](../../../../evidence/2026-12-05/eval/pending/manifest.json) |
| [Reth · 2.11.0 · e8dbfd2f](../../../clients/reth_development.md) | 1 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-05/eval/pending/observations.json.gz) · [Build/run](../../../../evidence/2026-12-05/eval/pending/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "trace_replayBlockTransactions",
  "params": [
    "pending",
    [
      "trace"
    ]
  ]
}
```

</details>
