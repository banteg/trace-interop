# Missing block call

`trace_call` · a · [All reports](../../README.md)

**What this checks:** An unknown selected block returns an error with code -32001, never null or a result.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.11.0 · a8548715](../../clients/anvil_release.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/a/manifest.json) |
| [Anvil · 1.11.0-nightly · e0d6316a](../../clients/anvil_development.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/a/manifest.json) |
| [Besu · 26.12.1 · fd5c6b04](../../clients/besu_release.md) | RPC error `-32000` | ⚠️ Differs | [Response](../../../evidence/2026-12-23/eval/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/a/manifest.json) |
| [Besu · 26.12-develop · 7c0b3058](../../clients/besu_development.md) | RPC error `-32000` | ⚠️ Differs | [Response](../../../evidence/2026-12-23/eval/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/a/manifest.json) |
| [Erigon · 3.9.0 · f18cfaa3](../../clients/erigon_release.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/a/manifest.json) |
| [Erigon · 3.10.0-dev · 06e6448f](../../clients/erigon_development.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/a/manifest.json) |
| [Geth · 1.17.12-stable · d3ba1c85](../../clients/go-ethereum_release.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/a/manifest.json) |
| [Geth · 1.17.13-unstable · 9c1288ed](../../clients/go-ethereum_trace.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/a/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/a/manifest.json) |
| [Nethermind · 2.4.0-preview · e891d126](../../clients/nethermind_development.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/a/manifest.json) |
| [Nimbus · 0.4.5 · 0ccd0218](../../clients/nimbus-el_development.md) | RPC error `-32602` | ⚠️ Differs | [Response](../../../evidence/2026-12-23/eval/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/a/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/a/manifest.json) |
| [Reth · 2.12.1 · 9932dde7](../../clients/reth_development.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/a/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "trace_call",
  "params": [
    {
      "from": "0x7435ed30a8b4aeb0877cef0c6e8cffe834eb865f",
      "to": "0x0000000000000000000000000000000000001002",
      "gas": "0x927c0",
      "gasPrice": "0x77359400",
      "data": "0x"
    },
    [
      "trace"
    ],
    "0xffff"
  ]
}
```

**Besu · 26.12-develop · 7c0b3058** (`besu/v26.12-develop-7c0b305/linux-x86_64/openjdk-java-25`)

- [H06](../../decisions/H06.md): An unknown selected block returns an error with code -32001, never null or a result. Code -32000.

**Besu · 26.12.1 · fd5c6b04** (`besu/v26.12.1/linux-x86_64/openjdk-java-25`)

- [H06](../../decisions/H06.md): An unknown selected block returns an error with code -32001, never null or a result. Code -32000.

**Nimbus · 0.4.5 · 0ccd0218** (`Nimbus/v0.4.5-0ccd0218/linux-amd64/Nim-2.4.4`)

- [H06](../../decisions/H06.md): An unknown selected block returns an error with code -32001, never null or a result. Code -32602.

</details>
