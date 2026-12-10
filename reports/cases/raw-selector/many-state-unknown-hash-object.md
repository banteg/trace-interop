# Many state unknown hash object

`trace_callMany` · raw-selector · [All reports](../../README.md)

**What this checks:** An unknown block hash is an error (-32001), never an execution on another block.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.10.1 · 7c15a1dd](../../clients/anvil_release.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/raw-selector/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/raw-selector/manifest.json) |
| [Anvil · 1.10.2-nightly · ebcdcce9](../../clients/anvil_development.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/raw-selector/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/raw-selector/manifest.json) |
| [Besu · 26.11.3 · 88978bb4](../../clients/besu_release.md) | RPC error `-32602` | ⚠️ Differs | [Response](../../../evidence/2026-12-10/eval/raw-selector/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/raw-selector/manifest.json) |
| [Besu · 26.12-develop · af034515](../../clients/besu_development.md) | RPC error `-32602` | ⚠️ Differs | [Response](../../../evidence/2026-12-10/eval/raw-selector/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/raw-selector/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../clients/erigon_release.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/raw-selector/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/raw-selector/manifest.json) |
| [Erigon · 3.10.0-dev · 6eb5bc7c](../../clients/erigon_development.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/raw-selector/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/raw-selector/manifest.json) |
| [Geth · 1.17.12-unstable · a136837b](../../clients/go-ethereum_trace.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/raw-selector/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/raw-selector/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/raw-selector/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/raw-selector/manifest.json) |
| [Nethermind · 2.4.0-preview · 167b641f](../../clients/nethermind_development.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/raw-selector/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/raw-selector/manifest.json) |
| [Nimbus · 0.4.5 · e2f4acfe](../../clients/nimbus-el_development.md) | RPC error `-32602` | ⚠️ Differs | [Response](../../../evidence/2026-12-10/eval/raw-selector/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/raw-selector/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/raw-selector/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/raw-selector/manifest.json) |
| [Reth · 2.12.1 · 94cda3c9](../../clients/reth_development.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/raw-selector/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/raw-selector/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "trace_callMany",
  "params": [
    [
      [
        {
          "data": "0x43600052734a0f1452281bcec5bd90c3dce6162a5995bfe9df316020524860405260606000f3",
          "from": "0x84e75c28348fb86acea1a93a39426d7d60f4cc46",
          "gas": "0x30d40",
          "gasPrice": "0x77359400"
        },
        [
          "trace"
        ]
      ]
    ],
    {
      "blockHash": "0x128a3820efc14eda90d8323e7ed3491cca7efdab25774a8b0b918c2b556b90f3"
    }
  ]
}
```

**Besu · 26.12-develop · af034515** (`besu/v26.12-develop-af03451/linux-x86_64/openjdk-java-25`)

- [H06](../../decisions/H06.md): An unknown block hash is an error (-32001), never an execution on another block. Observed rpc_error -32602: Invalid block param (block not found); the code must be -32001.

**Besu · 26.11.3 · 88978bb4** (`besu/v26.11.3/linux-x86_64/openjdk-java-25`)

- [H06](../../decisions/H06.md): An unknown block hash is an error (-32001), never an execution on another block. Observed rpc_error -32602: Invalid block param (block not found); the code must be -32001.

**Nimbus · 0.4.5 · e2f4acfe** (`Nimbus/v0.4.5-e2f4acfe/linux-amd64/Nim-2.2.14`)

- [H06](../../decisions/H06.md): An unknown block hash is an error (-32001), never an execution on another block. Observed rpc_error -32602: No block with hash 0x128a3820efc14eda90d8323e7ed3491cca7efdab25774a8b0b918c2b556b90f3; the code must be -32001.

</details>
