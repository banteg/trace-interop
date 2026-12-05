# Funding typed exact/eth

`eth_call` · fee-compat · [All reports](../../../README.md)

**What this checks:** Retain supporting reference evidence.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.10.1 · 7c15a1dd](../../../clients/anvil_release.md) | `0x000000000000000000000000000000000000000000000000000000002da282a900000000000000` | 🔎 Control / not applicable | [Response](../../../../evidence/2026-12-05/eval/fee-compat/observations.json.gz) · [Build/run](../../../../evidence/2026-12-05/eval/fee-compat/manifest.json) |
| [Anvil · 1.10.2-nightly · ff1ee578](../../../clients/anvil_development.md) | `0x000000000000000000000000000000000000000000000000000000002da282a900000000000000` | 🔎 Control / not applicable | [Response](../../../../evidence/2026-12-05/eval/fee-compat/observations.json.gz) · [Build/run](../../../../evidence/2026-12-05/eval/fee-compat/manifest.json) |
| [Besu · 26.11.3 · 88978bb4](../../../clients/besu_release.md) | `0x000000000000000000000000000000000000000000000000000000002da282a900000000000000` | 🔎 Control / not applicable | [Response](../../../../evidence/2026-12-05/eval/fee-compat/observations.json.gz) · [Build/run](../../../../evidence/2026-12-05/eval/fee-compat/manifest.json) |
| [Besu · 26.12-develop · affbd0b3](../../../clients/besu_development.md) | `0x000000000000000000000000000000000000000000000000000000002da282a900000000000000` | 🔎 Control / not applicable | [Response](../../../../evidence/2026-12-05/eval/fee-compat/observations.json.gz) · [Build/run](../../../../evidence/2026-12-05/eval/fee-compat/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../../clients/erigon_release.md) | `0x000000000000000000000000000000000000000000000000000000002da282a900000000000000` | 🔎 Control / not applicable | [Response](../../../../evidence/2026-12-05/eval/fee-compat/observations.json.gz) · [Build/run](../../../../evidence/2026-12-05/eval/fee-compat/manifest.json) |
| [Erigon · 3.10.0-dev · b7164237](../../../clients/erigon_development.md) | `0x000000000000000000000000000000000000000000000000000000002da282a900000000000000` | 🔎 Control / not applicable | [Response](../../../../evidence/2026-12-05/eval/fee-compat/observations.json.gz) · [Build/run](../../../../evidence/2026-12-05/eval/fee-compat/manifest.json) |
| [Geth · 1.17.12-unstable · 91bc0a94](../../../clients/go-ethereum_trace.md) | `0x000000000000000000000000000000000000000000000000000000002da282a900000000000000` | 🔎 Control / not applicable | [Response](../../../../evidence/2026-12-05/eval/fee-compat/observations.json.gz) · [Build/run](../../../../evidence/2026-12-05/eval/fee-compat/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../../clients/nethermind_release.md) | `0x000000000000000000000000000000000000000000000000000000002da282a900000000000000` | 🔎 Control / not applicable | [Response](../../../../evidence/2026-12-05/eval/fee-compat/observations.json.gz) · [Build/run](../../../../evidence/2026-12-05/eval/fee-compat/manifest.json) |
| [Nethermind · 2.4.0-preview · 7f868247](../../../clients/nethermind_development.md) | `0x000000000000000000000000000000000000000000000000000000002da282a900000000000000` | 🔎 Control / not applicable | [Response](../../../../evidence/2026-12-05/eval/fee-compat/observations.json.gz) · [Build/run](../../../../evidence/2026-12-05/eval/fee-compat/manifest.json) |
| [Reth · 2.11.0 · b9abbcc1](../../../clients/reth_release.md) | `0x000000000000000000000000000000000000000000000000000000002da282a900000000000000` | 🔎 Control / not applicable | [Response](../../../../evidence/2026-12-05/eval/fee-compat/observations.json.gz) · [Build/run](../../../../evidence/2026-12-05/eval/fee-compat/manifest.json) |
| [Reth · 2.11.0 · e8dbfd2f](../../../clients/reth_development.md) | `0x000000000000000000000000000000000000000000000000000000002da282a900000000000000` | 🔎 Control / not applicable | [Response](../../../../evidence/2026-12-05/eval/fee-compat/observations.json.gz) · [Build/run](../../../../evidence/2026-12-05/eval/fee-compat/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "eth_call",
  "params": [
    {
      "data": "0x3a60005248602052436040524260605245608052333160a052413160c05260e06000f3",
      "from": "0x7e5f4552091a69125d5dfcb7b8c2659029395bdf",
      "gas": "0x30d40",
      "maxFeePerGas": "0x5b450550",
      "maxPriorityFeePerGas": "0x1",
      "value": "0xddfa02b44ed9c00"
    },
    "latest"
  ]
}
```

**Anvil · 1.10.2-nightly · ff1ee578** (`anvil Version: 1.10.2-nightly+ff1ee578`)

- [H15](../../../decisions/H15.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

**Anvil · 1.10.1 · 7c15a1dd** (`anvil Version: 1.10.1+7c15a1dd`)

- [H15](../../../decisions/H15.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

**Besu · 26.12-develop · affbd0b3** (`besu/v26.12-develop-affbd0b/linux-x86_64/openjdk-java-25`)

- [H15](../../../decisions/H15.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

**Besu · 26.11.3 · 88978bb4** (`besu/v26.11.3/linux-x86_64/openjdk-java-25`)

- [H15](../../../decisions/H15.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

**Erigon · 3.10.0-dev · b7164237** (`3.10.0-dev-b7164237`)

- [H15](../../../decisions/H15.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

**Erigon · 3.8.3 · 0c8ba465** (`3.8.3-0c8ba465`)

- [H15](../../../decisions/H15.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

**Geth · 1.17.12-unstable · 91bc0a94** (`Geth/v1.17.12-unstable-91bc0a94-2026-12-04/linux-amd64/go1.26.1`)

- [H15](../../../decisions/H15.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

**Nethermind · 2.4.0-preview · 7f868247** (`2.4.0-preview+7f868247`)

- [H15](../../../decisions/H15.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

**Nethermind · 2.3.0 · 8b187c8c** (`2.3.0+8b187c8c`)

- [H15](../../../decisions/H15.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

**Reth · 2.11.0 · e8dbfd2f** (`Reth Version: 2.11.0+e8dbfd2f`)

- [H15](../../../decisions/H15.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

**Reth · 2.11.0 · b9abbcc1** (`Reth Version: 2.11.0+b9abbcc1`)

- [H15](../../../decisions/H15.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

</details>
