# Transaction tree

`trace_transaction` · a · [All reports](../../README.md)

**What this checks:** Mined traces follow the same frame policy as simulations: omit the calltree’s nested zero-value identity call. Failed frames have an error string; an exceptional halt carries result null. A REVERT frame keeps result {gasUsed, output}; a reverted CREATE has no address or code. Reward and SELFDESTRUCT records carry result null. Trace roots preserve the frozen transaction inventory and recovered senders in canonical order. Retain supporting reference evidence.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.10.1 · 7c15a1dd](../../clients/anvil_release.md) | 9 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/recapture/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/recapture/a/manifest.json) |
| [Anvil · 1.10.2-nightly · ebcdcce9](../../clients/anvil_development.md) | 9 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/recapture/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/recapture/a/manifest.json) |
| [Besu · 26.11.3 · 88978bb4](../../clients/besu_release.md) | 9 records | ⚠️ Differs; ⚠️ result shape differs | [Response](../../../evidence/2026-12-11/recapture/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/recapture/a/manifest.json) |
| [Besu · 26.12-develop · af034515](../../clients/besu_development.md) | 9 records | ⚠️ Differs; ⚠️ result shape differs | [Response](../../../evidence/2026-12-11/recapture/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/recapture/a/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../clients/erigon_release.md) | 9 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/recapture/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/recapture/a/manifest.json) |
| [Erigon · 3.10.0-dev · 6eb5bc7c](../../clients/erigon_development.md) | 9 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/recapture/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/recapture/a/manifest.json) |
| [Geth · 1.17.12-unstable · a136837b](../../clients/go-ethereum_trace.md) | 9 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/recapture/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/recapture/a/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | 9 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/recapture/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/recapture/a/manifest.json) |
| [Nethermind · 2.4.0-preview · 167b641f](../../clients/nethermind_development.md) | 9 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/recapture/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/recapture/a/manifest.json) |
| [Nimbus · 0.4.5 · e2f4acfe](../../clients/nimbus-el_development.md) | 9 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/recapture/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/recapture/a/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | 9 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/recapture/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/recapture/a/manifest.json) |
| [Reth · 2.12.1 · 94cda3c9](../../clients/reth_development.md) | 9 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/recapture/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/recapture/a/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "trace_transaction",
  "params": [
    "0x55d219e322321525fb6d15c388d730e0f6d0ae119e68163ffcea6d3ee50fa738"
  ]
}
```

**Anvil · 1.10.2-nightly · ebcdcce9** (`anvil Version: 1.10.2-nightly+ebcdcce9`)

- [H23](../../decisions/H23.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

**Anvil · 1.10.1 · 7c15a1dd** (`anvil Version: 1.10.1+7c15a1dd`)

- [H23](../../decisions/H23.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

**Besu · 26.12-develop · af034515** (`besu/v26.12-develop-af03451/linux-x86_64/openjdk-java-25`)

- [H09](../../decisions/H09.md): A REVERT frame keeps result {gasUsed, output}; a reverted CREATE has no address or code. First at traceAddress [1]: error 'Reverted', result omitted.
- [H23](../../decisions/H23.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.
- Result shape at `/`: [{'action': {'callType': 'call', 'from': '0x7435ed30a8b4aeb0877cef0c6e8cffe834eb865f', 'gas': '0x8d5b8', 'input': '0x', 'to': '0x9dcd17433742f4c0ca53122ab541d0ba67fc27d0', 'value': '0x0'}, 'blockHash': '0xf5de2a84c954882baa45ac90c79baa2a966ddf7d8ea14d8a87e1e17c449d123e', 'blockNumber': 2, 'result':

**Besu · 26.11.3 · 88978bb4** (`besu/v26.11.3/linux-x86_64/openjdk-java-25`)

- [H09](../../decisions/H09.md): A REVERT frame keeps result {gasUsed, output}; a reverted CREATE has no address or code. First at traceAddress [1]: error 'Reverted', result omitted.
- [H23](../../decisions/H23.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.
- Result shape at `/`: [{'action': {'callType': 'call', 'from': '0x7435ed30a8b4aeb0877cef0c6e8cffe834eb865f', 'gas': '0x8d5b8', 'input': '0x', 'to': '0x9dcd17433742f4c0ca53122ab541d0ba67fc27d0', 'value': '0x0'}, 'blockHash': '0xf5de2a84c954882baa45ac90c79baa2a966ddf7d8ea14d8a87e1e17c449d123e', 'blockNumber': 2, 'result':

**Erigon · 3.10.0-dev · 6eb5bc7c** (`3.10.0-dev-6eb5bc7c`)

- [H23](../../decisions/H23.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

**Erigon · 3.8.3 · 0c8ba465** (`3.8.3-0c8ba465`)

- [H23](../../decisions/H23.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

**Geth · 1.17.12-unstable · a136837b** (`Geth/v1.17.12-unstable-a136837b-2026-12-10/linux-amd64/go1.26.1`)

- [H23](../../decisions/H23.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

**Nethermind · 2.4.0-preview · 167b641f** (`2.4.0-preview+167b641f`)

- [H23](../../decisions/H23.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

**Nethermind · 2.3.0 · 8b187c8c** (`2.3.0+8b187c8c`)

- [H23](../../decisions/H23.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

**Nimbus · 0.4.5 · e2f4acfe** (`Nimbus/v0.4.5-e2f4acfe/linux-amd64/Nim-2.2.14`)

- [H23](../../decisions/H23.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

**Reth · 2.12.1 · 94cda3c9** (`Reth Version: 2.12.1+94cda3c9`)

- [H23](../../decisions/H23.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

**Reth · 2.12.1 · 749867fe** (`Reth Version: 2.12.1+749867fe`)

- [H23](../../decisions/H23.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

</details>
