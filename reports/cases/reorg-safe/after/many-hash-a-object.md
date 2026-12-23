# After/many hash a object

`trace_callMany` · reorg-safe · [All reports](../../../README.md)

**What this checks:** A hash selects its block even when it is not canonical, as in eth_call: the call runs on branch A’s block 0x2d, or is an error when the client no longer holds that block (-32001) or its state (4444 recommended); never on the canonical branch. Return one execution envelope per input call, in order.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.12.1 · fd5c6b04](../../../clients/besu_release.md) | RPC error `-32602` | ⚠️ Differs | [Response](../../../../evidence/2026-12-23/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reorg-safe/manifest.json) |
| [Besu · 26.12-develop · 7c0b3058](../../../clients/besu_development.md) | RPC error `-32602` | ⚠️ Differs | [Response](../../../../evidence/2026-12-23/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reorg-safe/manifest.json) |
| [Erigon · 3.9.0 · f18cfaa3](../../../clients/erigon_release.md) | RPC error `4444` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reorg-safe/manifest.json) |
| [Erigon · 3.10.0-dev · 06e6448f](../../../clients/erigon_development.md) | RPC error `4444` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reorg-safe/manifest.json) |
| [Geth · 1.17.12-stable · d3ba1c85](../../../clients/go-ethereum_release.md) | 1 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reorg-safe/manifest.json) |
| [Geth · 1.17.13-unstable · 9c1288ed](../../../clients/go-ethereum_trace.md) | 1 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reorg-safe/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../../clients/nethermind_release.md) | 1 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reorg-safe/manifest.json) |
| [Nethermind · 2.4.0-preview · e891d126](../../../clients/nethermind_development.md) | 1 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reorg-safe/manifest.json) |
| [Nimbus · 0.4.5 · 0ccd0218](../../../clients/nimbus-el_development.md) | 1 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reorg-safe/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../../clients/reth_release.md) | RPC error `-32001` | ⚠️ Differs | [Response](../../../../evidence/2026-12-23/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reorg-safe/manifest.json) |
| [Reth · 2.12.1 · 9932dde7](../../../clients/reth_development.md) | RPC error `-32001` | ⚠️ Differs | [Response](../../../../evidence/2026-12-23/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reorg-safe/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "trace_callMany",
  "params": [
    [
      [
        {
          "from": "0x84e75c28348fb86acea1a93a39426d7d60f4cc46",
          "gas": "0x30d40",
          "gasPrice": "0x77359400",
          "data": "0x43600052734a0f1452281bcec5bd90c3dce6162a5995bfe9df316020524860405260606000f3"
        },
        [
          "trace"
        ]
      ]
    ],
    {
      "blockHash": "0xe6d9078b4964bc1b329fb12242254e21cf88ffa9a88058e515d6e79f7d8fce0d"
    }
  ]
}
```

**Besu · 26.12-develop · 7c0b3058** (`besu/v26.12-develop-7c0b305/linux-x86_64/openjdk-java-25`)

- [H32](../../../decisions/H32.md): A hash selects its block even when it is not canonical, as in eth_call: the call runs on branch A’s block 0x2d, or is an error when the client no longer holds that block (-32001) or its state (4444 recommended); never on the canonical branch. Expected an execution; rejected as invalid params (-32602: Invalid block param (block not found)).

**Besu · 26.12.1 · fd5c6b04** (`besu/v26.12.1/linux-x86_64/openjdk-java-25`)

- [H32](../../../decisions/H32.md): A hash selects its block even when it is not canonical, as in eth_call: the call runs on branch A’s block 0x2d, or is an error when the client no longer holds that block (-32001) or its state (4444 recommended); never on the canonical branch. Expected an execution; rejected as invalid params (-32602: Invalid block param (block not found)).

**Reth · 2.12.1 · 9932dde7** (`Reth Version: 2.12.1+9932dde7`)

- [H32](../../../decisions/H32.md): A hash selects its block even when it is not canonical, as in eth_call: the call runs on branch A’s block 0x2d, or is an error when the client no longer holds that block (-32001) or its state (4444 recommended); never on the canonical branch. Expected an execution; rpc_error -32001: block not found: hash 0xe6d9078b4964bc1b329fb12242254e21cf88ffa9a88058e515d6e79f7d8fce0d.

**Reth · 2.12.1 · 749867fe** (`Reth Version: 2.12.1+749867fe`)

- [H32](../../../decisions/H32.md): A hash selects its block even when it is not canonical, as in eth_call: the call runs on branch A’s block 0x2d, or is an error when the client no longer holds that block (-32001) or its state (4444 recommended); never on the canonical branch. Expected an execution; rpc_error -32001: block not found: hash 0xe6d9078b4964bc1b329fb12242254e21cf88ffa9a88058e515d6e79f7d8fce0d.

</details>
