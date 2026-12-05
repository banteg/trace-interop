# Typed zero cap positive tip/many/trace statediff vmtrace

`trace_callMany` · fee-policy · [All reports](../../../../README.md)

**What this checks:** Reject the independently invalid call for its fee/funding violation; a defect invalid regardless of state takes precedence. The eth_simulateV1 code is recommended. A supplied error.data.index must identify the failing decoded item; the field is recommended.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.10.1 · 7c15a1dd](../../../../clients/anvil_release.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-06/coverage/fee-policy/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-06/coverage/fee-policy/manifest.json) |
| [Anvil · 1.10.2-nightly · ff1ee578](../../../../clients/anvil_development.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-06/coverage/fee-policy/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-06/coverage/fee-policy/manifest.json) |
| [Besu · 26.11.3 · 88978bb4](../../../../clients/besu_release.md) | RPC error `-32000` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-06/coverage/fee-policy/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-06/coverage/fee-policy/manifest.json) |
| [Besu · 26.12-develop · affbd0b3](../../../../clients/besu_development.md) | RPC error `-32000` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-06/coverage/fee-policy/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-06/coverage/fee-policy/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../../../clients/erigon_release.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-06/coverage/fee-policy/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-06/coverage/fee-policy/manifest.json) |
| [Erigon · 3.10.0-dev · b7164237](../../../../clients/erigon_development.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-06/coverage/fee-policy/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-06/coverage/fee-policy/manifest.json) |
| [Geth · 1.17.12-unstable · 91bc0a94](../../../../clients/go-ethereum_trace.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-06/coverage/fee-policy/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-06/coverage/fee-policy/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../../../clients/nethermind_release.md) | RPC error `-32000` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-06/coverage/fee-policy/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-06/coverage/fee-policy/manifest.json) |
| [Nethermind · 2.4.0-preview · 7f868247](../../../../clients/nethermind_development.md) | RPC error `-32000` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-06/coverage/fee-policy/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-06/coverage/fee-policy/manifest.json) |
| [Reth · 2.11.0 · b9abbcc1](../../../../clients/reth_release.md) | RPC error `-32000` | ⚠️ Differs | [Response](../../../../../evidence/2026-12-06/coverage/fee-policy/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-06/coverage/fee-policy/manifest.json) |
| [Reth · 2.11.0 · e8dbfd2f](../../../../clients/reth_development.md) | RPC error `-32000` | ⚠️ Differs | [Response](../../../../../evidence/2026-12-06/coverage/fee-policy/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-06/coverage/fee-policy/manifest.json) |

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
          "data": "0x3a60005248602052436040524260605245608052333160a052413160c05260e06000f3",
          "from": "0x7e5f4552091a69125d5dfcb7b8c2659029395bdf",
          "gas": "0x30d40",
          "maxFeePerGas": "0x0",
          "maxPriorityFeePerGas": "0x1",
          "value": "0x7"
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

- [H15](../../../../decisions/H15.md): Reject the independently invalid call for its fee/funding violation; a defect invalid regardless of state takes precedence. The eth_simulateV1 code is recommended. Expected call 0: priority; observed base_fee with code -32000 (-38012 recommended). base_fee is violated too, but priority takes precedence. Positive cap/price below BASEFEE or priority cap above total cap.

**Reth · 2.11.0 · b9abbcc1** (`Reth Version: 2.11.0+b9abbcc1`)

- [H15](../../../../decisions/H15.md): Reject the independently invalid call for its fee/funding violation; a defect invalid regardless of state takes precedence. The eth_simulateV1 code is recommended. Expected call 0: priority; observed base_fee with code -32000 (-38012 recommended). base_fee is violated too, but priority takes precedence. Positive cap/price below BASEFEE or priority cap above total cap.

</details>
