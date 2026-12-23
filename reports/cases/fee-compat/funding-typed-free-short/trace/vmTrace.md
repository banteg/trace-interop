# Funding typed free short/trace/vmtrace

`trace_call` · fee-compat · [All reports](../../../../README.md)

**What this checks:** The identical eth_call and trace_call request has the same observable execution output, identifiable execution halt or fee/funding rejection class. Reject the independently invalid call for its fee/funding violation; a defect invalid regardless of state takes precedence. The eth_simulateV1 code is recommended. Unrequested trace is an empty array. Unrequested stateDiff is null. Output remains a byte string under every trace selection. Every operation names its op and has only the specified members; stack words and storage operands use minimal hex quantities at every depth. Reject this independently invalid fee/funding request before execution.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.11.0 · a8548715](../../../../clients/anvil_release.md) | RPC error `-32003` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-23/eval/fee-compat/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-23/eval/fee-compat/manifest.json) |
| [Anvil · 1.11.0-nightly · e0d6316a](../../../../clients/anvil_development.md) | RPC error `-32003` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-23/eval/fee-compat/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-23/eval/fee-compat/manifest.json) |
| [Besu · 26.12.1 · fd5c6b04](../../../../clients/besu_release.md) | RPC error `-32004` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-23/eval/fee-compat/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-23/eval/fee-compat/manifest.json) |
| [Besu · 26.12-develop · 7c0b3058](../../../../clients/besu_development.md) | RPC error `-32004` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-23/eval/fee-compat/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-23/eval/fee-compat/manifest.json) |
| [Erigon · 3.9.0 · f18cfaa3](../../../../clients/erigon_release.md) | RPC error `-38014` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-23/eval/fee-compat/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-23/eval/fee-compat/manifest.json) |
| [Erigon · 3.10.0-dev · 06e6448f](../../../../clients/erigon_development.md) | RPC error `-38014` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-23/eval/fee-compat/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-23/eval/fee-compat/manifest.json) |
| [Geth · 1.17.12-stable · d3ba1c85](../../../../clients/go-ethereum_release.md) | RPC error `-38014` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-23/eval/fee-compat/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-23/eval/fee-compat/manifest.json) |
| [Geth · 1.17.13-unstable · 9c1288ed](../../../../clients/go-ethereum_trace.md) | RPC error `-38014` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-23/eval/fee-compat/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-23/eval/fee-compat/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../../../clients/nethermind_release.md) | RPC error `-38014` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-23/eval/fee-compat/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-23/eval/fee-compat/manifest.json) |
| [Nethermind · 2.4.0-preview · e891d126](../../../../clients/nethermind_development.md) | RPC error `-38014` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-23/eval/fee-compat/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-23/eval/fee-compat/manifest.json) |
| [Nimbus · 0.4.5 · 0ccd0218](../../../../clients/nimbus-el_development.md) | 0 call frames; nonempty output | ⚠️ Differs | [Response](../../../../../evidence/2026-12-23/eval/fee-compat/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-23/eval/fee-compat/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../../../clients/reth_release.md) | 0 call frames; output `0x` | ⚠️ Differs | [Response](../../../../../evidence/2026-12-23/eval/fee-compat/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-23/eval/fee-compat/manifest.json) |
| [Reth · 2.12.1 · 9932dde7](../../../../clients/reth_development.md) | 0 call frames; output `0x` | ⚠️ Differs | [Response](../../../../../evidence/2026-12-23/eval/fee-compat/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-23/eval/fee-compat/manifest.json) |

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

**Nimbus · 0.4.5 · 0ccd0218** (`Nimbus/v0.4.5-0ccd0218/linux-amd64/Nim-2.4.4`)

- [H15](../../../../decisions/H15.md): Reject this independently invalid fee/funding request before execution. Value plus the applicable maximum upfront gas commitment exceeds sender balance.

**Reth · 2.12.1 · 9932dde7** (`Reth Version: 2.12.1+9932dde7`)

- [H15](../../../../decisions/H15.md): The identical eth_call and trace_call request has the same observable execution output, identifiable execution halt or fee/funding rejection class. eth_call: funds execution halt; trace_call: This selection omits the root. Empty bytes alone cannot distinguish a halt from an empty return.
- [H15](../../../../decisions/H15.md): Reject this independently invalid fee/funding request before execution. Value plus the applicable maximum upfront gas commitment exceeds sender balance.

**Reth · 2.12.1 · 749867fe** (`Reth Version: 2.12.1+749867fe`)

- [H15](../../../../decisions/H15.md): The identical eth_call and trace_call request has the same observable execution output, identifiable execution halt or fee/funding rejection class. eth_call: funds execution halt; trace_call: This selection omits the root. Empty bytes alone cannot distinguish a halt from an empty return.
- [H15](../../../../decisions/H15.md): Reject this independently invalid fee/funding request before execution. Value plus the applicable maximum upfront gas commitment exceeds sender balance.

</details>
