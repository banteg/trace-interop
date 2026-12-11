# Missing block call

`trace_call` · a · [All reports](../../README.md)

**What this checks:** An unknown selected block returns an error with code -32001, never null or a result.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.10.1 · 7c15a1dd](../../clients/anvil_release.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/recapture/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/recapture/a/manifest.json) |
| [Anvil · 1.10.2-nightly · ebcdcce9](../../clients/anvil_development.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/recapture/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/recapture/a/manifest.json) |
| [Besu · 26.11.3 · 88978bb4](../../clients/besu_release.md) | RPC error `-32000` | ⚠️ Differs | [Response](../../../evidence/2026-12-11/recapture/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/recapture/a/manifest.json) |
| [Besu · 26.12-develop · af034515](../../clients/besu_development.md) | RPC error `-32000` | ⚠️ Differs | [Response](../../../evidence/2026-12-11/recapture/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/recapture/a/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../clients/erigon_release.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/recapture/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/recapture/a/manifest.json) |
| [Erigon · 3.10.0-dev · 6eb5bc7c](../../clients/erigon_development.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/recapture/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/recapture/a/manifest.json) |
| [Geth · 1.17.12-unstable · a136837b](../../clients/go-ethereum_trace.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/recapture/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/recapture/a/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/recapture/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/recapture/a/manifest.json) |
| [Nethermind · 2.4.0-preview · 167b641f](../../clients/nethermind_development.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/recapture/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/recapture/a/manifest.json) |
| [Nimbus · 0.4.5 · e2f4acfe](../../clients/nimbus-el_development.md) | RPC error `-32602` | ⚠️ Differs | [Response](../../../evidence/2026-12-11/recapture/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/recapture/a/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/recapture/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/recapture/a/manifest.json) |
| [Reth · 2.12.1 · 94cda3c9](../../clients/reth_development.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/recapture/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/recapture/a/manifest.json) |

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

**Besu · 26.12-develop · af034515** (`besu/v26.12-develop-af03451/linux-x86_64/openjdk-java-25`)

- [H06](../../decisions/H06.md): An unknown selected block returns an error with code -32001, never null or a result. Code -32000.

**Besu · 26.11.3 · 88978bb4** (`besu/v26.11.3/linux-x86_64/openjdk-java-25`)

- [H06](../../decisions/H06.md): An unknown selected block returns an error with code -32001, never null or a result. Code -32000.

**Nimbus · 0.4.5 · e2f4acfe** (`Nimbus/v0.4.5-e2f4acfe/linux-amd64/Nim-2.2.14`)

- [H06](../../decisions/H06.md): An unknown selected block returns an error with code -32001, never null or a result. Code -32602.

</details>
