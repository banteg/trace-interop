# Defaults tip only positive/trace/trace vmtrace

`trace_call` · fee-compat · [All reports](../../../../README.md)

**What this checks:** Unrequested stateDiff is null. Output remains a byte string under every trace selection. Every creation names its creationMethod; a successful one uses address, code and gasUsed. Every operation names its op and has only the specified members; stack words and storage operands use minimal hex quantities at every depth. The identical eth_call and trace_call request has the same observable execution output, identifiable execution halt or fee/funding rejection class. Reject this independently invalid fee/funding request before execution. Reject the independently invalid call for its fee/funding violation; a defect invalid regardless of state takes precedence. The eth_simulateV1 code is recommended.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.11.0 · a8548715](../../../../clients/anvil_release.md) | 1 call frames; nonempty output | ⚠️ Differs | [Response](../../../../../evidence/2026-12-23/eval/fee-compat/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-23/eval/fee-compat/manifest.json) |
| [Anvil · 1.11.0-nightly · e0d6316a](../../../../clients/anvil_development.md) | 1 call frames; nonempty output | ⚠️ Differs | [Response](../../../../../evidence/2026-12-23/eval/fee-compat/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-23/eval/fee-compat/manifest.json) |
| [Besu · 26.12.1 · fd5c6b04](../../../../clients/besu_release.md) | RPC error `-32000` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-23/eval/fee-compat/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-23/eval/fee-compat/manifest.json) |
| [Besu · 26.12-develop · 7c0b3058](../../../../clients/besu_development.md) | RPC error `-32000` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-23/eval/fee-compat/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-23/eval/fee-compat/manifest.json) |
| [Erigon · 3.9.0 · f18cfaa3](../../../../clients/erigon_release.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-23/eval/fee-compat/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-23/eval/fee-compat/manifest.json) |
| [Erigon · 3.10.0-dev · 06e6448f](../../../../clients/erigon_development.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-23/eval/fee-compat/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-23/eval/fee-compat/manifest.json) |
| [Geth · 1.17.12-stable · d3ba1c85](../../../../clients/go-ethereum_release.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-23/eval/fee-compat/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-23/eval/fee-compat/manifest.json) |
| [Geth · 1.17.13-unstable · 9c1288ed](../../../../clients/go-ethereum_trace.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-23/eval/fee-compat/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-23/eval/fee-compat/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../../../clients/nethermind_release.md) | RPC error `-32000` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-23/eval/fee-compat/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-23/eval/fee-compat/manifest.json) |
| [Nethermind · 2.4.0-preview · e891d126](../../../../clients/nethermind_development.md) | RPC error `-32000` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-23/eval/fee-compat/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-23/eval/fee-compat/manifest.json) |
| [Nimbus · 0.4.5 · 0ccd0218](../../../../clients/nimbus-el_development.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-23/eval/fee-compat/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-23/eval/fee-compat/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../../../clients/reth_release.md) | 1 call frames; nonempty output | ⚠️ Differs | [Response](../../../../../evidence/2026-12-23/eval/fee-compat/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-23/eval/fee-compat/manifest.json) |
| [Reth · 2.12.1 · 9932dde7](../../../../clients/reth_development.md) | 1 call frames; nonempty output | ⚠️ Differs | [Response](../../../../../evidence/2026-12-23/eval/fee-compat/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-23/eval/fee-compat/manifest.json) |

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
      "maxPriorityFeePerGas": "0x1",
      "value": "0x7"
    },
    [
      "trace",
      "vmTrace"
    ],
    "latest"
  ]
}
```

**Anvil · 1.11.0-nightly · e0d6316a** (`anvil Version: 1.11.0-nightly+e0d6316a`)

- [H15](../../../../decisions/H15.md): Reject this independently invalid fee/funding request before execution. The omitted fee cap defaults to zero, below the supplied priority fee.

**Anvil · 1.11.0 · a8548715** (`anvil Version: 1.11.0+a8548715`)

- [H15](../../../../decisions/H15.md): Reject this independently invalid fee/funding request before execution. The omitted fee cap defaults to zero, below the supplied priority fee.

**Reth · 2.12.1 · 9932dde7** (`Reth Version: 2.12.1+9932dde7`)

- [H15](../../../../decisions/H15.md): Reject this independently invalid fee/funding request before execution. The omitted fee cap defaults to zero, below the supplied priority fee.

**Reth · 2.12.1 · 749867fe** (`Reth Version: 2.12.1+749867fe`)

- [H15](../../../../decisions/H15.md): Reject this independently invalid fee/funding request before execution. The omitted fee cap defaults to zero, below the supplied priority fee.

</details>
