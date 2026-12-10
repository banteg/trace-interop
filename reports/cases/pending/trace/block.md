# Trace/block

`trace_block` · pending · [All reports](../../../README.md)

**What this checks:** Accept pending only with a real pending environment, the block after the head; otherwise reject it (-32602 recommended), never evaluating latest instead.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.11.3 · 88978bb4](../../../clients/besu_release.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-10/eval/pending/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/pending/manifest.json) |
| [Besu · 26.12-develop · af034515](../../../clients/besu_development.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-10/eval/pending/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/pending/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../../clients/erigon_release.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-10/eval/pending/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/pending/manifest.json) |
| [Erigon · 3.10.0-dev · 6eb5bc7c](../../../clients/erigon_development.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-10/eval/pending/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/pending/manifest.json) |
| [Geth · 1.17.12-unstable · a136837b](../../../clients/go-ethereum_trace.md) | 1 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-10/eval/pending/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/pending/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../../clients/nethermind_release.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-10/eval/pending/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/pending/manifest.json) |
| [Nethermind · 2.4.0-preview · 167b641f](../../../clients/nethermind_development.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-10/eval/pending/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/pending/manifest.json) |
| [Nimbus · 0.4.5 · e2f4acfe](../../../clients/nimbus-el_development.md) | 3 records | ⚠️ Differs | [Response](../../../../evidence/2026-12-10/eval/pending/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/pending/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../../clients/reth_release.md) | 1 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-10/eval/pending/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/pending/manifest.json) |
| [Reth · 2.12.1 · 94cda3c9](../../../clients/reth_development.md) | 1 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-10/eval/pending/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/pending/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "trace_block",
  "params": [
    "pending"
  ]
}
```

**Nimbus · 0.4.5 · e2f4acfe** (`Nimbus/v0.4.5-e2f4acfe/linux-amd64/Nim-2.2.14`)

- [H32](../../../decisions/H32.md): Accept pending only with a real pending environment, the block after the head; otherwise reject it (-32602 recommended), never evaluating latest instead. Records from blocks [48] with hashes ['0xf0b1510b2a9c8d4c4bd1ff2c578ddbffc04741aa06b3cc8680a343741ef15e84']; the head is 48. 0xf0b1510b2a9c8d4c4bd1ff2c578ddbffc04741aa06b3cc8680a343741ef15e84 is a canonical block hash. The pooled transaction 0xa5ecd8bea38daf73327710f814278a9dd16292def35e16dc5e1aa6165face4a4 is missing.

</details>
