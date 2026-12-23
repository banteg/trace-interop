# Funding typed exact/eth

`eth_call` · fee-compat · [All reports](../../../README.md)

**What this checks:** Retain supporting reference evidence.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.11.0 · a8548715](../../../clients/anvil_release.md) | `0x000000000000000000000000000000000000000000000000000000002da282a900000000000000` | 🔎 Control / not applicable | [Response](../../../../evidence/2026-12-23/eval/fee-compat/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/fee-compat/manifest.json) |
| [Anvil · 1.11.0-nightly · e0d6316a](../../../clients/anvil_development.md) | `0x000000000000000000000000000000000000000000000000000000002da282a900000000000000` | 🔎 Control / not applicable | [Response](../../../../evidence/2026-12-23/eval/fee-compat/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/fee-compat/manifest.json) |
| [Besu · 26.12.1 · fd5c6b04](../../../clients/besu_release.md) | `0x000000000000000000000000000000000000000000000000000000002da282a900000000000000` | 🔎 Control / not applicable | [Response](../../../../evidence/2026-12-23/eval/fee-compat/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/fee-compat/manifest.json) |
| [Besu · 26.12-develop · 7c0b3058](../../../clients/besu_development.md) | `0x000000000000000000000000000000000000000000000000000000002da282a900000000000000` | 🔎 Control / not applicable | [Response](../../../../evidence/2026-12-23/eval/fee-compat/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/fee-compat/manifest.json) |
| [Erigon · 3.9.0 · f18cfaa3](../../../clients/erigon_release.md) | `0x000000000000000000000000000000000000000000000000000000002da282a900000000000000` | 🔎 Control / not applicable | [Response](../../../../evidence/2026-12-23/eval/fee-compat/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/fee-compat/manifest.json) |
| [Erigon · 3.10.0-dev · 06e6448f](../../../clients/erigon_development.md) | `0x000000000000000000000000000000000000000000000000000000002da282a900000000000000` | 🔎 Control / not applicable | [Response](../../../../evidence/2026-12-23/eval/fee-compat/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/fee-compat/manifest.json) |
| [Geth · 1.17.12-stable · d3ba1c85](../../../clients/go-ethereum_release.md) | `0x000000000000000000000000000000000000000000000000000000002da282a900000000000000` | 🔎 Control / not applicable | [Response](../../../../evidence/2026-12-23/eval/fee-compat/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/fee-compat/manifest.json) |
| [Geth · 1.17.13-unstable · 9c1288ed](../../../clients/go-ethereum_trace.md) | `0x000000000000000000000000000000000000000000000000000000002da282a900000000000000` | 🔎 Control / not applicable | [Response](../../../../evidence/2026-12-23/eval/fee-compat/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/fee-compat/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../../clients/nethermind_release.md) | `0x000000000000000000000000000000000000000000000000000000002da282a900000000000000` | 🔎 Control / not applicable | [Response](../../../../evidence/2026-12-23/eval/fee-compat/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/fee-compat/manifest.json) |
| [Nethermind · 2.4.0-preview · e891d126](../../../clients/nethermind_development.md) | `0x000000000000000000000000000000000000000000000000000000002da282a900000000000000` | 🔎 Control / not applicable | [Response](../../../../evidence/2026-12-23/eval/fee-compat/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/fee-compat/manifest.json) |
| [Nimbus · 0.4.5 · 0ccd0218](../../../clients/nimbus-el_development.md) | `0x000000000000000000000000000000000000000000000000000000002da282a900000000000000` | 🔎 Control / not applicable | [Response](../../../../evidence/2026-12-23/eval/fee-compat/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/fee-compat/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../../clients/reth_release.md) | `0x000000000000000000000000000000000000000000000000000000002da282a900000000000000` | 🔎 Control / not applicable | [Response](../../../../evidence/2026-12-23/eval/fee-compat/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/fee-compat/manifest.json) |
| [Reth · 2.12.1 · 9932dde7](../../../clients/reth_development.md) | `0x000000000000000000000000000000000000000000000000000000002da282a900000000000000` | 🔎 Control / not applicable | [Response](../../../../evidence/2026-12-23/eval/fee-compat/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/fee-compat/manifest.json) |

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

**Anvil · 1.11.0-nightly · e0d6316a** (`anvil Version: 1.11.0-nightly+e0d6316a`)

- [H15](../../../decisions/H15.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

**Anvil · 1.11.0 · a8548715** (`anvil Version: 1.11.0+a8548715`)

- [H15](../../../decisions/H15.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

**Besu · 26.12-develop · 7c0b3058** (`besu/v26.12-develop-7c0b305/linux-x86_64/openjdk-java-25`)

- [H15](../../../decisions/H15.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

**Besu · 26.12.1 · fd5c6b04** (`besu/v26.12.1/linux-x86_64/openjdk-java-25`)

- [H15](../../../decisions/H15.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

**Erigon · 3.10.0-dev · 06e6448f** (`3.10.0-dev-06e6448f`)

- [H15](../../../decisions/H15.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

**Erigon · 3.9.0 · f18cfaa3** (`3.9.0-f18cfaa3`)

- [H15](../../../decisions/H15.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

**Geth · 1.17.12-stable · d3ba1c85** (`Geth/v1.17.12-stable-d3ba1c85/linux-amd64/go1.27.5`)

- [H15](../../../decisions/H15.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

**Geth · 1.17.13-unstable · 9c1288ed** (`Geth/v1.17.13-unstable-9c1288ed-2026-12-23/linux-amd64/go1.26.1`)

- [H15](../../../decisions/H15.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

**Nethermind · 2.4.0-preview · e891d126** (`2.4.0-preview+e891d126`)

- [H15](../../../decisions/H15.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

**Nethermind · 2.3.0 · 8b187c8c** (`2.3.0+8b187c8c`)

- [H15](../../../decisions/H15.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

**Nimbus · 0.4.5 · 0ccd0218** (`Nimbus/v0.4.5-0ccd0218/linux-amd64/Nim-2.4.4`)

- [H15](../../../decisions/H15.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

**Reth · 2.12.1 · 9932dde7** (`Reth Version: 2.12.1+9932dde7`)

- [H15](../../../decisions/H15.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

**Reth · 2.12.1 · 749867fe** (`Reth Version: 2.12.1+749867fe`)

- [H15](../../../decisions/H15.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

</details>
