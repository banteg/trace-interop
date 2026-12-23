# Raw validation wrong chain all

`trace_rawTransaction` · raw-validation · [All reports](../../README.md)

**What this checks:** Return one complete JSON-RPC response; never wrap an error envelope as a successful result. Reject a signed transaction that fails execution validity at the selected state before EVM execution, for its own violation.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.11.0 · a8548715](../../clients/anvil_release.md) | RPC error `-32003` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/raw-validation/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/raw-validation/manifest.json) |
| [Anvil · 1.11.0-nightly · e0d6316a](../../clients/anvil_development.md) | RPC error `-32003` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/raw-validation/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/raw-validation/manifest.json) |
| [Besu · 26.12.1 · fd5c6b04](../../clients/besu_release.md) | RPC error `-32000` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/raw-validation/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/raw-validation/manifest.json) |
| [Besu · 26.12-develop · 7c0b3058](../../clients/besu_development.md) | RPC error `-32000` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/raw-validation/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/raw-validation/manifest.json) |
| [Erigon · 3.9.0 · f18cfaa3](../../clients/erigon_release.md) | RPC error `-32000` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/raw-validation/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/raw-validation/manifest.json) |
| [Erigon · 3.10.0-dev · 06e6448f](../../clients/erigon_development.md) | RPC error `-32000` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/raw-validation/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/raw-validation/manifest.json) |
| [Geth · 1.17.12-stable · d3ba1c85](../../clients/go-ethereum_release.md) | RPC error `-32003` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/raw-validation/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/raw-validation/manifest.json) |
| [Geth · 1.17.13-unstable · 9c1288ed](../../clients/go-ethereum_trace.md) | RPC error `-32003` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/raw-validation/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/raw-validation/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | RPC error `-32000` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/raw-validation/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/raw-validation/manifest.json) |
| [Nethermind · 2.4.0-preview · e891d126](../../clients/nethermind_development.md) | RPC error `-32000` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/raw-validation/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/raw-validation/manifest.json) |
| [Nimbus · 0.4.5 · 0ccd0218](../../clients/nimbus-el_development.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/raw-validation/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/raw-validation/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | RPC error `-32000` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/raw-validation/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/raw-validation/manifest.json) |
| [Reth · 2.12.1 · 9932dde7](../../clients/reth_development.md) | RPC error `-32000` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/raw-validation/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/raw-validation/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "trace_rawTransaction",
  "params": [
    "0xf86b0a842da282a9830186a094000000000000000000000000000000000000100201808718e5bb3abd10a1a0a9a71b4f058fd89aace7adbd5ee61eea3c2835bc1cc824d38ce04dbd2ebef001a03fada387bb48b772cd034614ca62886282abed9a436e4d6597823eef30208f07",
    [
      "trace",
      "stateDiff",
      "vmTrace"
    ]
  ]
}
```

</details>
