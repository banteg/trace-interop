# After/call hash a

`trace_call` · reorg-safe · [All reports](../../../README.md)

**What this checks:** A hash selects its block even when it is not canonical, as in eth_call: the call runs on branch A’s block 0x2d, or is an error when the client no longer holds that block (-32001) or its state (4444 recommended); never on the canonical branch. Unrequested vmTrace is null. Unrequested stateDiff is null. Output remains a byte string under every trace selection. Every creation names its creationMethod; a successful one uses address, code and gasUsed. Assess this declared topic case.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.11.3 · 88978bb4](../../../clients/besu_release.md) | RPC error `-32602` | ⚠️ Differs | [Response](../../../../evidence/2026-12-10/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/reorg-safe/manifest.json) |
| [Besu · 26.12-develop · af034515](../../../clients/besu_development.md) | RPC error `-32602` | ⚠️ Differs | [Response](../../../../evidence/2026-12-10/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/reorg-safe/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../../clients/erigon_release.md) | RPC error `-32603` | ⚠️ Differs | [Response](../../../../evidence/2026-12-10/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/reorg-safe/manifest.json) |
| [Erigon · 3.10.0-dev · 6eb5bc7c](../../../clients/erigon_development.md) | RPC error `4444` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-10/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/reorg-safe/manifest.json) |
| [Geth · 1.17.12-unstable · a136837b](../../../clients/go-ethereum_trace.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-10/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/reorg-safe/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../../clients/nethermind_release.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-10/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/reorg-safe/manifest.json) |
| [Nethermind · 2.4.0-preview · 167b641f](../../../clients/nethermind_development.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-10/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/reorg-safe/manifest.json) |
| [Nimbus · 0.4.5 · e2f4acfe](../../../clients/nimbus-el_development.md) | Setup incomplete; not assessed | ⚪ Not assessed | [Response](../../../../evidence/2026-12-10/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/reorg-safe/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../../clients/reth_release.md) | RPC error `-32001` | ⚠️ Differs | [Response](../../../../evidence/2026-12-10/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/reorg-safe/manifest.json) |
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
    "0xe6d9078b4964bc1b329fb12242254e21cf88ffa9a88058e515d6e79f7d8fce0d"
  ]
}
```

**Besu · 26.12-develop · af034515** (`besu/v26.12-develop-af03451/linux-x86_64/openjdk-java-25`)

- [H32](../../../decisions/H32.md): A hash selects its block even when it is not canonical, as in eth_call: the call runs on branch A’s block 0x2d, or is an error when the client no longer holds that block (-32001) or its state (4444 recommended); never on the canonical branch. Expected an execution; rejected as invalid params (-32602: Invalid block param (block not found)).

**Besu · 26.11.3 · 88978bb4** (`besu/v26.11.3/linux-x86_64/openjdk-java-25`)

- [H32](../../../decisions/H32.md): A hash selects its block even when it is not canonical, as in eth_call: the call runs on branch A’s block 0x2d, or is an error when the client no longer holds that block (-32001) or its state (4444 recommended); never on the canonical branch. Expected an execution; rejected as invalid params (-32602: Invalid block param (block not found)).

**Erigon · 3.8.3 · 0c8ba465** (`3.8.3-0c8ba465`)

- [H32](../../../decisions/H32.md): A hash selects its block even when it is not canonical, as in eth_call: the call runs on branch A’s block 0x2d, or is an error when the client no longer holds that block (-32001) or its state (4444 recommended); never on the canonical branch. Expected an execution; rpc_error -32603: hash e6d9078b4964bc1b329fb12242254e21cf88ffa9a88058e515d6e79f7d8fce0d is not currently canonical.

**Nimbus · 0.4.5 · e2f4acfe** (`Nimbus/v0.4.5-e2f4acfe/linux-amd64/Nim-2.2.14`)

- [H32](../../../decisions/H32.md): Assess this declared topic case. Scenario setup stopped: canonical RPC head did not become 0xf0b1510b2a9c8d4c4bd1ff2c578ddbffc04741aa06b3cc8680a343741ef15e84

**Reth · 2.12.1 · 749867fe** (`Reth Version: 2.12.1+749867fe`)

- [H32](../../../decisions/H32.md): A hash selects its block even when it is not canonical, as in eth_call: the call runs on branch A’s block 0x2d, or is an error when the client no longer holds that block (-32001) or its state (4444 recommended); never on the canonical branch. Expected an execution; rpc_error -32001: block not found: hash 0xe6d9078b4964bc1b329fb12242254e21cf88ffa9a88058e515d6e79f7d8fce0d.

</details>
