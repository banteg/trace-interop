# After/filter hash a

`trace_filter` · reorg-safe · [All reports](../../../README.md)

**What this checks:** After the switch to branch B, A’s block 0x2d is noncanonical: its hash is an error (-32001), never B’s [] or records. Assess this declared topic case.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.11.3 · 88978bb4](../../../clients/besu_release.md) | RPC error `-32000` | ⚠️ Differs | [Response](../../../../evidence/2026-12-10/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/reorg-safe/manifest.json) |
| [Besu · 26.12-develop · af034515](../../../clients/besu_development.md) | RPC error `-32000` | ⚠️ Differs | [Response](../../../../evidence/2026-12-10/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/reorg-safe/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../../clients/erigon_release.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-10/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/reorg-safe/manifest.json) |
| [Erigon · 3.10.0-dev · 6eb5bc7c](../../../clients/erigon_development.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-10/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/reorg-safe/manifest.json) |
| [Geth · 1.17.12-unstable · a136837b](../../../clients/go-ethereum_trace.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-10/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/reorg-safe/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../../clients/nethermind_release.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-10/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/reorg-safe/manifest.json) |
| [Nethermind · 2.4.0-preview · 167b641f](../../../clients/nethermind_development.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-10/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/reorg-safe/manifest.json) |
| [Nimbus · 0.4.5 · e2f4acfe](../../../clients/nimbus-el_development.md) | Setup incomplete; not assessed | ⚪ Not assessed | [Response](../../../../evidence/2026-12-10/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/reorg-safe/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../../clients/reth_release.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-10/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/reorg-safe/manifest.json) |
| [Reth · 2.12.1 · 94cda3c9](../../../clients/reth_development.md) | RPC error `-32001` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-10/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/reorg-safe/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "trace_filter",
  "params": [
    {
      "blockHash": "0xe6d9078b4964bc1b329fb12242254e21cf88ffa9a88058e515d6e79f7d8fce0d"
    }
  ]
}
```

**Besu · 26.12-develop · af034515** (`besu/v26.12-develop-af03451/linux-x86_64/openjdk-java-25`)

- [H33](../../../decisions/H33.md): After the switch to branch B, A’s block 0x2d is noncanonical: its hash is an error (-32001), never B’s [] or records. Rejected (-32000: Block not found); the code must be -32001.

**Besu · 26.11.3 · 88978bb4** (`besu/v26.11.3/linux-x86_64/openjdk-java-25`)

- [H33](../../../decisions/H33.md): After the switch to branch B, A’s block 0x2d is noncanonical: its hash is an error (-32001), never B’s [] or records. Rejected (-32000: Block not found); the code must be -32001.

**Nimbus · 0.4.5 · e2f4acfe** (`Nimbus/v0.4.5-e2f4acfe/linux-amd64/Nim-2.2.14`)

- [H33](../../../decisions/H33.md): Assess this declared topic case. Scenario setup stopped: canonical RPC head did not become 0xf0b1510b2a9c8d4c4bd1ff2c578ddbffc04741aa06b3cc8680a343741ef15e84

</details>
