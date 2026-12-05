# Sequential funding large/many/trace statediff vmtrace

`trace_callMany` · fee-policy · [All reports](../../../../README.md)

**What this checks:** A failure found after output exists is one complete JSON-RPC error with no partial result, or an aborted transport. Reject the independently invalid call for its fee/funding violation; a defect invalid regardless of state takes precedence. The eth_simulateV1 code is recommended. A supplied error.data.index must identify the failing decoded item; the field is recommended. Return one execution envelope per input call, in order. Reject this independently invalid fee/funding request before execution.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.10.1 · 7c15a1dd](../../../../clients/anvil_release.md) | RPC error `-32003` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-06/coverage/fee-policy/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-06/coverage/fee-policy/manifest.json) |
| [Anvil · 1.10.2-nightly · ff1ee578](../../../../clients/anvil_development.md) | RPC error `-32003` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-06/coverage/fee-policy/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-06/coverage/fee-policy/manifest.json) |
| [Besu · 26.11.3 · 88978bb4](../../../../clients/besu_release.md) | RPC error `-32004` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-06/coverage/fee-policy/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-06/coverage/fee-policy/manifest.json) |
| [Besu · 26.12-develop · affbd0b3](../../../../clients/besu_development.md) | RPC error `-32004` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-06/coverage/fee-policy/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-06/coverage/fee-policy/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../../../clients/erigon_release.md) | RPC error `-38014` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-06/coverage/fee-policy/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-06/coverage/fee-policy/manifest.json) |
| [Erigon · 3.10.0-dev · b7164237](../../../../clients/erigon_development.md) | RPC error `-38014` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-06/coverage/fee-policy/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-06/coverage/fee-policy/manifest.json) |
| [Geth · 1.17.12-unstable · 91bc0a94](../../../../clients/go-ethereum_trace.md) | RPC error `-38014` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-06/coverage/fee-policy/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-06/coverage/fee-policy/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../../../clients/nethermind_release.md) | transport error | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-06/coverage/fee-policy/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-06/coverage/fee-policy/manifest.json) |
| [Nethermind · 2.4.0-preview · 7f868247](../../../../clients/nethermind_development.md) | transport error | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-06/coverage/fee-policy/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-06/coverage/fee-policy/manifest.json) |
| [Reth · 2.11.0 · b9abbcc1](../../../../clients/reth_release.md) | 2 records | ⚠️ Differs | [Response](../../../../../evidence/2026-12-06/coverage/fee-policy/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-06/coverage/fee-policy/manifest.json) |
| [Reth · 2.11.0 · e8dbfd2f](../../../../clients/reth_development.md) | 2 records | ⚠️ Differs | [Response](../../../../../evidence/2026-12-06/coverage/fee-policy/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-06/coverage/fee-policy/manifest.json) |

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
          "data": "0x6113885b600190038060035700",
          "from": "0x7e5f4552091a69125d5dfcb7b8c2659029395bdf",
          "gas": "0x30d40",
          "gasPrice": "0x2da282a9",
          "value": "0x0"
        },
        [
          "trace",
          "stateDiff",
          "vmTrace"
        ]
      ],
      [
        {
          "data": "0x",
          "from": "0x7e5f4552091a69125d5dfcb7b8c2659029395bdf",
          "gas": "0x30d40",
          "gasPrice": "0x2da282a9",
          "to": "0x0000000000000000000000000000000000004444",
          "value": "0xde02b6f7625c0c0"
        },
        [
          "trace",
          "stateDiff",
          "vmTrace"
        ]
      ]
    ],
    "latest"
  ]
}
```

**Reth · 2.11.0 · e8dbfd2f** (`Reth Version: 2.11.0+e8dbfd2f`)

- [H25](../../../../decisions/H25.md): A failure found after output exists is one complete JSON-RPC error with no partial result, or an aborted transport. Completed the bundle, so no failure occurred after output existed.
- [H15](../../../../decisions/H15.md): Reject this independently invalid fee/funding request before execution. Second call funding must use the post-fee balance of the first call, whose trace is large.

**Reth · 2.11.0 · b9abbcc1** (`Reth Version: 2.11.0+b9abbcc1`)

- [H25](../../../../decisions/H25.md): A failure found after output exists is one complete JSON-RPC error with no partial result, or an aborted transport. Completed the bundle, so no failure occurred after output existed.
- [H15](../../../../decisions/H15.md): Reject this independently invalid fee/funding request before execution. Second call funding must use the post-fee balance of the first call, whose trace is large.

</details>
