# Filter blockhash unknown count zero

`trace_filter` · h30 · [All reports](../../README.md)

**What this checks:** An unknown hash is an error even with count 0: the selector is validated before any count 0 shortcut, so [] does not pass.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.11.0 · a8548715](../../clients/anvil_release.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/h30/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/h30/manifest.json) |
| [Anvil · 1.11.0-nightly · e0d6316a](../../clients/anvil_development.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/h30/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/h30/manifest.json) |
| [Besu · 26.12.1 · fd5c6b04](../../clients/besu_release.md) | RPC error `-32000` | ⚠️ Differs | [Response](../../../evidence/2026-12-23/eval/h30/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/h30/manifest.json) |
| [Besu · 26.12-develop · 7c0b3058](../../clients/besu_development.md) | RPC error `-32000` | ⚠️ Differs | [Response](../../../evidence/2026-12-23/eval/h30/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/h30/manifest.json) |
| [Erigon · 3.9.0 · f18cfaa3](../../clients/erigon_release.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/h30/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/h30/manifest.json) |
| [Erigon · 3.10.0-dev · 06e6448f](../../clients/erigon_development.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/h30/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/h30/manifest.json) |
| [Geth · 1.17.12-stable · d3ba1c85](../../clients/go-ethereum_release.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/h30/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/h30/manifest.json) |
| [Geth · 1.17.13-unstable · 9c1288ed](../../clients/go-ethereum_trace.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/h30/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/h30/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/h30/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/h30/manifest.json) |
| [Nethermind · 2.4.0-preview · e891d126](../../clients/nethermind_development.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/h30/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/h30/manifest.json) |
| [Nimbus · 0.4.5 · 0ccd0218](../../clients/nimbus-el_development.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/h30/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/h30/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/h30/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/h30/manifest.json) |
| [Reth · 2.12.1 · 9932dde7](../../clients/reth_development.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/h30/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/h30/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "trace_filter",
  "params": [
    {
      "blockHash": "0xf41d91222581f534cea6e7278e4a4e7e8e1c4fb3494dc9e4be41268beeaadd79",
      "count": 0
    }
  ]
}
```

**Besu · 26.12-develop · 7c0b3058** (`besu/v26.12-develop-7c0b305/linux-x86_64/openjdk-java-25`)

- [H33](../../decisions/H33.md): An unknown hash is an error even with count 0: the selector is validated before any count 0 shortcut, so [] does not pass. Rejected (-32000: Block not found); the code must be -32001.

**Besu · 26.12.1 · fd5c6b04** (`besu/v26.12.1/linux-x86_64/openjdk-java-25`)

- [H33](../../decisions/H33.md): An unknown hash is an error even with count 0: the selector is validated before any count 0 shortcut, so [] does not pass. Rejected (-32000: Block not found); the code must be -32001.

</details>
