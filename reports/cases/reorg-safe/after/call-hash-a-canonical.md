# After/call hash a canonical

`trace_call` · reorg-safe · [All reports](../../../README.md)

**What this checks:** requireCanonical true rejects branch A’s noncanonical block 0x2d. Accept -32001, or -32000 if eth_getBlockByHash still returns that block. Unrequested vmTrace is null. Unrequested stateDiff is null. Output remains a byte string under every trace selection. Every creation names its creationMethod; a successful one uses address, code and gasUsed.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.12.1 · fd5c6b04](../../../clients/besu_release.md) | RPC error `-32602` | ⚠️ Differs | [Response](../../../../evidence/2026-12-23/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reorg-safe/manifest.json) |
| [Besu · 26.12-develop · 7c0b3058](../../../clients/besu_development.md) | RPC error `-32602` | ⚠️ Differs | [Response](../../../../evidence/2026-12-23/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reorg-safe/manifest.json) |
| [Erigon · 3.9.0 · f18cfaa3](../../../clients/erigon_release.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reorg-safe/manifest.json) |
| [Erigon · 3.10.0-dev · 06e6448f](../../../clients/erigon_development.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reorg-safe/manifest.json) |
| [Geth · 1.17.12-stable · d3ba1c85](../../../clients/go-ethereum_release.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reorg-safe/manifest.json) |
| [Geth · 1.17.13-unstable · 9c1288ed](../../../clients/go-ethereum_trace.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reorg-safe/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../../clients/nethermind_release.md) | RPC error `-32000` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reorg-safe/manifest.json) |
| [Nethermind · 2.4.0-preview · e891d126](../../../clients/nethermind_development.md) | RPC error `-32000` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reorg-safe/manifest.json) |
| [Nimbus · 0.4.5 · 0ccd0218](../../../clients/nimbus-el_development.md) | 1 call frames; nonempty output | ⚠️ Differs | [Response](../../../../evidence/2026-12-23/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reorg-safe/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../../clients/reth_release.md) | 1 call frames; nonempty output | ⚠️ Differs | [Response](../../../../evidence/2026-12-23/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reorg-safe/manifest.json) |
| [Reth · 2.12.1 · 9932dde7](../../../clients/reth_development.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reorg-safe/manifest.json) |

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

**Besu · 26.12-develop · 7c0b3058** (`besu/v26.12-develop-7c0b305/linux-x86_64/openjdk-java-25`)

- [H06](../../../decisions/H06.md): requireCanonical true rejects branch A’s noncanonical block 0x2d. Accept -32001, or -32000 if eth_getBlockByHash still returns that block. Observed rpc_error -32602: Invalid block param (block not found); the code must be -32001 or -32000.

**Besu · 26.12.1 · fd5c6b04** (`besu/v26.12.1/linux-x86_64/openjdk-java-25`)

- [H06](../../../decisions/H06.md): requireCanonical true rejects branch A’s noncanonical block 0x2d. Accept -32001, or -32000 if eth_getBlockByHash still returns that block. Observed rpc_error -32602: Invalid block param (block not found); the code must be -32001 or -32000.

**Nimbus · 0.4.5 · 0ccd0218** (`Nimbus/v0.4.5-0ccd0218/linux-amd64/Nim-2.4.4`)

- [H06](../../../decisions/H06.md): requireCanonical true rejects branch A’s noncanonical block 0x2d. Accept -32001, or -32000 if eth_getBlockByHash still returns that block. Observed result with output 0x000000000000000000000000000000000000000000000000000000000000002d0000000000000000000000000000000000c097ce7bc90715b34b9f10000000060000000000

**Reth · 2.12.1 · 749867fe** (`Reth Version: 2.12.1+749867fe`)

- [H06](../../../decisions/H06.md): requireCanonical true rejects branch A’s noncanonical block 0x2d. Accept -32001, or -32000 if eth_getBlockByHash still returns that block. Observed result with output 0x000000000000000000000000000000000000000000000000000000000000002d0000000000000000000000000000000000c097ce7bc90715b34b9f10000000060000000000

</details>
