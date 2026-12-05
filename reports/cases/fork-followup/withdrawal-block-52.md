# Withdrawal block 52

`eth_getBlockByNumber` · fork-followup · [All reports](../../README.md)

**What this checks:** Retain supporting reference evidence.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.11.3 · 88978bb4](../../clients/besu_release.md) | Object returned | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-05/eval/fork-followup/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/fork-followup/manifest.json) |
| [Besu · 26.12-develop · affbd0b3](../../clients/besu_development.md) | Object returned | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-05/eval/fork-followup/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/fork-followup/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../clients/erigon_release.md) | Object returned | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-05/eval/fork-followup/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/fork-followup/manifest.json) |
| [Erigon · 3.10.0-dev · b7164237](../../clients/erigon_development.md) | Object returned | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-05/eval/fork-followup/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/fork-followup/manifest.json) |
| [Geth · 1.17.12-unstable · 91bc0a94](../../clients/go-ethereum_trace.md) | Object returned | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-05/eval/fork-followup/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/fork-followup/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | Object returned | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-05/eval/fork-followup/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/fork-followup/manifest.json) |
| [Nethermind · 2.4.0-preview · 7f868247](../../clients/nethermind_development.md) | Object returned | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-05/eval/fork-followup/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/fork-followup/manifest.json) |
| [Reth · 2.11.0 · b9abbcc1](../../clients/reth_release.md) | Object returned | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-05/eval/fork-followup/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/fork-followup/manifest.json) |
| [Reth · 2.11.0 · e8dbfd2f](../../clients/reth_development.md) | Object returned | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-05/eval/fork-followup/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/fork-followup/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "eth_getBlockByNumber",
  "params": [
    "0x34",
    true
  ]
}
```

**Besu · 26.12-develop · affbd0b3** (`besu/v26.12-develop-affbd0b/linux-x86_64/openjdk-java-25`)

- [H05](../../decisions/H05.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

**Besu · 26.11.3 · 88978bb4** (`besu/v26.11.3/linux-x86_64/openjdk-java-25`)

- [H05](../../decisions/H05.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

**Erigon · 3.10.0-dev · b7164237** (`3.10.0-dev-b7164237`)

- [H05](../../decisions/H05.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

**Erigon · 3.8.3 · 0c8ba465** (`3.8.3-0c8ba465`)

- [H05](../../decisions/H05.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

**Geth · 1.17.12-unstable · 91bc0a94** (`Geth/v1.17.12-unstable-91bc0a94-2026-12-04/linux-amd64/go1.26.1`)

- [H05](../../decisions/H05.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

**Nethermind · 2.4.0-preview · 7f868247** (`2.4.0-preview+7f868247`)

- [H05](../../decisions/H05.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

**Nethermind · 2.3.0 · 8b187c8c** (`2.3.0+8b187c8c`)

- [H05](../../decisions/H05.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

**Reth · 2.11.0 · e8dbfd2f** (`Reth Version: 2.11.0+e8dbfd2f`)

- [H05](../../decisions/H05.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

**Reth · 2.11.0 · b9abbcc1** (`Reth Version: 2.11.0+b9abbcc1`)

- [H05](../../decisions/H05.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

</details>
