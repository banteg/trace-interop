# Raw nonce high

`trace_rawTransaction` · repeat · [All reports](../../README.md)

**What this checks:** Return one complete JSON-RPC response; never wrap an error envelope as a successful result. Reject a signed transaction that fails execution validity at the selected state before EVM execution, for its own violation.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.11.0 · a8548715](../../clients/anvil_release.md) | RPC error `-32003` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/repeat/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/repeat/manifest.json) |
| [Anvil · 1.11.0-nightly · e0d6316a](../../clients/anvil_development.md) | RPC error `-32003` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/repeat/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/repeat/manifest.json) |
| [Besu · 26.12.1 · fd5c6b04](../../clients/besu_release.md) | RPC error `-32006` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/repeat/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/repeat/manifest.json) |
| [Besu · 26.12-develop · 7c0b3058](../../clients/besu_development.md) | RPC error `-32006` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/repeat/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/repeat/manifest.json) |
| [Erigon · 3.9.0 · f18cfaa3](../../clients/erigon_release.md) | RPC error `-32000` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/repeat/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/repeat/manifest.json) |
| [Erigon · 3.10.0-dev · 06e6448f](../../clients/erigon_development.md) | RPC error `-32000` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/repeat/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/repeat/manifest.json) |
| [Geth · 1.17.12-stable · d3ba1c85](../../clients/go-ethereum_release.md) | RPC error `2` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/repeat/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/repeat/manifest.json) |
| [Geth · 1.17.13-unstable · 9c1288ed](../../clients/go-ethereum_trace.md) | RPC error `2` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/repeat/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/repeat/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | RPC error `-32000` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/repeat/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/repeat/manifest.json) |
| [Nethermind · 2.4.0-preview · e891d126](../../clients/nethermind_development.md) | RPC error `-32000` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/repeat/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/repeat/manifest.json) |
| [Nimbus · 0.4.5 · 0ccd0218](../../clients/nimbus-el_development.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/repeat/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/repeat/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | RPC error `-32000` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/repeat/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/repeat/manifest.json) |
| [Reth · 2.12.1 · 9932dde7](../../clients/reth_development.md) | RPC error `-32000` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/repeat/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/repeat/manifest.json) |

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

</details>
