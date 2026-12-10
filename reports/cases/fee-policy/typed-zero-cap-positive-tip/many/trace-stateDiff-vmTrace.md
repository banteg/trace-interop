# Typed zero cap positive tip/many/trace statediff vmtrace

`trace_callMany` · fee-policy · [All reports](../../../../README.md)

**What this checks:** Reject the independently invalid call for its fee/funding violation; a defect invalid regardless of state takes precedence. The eth_simulateV1 code is recommended. A supplied error.data.index must identify the failing decoded item; the field is recommended. Return one execution envelope per input call, in order. Reject this independently invalid fee/funding request before execution.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.10.1 · 7c15a1dd](../../../../clients/anvil_release.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-10/eval/fee-policy/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-10/eval/fee-policy/manifest.json) |
| [Anvil · 1.10.2-nightly · ebcdcce9](../../../../clients/anvil_development.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-10/eval/fee-policy/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-10/eval/fee-policy/manifest.json) |
| [Besu · 26.11.3 · 88978bb4](../../../../clients/besu_release.md) | RPC error `-32000` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-10/eval/fee-policy/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-10/eval/fee-policy/manifest.json) |
| [Besu · 26.12-develop · af034515](../../../../clients/besu_development.md) | RPC error `-32000` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-10/eval/fee-policy/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-10/eval/fee-policy/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../../../clients/erigon_release.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-10/eval/fee-policy/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-10/eval/fee-policy/manifest.json) |
| [Erigon · 3.10.0-dev · 6eb5bc7c](../../../../clients/erigon_development.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-10/eval/fee-policy/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-10/eval/fee-policy/manifest.json) |
| [Geth · 1.17.12-unstable · a136837b](../../../../clients/go-ethereum_trace.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-10/eval/fee-policy/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-10/eval/fee-policy/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../../../clients/nethermind_release.md) | RPC error `-32000` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-10/eval/fee-policy/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-10/eval/fee-policy/manifest.json) |
| [Nethermind · 2.4.0-preview · 167b641f](../../../../clients/nethermind_development.md) | RPC error `-32000` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-10/eval/fee-policy/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-10/eval/fee-policy/manifest.json) |
| [Nimbus · 0.4.5 · e2f4acfe](../../../../clients/nimbus-el_development.md) | 1 records | ⚠️ Differs | [Response](../../../../../evidence/2026-12-10/eval/fee-policy/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-10/eval/fee-policy/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../../../clients/reth_release.md) | RPC error `-32000` | ⚠️ Differs | [Response](../../../../../evidence/2026-12-10/eval/fee-policy/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-10/eval/fee-policy/manifest.json) |
| [Reth · 2.12.1 · 94cda3c9](../../../../clients/reth_development.md) | RPC error `-32000` | ⚠️ Differs | [Response](../../../../../evidence/2026-12-10/eval/fee-policy/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-10/eval/fee-policy/manifest.json) |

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

**Nimbus · 0.4.5 · e2f4acfe** (`Nimbus/v0.4.5-e2f4acfe/linux-amd64/Nim-2.2.14`)

- [H15](../../../../decisions/H15.md): Reject this independently invalid fee/funding request before execution. Positive cap/price below BASEFEE or priority cap above total cap.

**Reth · 2.12.1 · 94cda3c9** (`Reth Version: 2.12.1+94cda3c9`)

- [H15](../../../../decisions/H15.md): Reject the independently invalid call for its fee/funding violation; a defect invalid regardless of state takes precedence. The eth_simulateV1 code is recommended. Expected call 0: priority; observed base_fee with code -32000 (-38012 recommended). base_fee is violated too, but priority takes precedence. Positive cap/price below BASEFEE or priority cap above total cap.

**Reth · 2.12.1 · 749867fe** (`Reth Version: 2.12.1+749867fe`)

- [H15](../../../../decisions/H15.md): Reject the independently invalid call for its fee/funding violation; a defect invalid regardless of state takes precedence. The eth_simulateV1 code is recommended. Expected call 0: priority; observed base_fee with code -32000 (-38012 recommended). base_fee is violated too, but priority takes precedence. Positive cap/price below BASEFEE or priority cap above total cap.

</details>
