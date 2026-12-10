# After/call hash a canonical

`trace_call` · reorg-safe · [All reports](../../../README.md)

**What this checks:** requireCanonical true with the hash of branch A’s noncanonical block 0x2d is an error (-32001), never an execution. Assess this declared topic case. Unrequested vmTrace is null. Unrequested stateDiff is null. Output remains a byte string under every trace selection. Every creation names its creationMethod; a successful one uses address, code and gasUsed.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.11.3 · 88978bb4](../../../clients/besu_release.md) | RPC error `-32602` | ⚠️ Differs | [Response](../../../../evidence/2026-12-10/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/reorg-safe/manifest.json) |
| [Besu · 26.12-develop · af034515](../../../clients/besu_development.md) | RPC error `-32602` | ⚠️ Differs | [Response](../../../../evidence/2026-12-10/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/reorg-safe/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../../clients/erigon_release.md) | RPC error `-32603` | ⚠️ Differs | [Response](../../../../evidence/2026-12-10/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/reorg-safe/manifest.json) |
| [Erigon · 3.10.0-dev · 6eb5bc7c](../../../clients/erigon_development.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-10/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/reorg-safe/manifest.json) |
| [Geth · 1.17.12-unstable · a136837b](../../../clients/go-ethereum_trace.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-10/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/reorg-safe/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../../clients/nethermind_release.md) | RPC error `-32000` | ⚠️ Differs | [Response](../../../../evidence/2026-12-10/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/reorg-safe/manifest.json) |
| [Nethermind · 2.4.0-preview · 167b641f](../../../clients/nethermind_development.md) | RPC error `-32000` | ⚠️ Differs | [Response](../../../../evidence/2026-12-10/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/reorg-safe/manifest.json) |
| [Nimbus · 0.4.5 · e2f4acfe](../../../clients/nimbus-el_development.md) | Setup incomplete; not assessed | ⚪ Not assessed | [Response](../../../../evidence/2026-12-10/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/reorg-safe/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../../clients/reth_release.md) | 1 call frames; nonempty output | ⚠️ Differs | [Response](../../../../evidence/2026-12-10/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/reorg-safe/manifest.json) |
| [Reth · 2.12.1 · 94cda3c9](../../../clients/reth_development.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-10/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/reorg-safe/manifest.json) |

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

**Besu · 26.12-develop · af034515** (`besu/v26.12-develop-af03451/linux-x86_64/openjdk-java-25`)

- [H06](../../../decisions/H06.md): requireCanonical true with the hash of branch A’s noncanonical block 0x2d is an error (-32001), never an execution. Observed rpc_error -32602: Invalid block param (block not found); the code must be -32001.

**Besu · 26.11.3 · 88978bb4** (`besu/v26.11.3/linux-x86_64/openjdk-java-25`)

- [H06](../../../decisions/H06.md): requireCanonical true with the hash of branch A’s noncanonical block 0x2d is an error (-32001), never an execution. Observed rpc_error -32602: Invalid block param (block not found); the code must be -32001.

**Erigon · 3.8.3 · 0c8ba465** (`3.8.3-0c8ba465`)

- [H06](../../../decisions/H06.md): requireCanonical true with the hash of branch A’s noncanonical block 0x2d is an error (-32001), never an execution. Observed rpc_error -32603: hash e6d9078b4964bc1b329fb12242254e21cf88ffa9a88058e515d6e79f7d8fce0d is not currently canonical; the code must be -32001.

**Nethermind · 2.4.0-preview · 167b641f** (`2.4.0-preview+167b641f`)

- [H06](../../../decisions/H06.md): requireCanonical true with the hash of branch A’s noncanonical block 0x2d is an error (-32001), never an execution. Observed rpc_error -32000: 0xe6d9078b4964bc1b329fb12242254e21cf88ffa9a88058e515d6e79f7d8fce0d block is not canonical; the code must be -32001.

**Nethermind · 2.3.0 · 8b187c8c** (`2.3.0+8b187c8c`)

- [H06](../../../decisions/H06.md): requireCanonical true with the hash of branch A’s noncanonical block 0x2d is an error (-32001), never an execution. Observed rpc_error -32000: 0xe6d9078b4964bc1b329fb12242254e21cf88ffa9a88058e515d6e79f7d8fce0d block is not canonical; the code must be -32001.

**Nimbus · 0.4.5 · e2f4acfe** (`Nimbus/v0.4.5-e2f4acfe/linux-amd64/Nim-2.2.14`)

- [H06](../../../decisions/H06.md): Assess this declared topic case. Scenario setup stopped: canonical RPC head did not become 0xf0b1510b2a9c8d4c4bd1ff2c578ddbffc04741aa06b3cc8680a343741ef15e84

**Reth · 2.12.1 · 749867fe** (`Reth Version: 2.12.1+749867fe`)

- [H06](../../../decisions/H06.md): requireCanonical true with the hash of branch A’s noncanonical block 0x2d is an error (-32001), never an execution. Observed result with output 0x000000000000000000000000000000000000000000000000000000000000002d0000000000000000000000000000000000c097ce7bc90715b34b9f10000000060000000000

</details>
