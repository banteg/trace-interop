# Raw nonce high

`trace_rawTransaction` · a · [All reports](../../README.md)

**What this checks:** Return one complete JSON-RPC response; never wrap an error envelope as a successful result. Reject a signed transaction that fails execution validity at the selected state before EVM execution, for its own violation. Assess the declared property.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.10.1 · 7c15a1dd](../../clients/anvil_release.md) | RPC error `-32003` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/a/manifest.json) |
| [Anvil · 1.10.2-nightly · ebcdcce9](../../clients/anvil_development.md) | RPC error `-32003` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/a/manifest.json) |
| [Besu · 26.11.3 · 88978bb4](../../clients/besu_release.md) | RPC error `-32006` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/a/manifest.json) |
| [Besu · 26.12-develop · af034515](../../clients/besu_development.md) | RPC error `-32006` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/a/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../clients/erigon_release.md) | RPC error `-32000` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/a/manifest.json) |
| [Erigon · 3.10.0-dev · 6eb5bc7c](../../clients/erigon_development.md) | RPC error `-32000` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/a/manifest.json) |
| [Geth · 1.17.12-unstable · a136837b](../../clients/go-ethereum_trace.md) | RPC error `2` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/a/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | RPC error `-32000` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/a/manifest.json) |
| [Nethermind · 2.4.0-preview · 167b641f](../../clients/nethermind_development.md) | RPC error `-32000` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/a/manifest.json) |
| [Nimbus · 0.4.5 · e2f4acfe](../../clients/nimbus-el_development.md) | transport error | 🚧 Blocked | [Response](../../../evidence/2026-12-10/eval/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/a/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | RPC error `-32000` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/a/manifest.json) |
| [Reth · 2.12.1 · 94cda3c9](../../clients/reth_development.md) | RPC error `-32000` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/a/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "trace_rawTransaction",
  "params": [
    "0xf86b8186847735940082520894000000000000000000000000000000000000123401808718e5bb3abd109fa07088ff5b782a62ee95e868e0cb949f05a4fa52e5dff86136e2d3f5eaa9cfb34ba053f2145a9d3b1d5f726bef1e95aa15db4ab7f50099330d2bbe31dae1e73698ce",
    [
      "trace",
      "stateDiff",
      "vmTrace"
    ]
  ]
}
```

**Nimbus · 0.4.5 · e2f4acfe** (`Nimbus/v0.4.5-e2f4acfe/linux-amd64/Nim-2.2.14`)

- [H13](../../decisions/H13.md): Assess the declared property. Cannot inspect this property: transport_error.

</details>
