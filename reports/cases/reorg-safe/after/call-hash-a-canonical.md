# After/call hash a canonical

`trace_call` · reorg-safe · [All reports](../../../README.md)

**What this checks:** requireCanonical true with the hash of branch A’s noncanonical block 0x2d is an error (-32001), never an execution. Unrequested vmTrace is null. Unrequested stateDiff is null. Output remains a byte string under every trace selection. Every creation names its creationMethod; a successful one uses address, code and gasUsed.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.11.3 · 88978bb4](../../../clients/besu_release.md) | RPC error `-32602` | ⚠️ Differs | [Response](../../../../evidence/2026-12-06/coverage/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/reorg-safe/manifest.json) |
| [Besu · 26.12-develop · affbd0b3](../../../clients/besu_development.md) | RPC error `-32602` | ⚠️ Differs | [Response](../../../../evidence/2026-12-06/coverage/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/reorg-safe/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../../clients/erigon_release.md) | RPC error `-32603` | ⚠️ Differs | [Response](../../../../evidence/2026-12-06/coverage/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/reorg-safe/manifest.json) |
| [Erigon · 3.10.0-dev · b7164237](../../../clients/erigon_development.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-06/coverage/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/reorg-safe/manifest.json) |
| [Geth · 1.17.12-unstable · 91bc0a94](../../../clients/go-ethereum_trace.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-06/coverage/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/reorg-safe/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../../clients/nethermind_release.md) | RPC error `-32000` | ⚠️ Differs | [Response](../../../../evidence/2026-12-06/coverage/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/reorg-safe/manifest.json) |
| [Nethermind · 2.4.0-preview · 7f868247](../../../clients/nethermind_development.md) | RPC error `-32000` | ⚠️ Differs | [Response](../../../../evidence/2026-12-06/coverage/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/reorg-safe/manifest.json) |
| [Reth · 2.11.0 · b9abbcc1](../../../clients/reth_release.md) | 1 call frames; nonempty output | ⚠️ Differs | [Response](../../../../evidence/2026-12-06/coverage/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/reorg-safe/manifest.json) |
| [Reth · 2.11.0 · e8dbfd2f](../../../clients/reth_development.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-06/coverage/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/reorg-safe/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "trace_call",
  "params": [
    {
      "from": "0x84e75c28348fb86acea1a93a39426d7d60f4cc46",
      "gas": "0x30d40",
      "gasPrice": "0x77359400",
      "data": "0x43600052734a0f1452281bcec5bd90c3dce6162a5995bfe9df316020524860405260606000f3"
    },
    [
      "trace"
    ],
    {
      "blockHash": "0xe6d9078b4964bc1b329fb12242254e21cf88ffa9a88058e515d6e79f7d8fce0d",
      "requireCanonical": true
    }
  ]
}
```

**Besu · 26.12-develop · affbd0b3** (`besu/v26.12-develop-affbd0b/linux-x86_64/openjdk-java-25`)

- [H06](../../../decisions/H06.md): requireCanonical true with the hash of branch A’s noncanonical block 0x2d is an error (-32001), never an execution. Observed rpc_error -32602: Invalid block param (block not found); the code must be -32001.

**Besu · 26.11.3 · 88978bb4** (`besu/v26.11.3/linux-x86_64/openjdk-java-25`)

- [H06](../../../decisions/H06.md): requireCanonical true with the hash of branch A’s noncanonical block 0x2d is an error (-32001), never an execution. Observed rpc_error -32602: Invalid block param (block not found); the code must be -32001.

**Erigon · 3.8.3 · 0c8ba465** (`3.8.3-0c8ba465`)

- [H06](../../../decisions/H06.md): requireCanonical true with the hash of branch A’s noncanonical block 0x2d is an error (-32001), never an execution. Observed rpc_error -32603: hash e6d9078b4964bc1b329fb12242254e21cf88ffa9a88058e515d6e79f7d8fce0d is not currently canonical; the code must be -32001.

**Nethermind · 2.4.0-preview · 7f868247** (`2.4.0-preview+7f868247`)

- [H06](../../../decisions/H06.md): requireCanonical true with the hash of branch A’s noncanonical block 0x2d is an error (-32001), never an execution. Observed rpc_error -32000: 0xe6d9078b4964bc1b329fb12242254e21cf88ffa9a88058e515d6e79f7d8fce0d block is not canonical; the code must be -32001.

**Nethermind · 2.3.0 · 8b187c8c** (`2.3.0+8b187c8c`)

- [H06](../../../decisions/H06.md): requireCanonical true with the hash of branch A’s noncanonical block 0x2d is an error (-32001), never an execution. Observed rpc_error -32000: 0xe6d9078b4964bc1b329fb12242254e21cf88ffa9a88058e515d6e79f7d8fce0d block is not canonical; the code must be -32001.

**Reth · 2.11.0 · b9abbcc1** (`Reth Version: 2.11.0+b9abbcc1`)

- [H06](../../../decisions/H06.md): requireCanonical true with the hash of branch A’s noncanonical block 0x2d is an error (-32001), never an execution. Observed result with output 0x000000000000000000000000000000000000000000000000000000000000002d0000000000000000000000000000000000c097ce7bc90715b34b9f10000000060000000000

</details>
