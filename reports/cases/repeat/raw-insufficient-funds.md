# Raw insufficient funds

`trace_rawTransaction` · repeat · [All reports](../../README.md)

**What this checks:** Return one complete JSON-RPC response; never wrap an error envelope as a successful result. Reject a signed transaction that fails execution validity at the selected state before EVM execution, for its own violation.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.10.1 · 7c15a1dd](../../clients/anvil_release.md) | RPC error `-32003` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/repeat/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/repeat/manifest.json) |
| [Anvil · 1.10.2-nightly · ebcdcce9](../../clients/anvil_development.md) | RPC error `-32003` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/repeat/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/repeat/manifest.json) |
| [Besu · 26.11.3 · 88978bb4](../../clients/besu_release.md) | RPC error `-32004` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/repeat/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/repeat/manifest.json) |
| [Besu · 26.12-develop · af034515](../../clients/besu_development.md) | RPC error `-32004` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/repeat/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/repeat/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../clients/erigon_release.md) | RPC error `-32000` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/repeat/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/repeat/manifest.json) |
| [Erigon · 3.10.0-dev · 6eb5bc7c](../../clients/erigon_development.md) | RPC error `-32000` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/repeat/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/repeat/manifest.json) |
| [Geth · 1.17.12-unstable · a136837b](../../clients/go-ethereum_trace.md) | RPC error `809` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/repeat/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/repeat/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | RPC error `-32000` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/repeat/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/repeat/manifest.json) |
| [Nethermind · 2.4.0-preview · 167b641f](../../clients/nethermind_development.md) | RPC error `-32000` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/repeat/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/repeat/manifest.json) |
| [Nimbus · 0.4.5 · e2f4acfe](../../clients/nimbus-el_development.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/repeat/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/repeat/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | RPC error `-32003` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/repeat/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/repeat/manifest.json) |
| [Reth · 2.12.1 · 94cda3c9](../../clients/reth_development.md) | RPC error `-32003` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/repeat/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/repeat/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "trace_rawTransaction",
  "params": [
    "0xf86a80847735940082520894000000000000000000000000000000000000123401808718e5bb3abd10a0a0aca7ebc30807b79807337959a904b47c9c067f725b99878e04064bbda2b253c3a03d83e51caa10aa91fc8422e47b95b7f8a2bbd409422f007a5bc93715e1de2b9e",
    [
      "trace",
      "stateDiff",
      "vmTrace"
    ]
  ]
}
```

</details>
