# Get integer path

`trace_get` · a · [All reports](../../README.md)

**What this checks:** Malformed input returns an error (-32602 recommended).

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.10.1 · 7c15a1dd](../../clients/anvil_release.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/a/manifest.json) |
| [Anvil · 1.10.2-nightly · ff1ee578](../../clients/anvil_development.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/a/manifest.json) |
| [Besu · 26.11.3 · 88978bb4](../../clients/besu_release.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/a/manifest.json) |
| [Besu · 26.12-develop · affbd0b3](../../clients/besu_development.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/a/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../clients/erigon_release.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/a/manifest.json) |
| [Erigon · 3.10.0-dev · b7164237](../../clients/erigon_development.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/a/manifest.json) |
| [Geth · 1.17.12-unstable · 91bc0a94](../../clients/go-ethereum_trace.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/a/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/a/manifest.json) |
| [Nethermind · 2.4.0-preview · 7f868247](../../clients/nethermind_development.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/a/manifest.json) |
| [Reth · 2.11.0 · b9abbcc1](../../clients/reth_release.md) | One frame, path `[6, 0]` | ⚠️ Differs | [Response](../../../evidence/2026-12-05/eval/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/a/manifest.json) |
| [Reth · 2.11.0 · e8dbfd2f](../../clients/reth_development.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/a/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "trace_get",
  "params": [
    "0x55d219e322321525fb6d15c388d730e0f6d0ae119e68163ffcea6d3ee50fa738",
    [
      6,
      0
    ]
  ]
}
```

**Reth · 2.11.0 · b9abbcc1** (`Reth Version: 2.11.0+b9abbcc1`)

- [H14](../../decisions/H14.md): Malformed input returns an error (-32602 recommended). 6 is not of type 'string'; 0 is not of type 'string'

</details>
