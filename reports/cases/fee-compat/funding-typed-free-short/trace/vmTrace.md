# Funding typed free short/trace/vmtrace

`trace_call` · fee-compat · [All reports](../../../../README.md)

**What this checks:** The identical eth_call and trace_call request has the same observable execution output, identifiable execution halt or fee/funding rejection class. Reject the independently invalid call for its fee/funding violation; a defect invalid regardless of state takes precedence. The eth_simulateV1 code is recommended. Unrequested trace is an empty array. Unrequested stateDiff is null. Output remains a byte string under every trace selection. Every operation names its op and has only the specified members; stack words and storage operands use minimal hex quantities at every depth. Reject this independently invalid fee/funding request before execution.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.10.1 · 7c15a1dd](../../../../clients/anvil_release.md) | RPC error `-32003` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-05/eval/fee-compat/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-05/eval/fee-compat/manifest.json) |
| [Anvil · 1.10.2-nightly · ff1ee578](../../../../clients/anvil_development.md) | RPC error `-32003` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-05/eval/fee-compat/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-05/eval/fee-compat/manifest.json) |
| [Besu · 26.11.3 · 88978bb4](../../../../clients/besu_release.md) | RPC error `-32004` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-05/eval/fee-compat/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-05/eval/fee-compat/manifest.json) |
| [Besu · 26.12-develop · affbd0b3](../../../../clients/besu_development.md) | RPC error `-32004` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-05/eval/fee-compat/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-05/eval/fee-compat/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../../../clients/erigon_release.md) | RPC error `-38014` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-05/eval/fee-compat/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-05/eval/fee-compat/manifest.json) |
| [Erigon · 3.10.0-dev · b7164237](../../../../clients/erigon_development.md) | RPC error `-38014` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-05/eval/fee-compat/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-05/eval/fee-compat/manifest.json) |
| [Geth · 1.17.12-unstable · 91bc0a94](../../../../clients/go-ethereum_trace.md) | RPC error `-38014` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-05/eval/fee-compat/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-05/eval/fee-compat/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../../../clients/nethermind_release.md) | RPC error `-38014` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-05/eval/fee-compat/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-05/eval/fee-compat/manifest.json) |
| [Nethermind · 2.4.0-preview · 7f868247](../../../../clients/nethermind_development.md) | RPC error `-38014` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-05/eval/fee-compat/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-05/eval/fee-compat/manifest.json) |
| [Reth · 2.11.0 · b9abbcc1](../../../../clients/reth_release.md) | 0 call frames; output `0x` | ⚠️ Differs | [Response](../../../../../evidence/2026-12-05/eval/fee-compat/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-05/eval/fee-compat/manifest.json) |
| [Reth · 2.11.0 · e8dbfd2f](../../../../clients/reth_development.md) | 0 call frames; output `0x` | ⚠️ Differs | [Response](../../../../../evidence/2026-12-05/eval/fee-compat/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-05/eval/fee-compat/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "trace_call",
  "params": [
    {
      "data": "0x3a60005248602052436040524260605245608052333160a052413160c05260e06000f3",
      "from": "0x7e5f4552091a69125d5dfcb7b8c2659029395bdf",
      "gas": "0x30d40",
      "maxFeePerGas": "0x0",
      "maxPriorityFeePerGas": "0x0",
      "value": "0xde0b6b3a7640001"
    },
    [
      "vmTrace"
    ],
    "latest"
  ]
}
```

**Reth · 2.11.0 · e8dbfd2f** (`Reth Version: 2.11.0+e8dbfd2f`)

- [H15](../../../../decisions/H15.md): The identical eth_call and trace_call request has the same observable execution output, identifiable execution halt or fee/funding rejection class. eth_call: funds execution halt; trace_call: No root trace was returned to distinguish an execution halt from empty output.
- [H15](../../../../decisions/H15.md): Reject this independently invalid fee/funding request before execution. Value plus the applicable maximum upfront gas commitment exceeds sender balance.

**Reth · 2.11.0 · b9abbcc1** (`Reth Version: 2.11.0+b9abbcc1`)

- [H15](../../../../decisions/H15.md): The identical eth_call and trace_call request has the same observable execution output, identifiable execution halt or fee/funding rejection class. eth_call: funds execution halt; trace_call: No root trace was returned to distinguish an execution halt from empty output.
- [H15](../../../../decisions/H15.md): Reject this independently invalid fee/funding request before execution. Value plus the applicable maximum upfront gas commitment exceeds sender balance.

</details>
