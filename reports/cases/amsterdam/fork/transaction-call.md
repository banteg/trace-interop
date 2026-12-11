# Fork/transaction call

`trace_transaction` · amsterdam · [All reports](../../../README.md)

**What this checks:** Failed frames have an error string; an exceptional halt carries result null. A mined call’s root frame enters with the transaction gas less the intrinsic gas of EIP-2780 and an empty state reservoir. Trace roots preserve the frozen transaction inventory and recovered senders in canonical order.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.11.3 · 88978bb4](../../../clients/besu_release.md) | 1 records | ⚠️ Differs; ⚠️ result shape differs | [Response](../../../../evidence/2026-12-10/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/amsterdam/manifest.json) |
| [Besu · 26.12-develop · af034515](../../../clients/besu_development.md) | 1 records | ⚠️ Differs; ⚠️ result shape differs | [Response](../../../../evidence/2026-12-10/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/amsterdam/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../../clients/erigon_release.md) | 1 records | ⚠️ Differs | [Response](../../../../evidence/2026-12-10/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/amsterdam/manifest.json) |
| [Erigon · 3.10.0-dev · 6eb5bc7c](../../../clients/erigon_development.md) | 1 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-10/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/amsterdam/manifest.json) |
| [Geth · 1.17.12-unstable · a136837b](../../../clients/go-ethereum_trace.md) | 1 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-10/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/amsterdam/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../../clients/nethermind_release.md) | 1 records | ⚠️ Differs | [Response](../../../../evidence/2026-12-10/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/amsterdam/manifest.json) |
| [Nethermind · 2.4.0-preview · 167b641f](../../../clients/nethermind_development.md) | 1 records | ⚠️ Differs | [Response](../../../../evidence/2026-12-10/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/amsterdam/manifest.json) |
| [Nimbus · 0.4.5 · e2f4acfe](../../../clients/nimbus-el_development.md) | 1 records | ⚠️ Differs | [Response](../../../../evidence/2026-12-10/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/amsterdam/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../../clients/reth_release.md) | 1 records | ⚠️ Differs | [Response](../../../../evidence/2026-12-10/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/amsterdam/manifest.json) |
| [Reth · 2.12.1 · 94cda3c9](../../../clients/reth_development.md) | 1 records | ⚠️ Differs | [Response](../../../../evidence/2026-12-10/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/amsterdam/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "trace_transaction",
  "params": [
    "0x9117624aeba24b35fec724154870d2ebf04b6a06ce0cf1f8905875039a2b69d8"
  ]
}
```

**Besu · 26.12-develop · af034515** (`besu/v26.12-develop-af03451/linux-x86_64/openjdk-java-25`)

- [H09](../../../decisions/H09.md): Failed frames have an error string; an exceptional halt carries result null. First at traceAddress []: error 'Out of gas', result omitted.
- [H10](../../../decisions/H10.md): A mined call’s root frame enters with the transaction gas less the intrinsic gas of EIP-2780 and an empty state reservoir. Expected {'action': {'gas': '0x133d8', 'stateGasReservoir': '0x0'}}; got {'action': {'callType': 'call', 'from': '0x7435ed30a8b4aeb0877cef0c6e8cffe834eb865f', 'gas': '0x133d8', 'input': '0x9736938dfb9724ff656d6974', 'to': '0x7dcd17433742f4c0ca53122ab541d0ba67fc27df', 'value': '0x2'}, 'blockHash': '0x02c0947b32708a79fc87079eeaf420742175d4097d234e39b8380bccc24d53be', 'blockNumber': 58, 'error': 'Out of gas', 'subtraces': 0, 'traceAddress': [], 'transactionHash': '0x9117624aeba24b35fec724154870d2ebf04b6a06ce0cf1f8905875039a2b69d8', 'transactionPosition': 0, 'type': 'call'}
- Result shape at `/`: [{'action': {'callType': 'call', 'from': '0x7435ed30a8b4aeb0877cef0c6e8cffe834eb865f', 'gas': '0x133d8', 'input': '0x9736938dfb9724ff656d6974', 'to': '0x7dcd17433742f4c0ca53122ab541d0ba67fc27df', 'value': '0x2'}, 'blockHash': '0x02c0947b32708a79fc87079eeaf420742175d4097d234e39b8380bccc24d53be', 'blo

**Besu · 26.11.3 · 88978bb4** (`besu/v26.11.3/linux-x86_64/openjdk-java-25`)

- [H09](../../../decisions/H09.md): Failed frames have an error string; an exceptional halt carries result null. First at traceAddress []: error 'Out of gas', result omitted.
- [H10](../../../decisions/H10.md): A mined call’s root frame enters with the transaction gas less the intrinsic gas of EIP-2780 and an empty state reservoir. Expected {'action': {'gas': '0x133d8', 'stateGasReservoir': '0x0'}}; got {'action': {'callType': 'call', 'from': '0x7435ed30a8b4aeb0877cef0c6e8cffe834eb865f', 'gas': '0x133d8', 'input': '0x9736938dfb9724ff656d6974', 'to': '0x7dcd17433742f4c0ca53122ab541d0ba67fc27df', 'value': '0x2'}, 'blockHash': '0x02c0947b32708a79fc87079eeaf420742175d4097d234e39b8380bccc24d53be', 'blockNumber': 58, 'error': 'Out of gas', 'subtraces': 0, 'traceAddress': [], 'transactionHash': '0x9117624aeba24b35fec724154870d2ebf04b6a06ce0cf1f8905875039a2b69d8', 'transactionPosition': 0, 'type': 'call'}
- Result shape at `/`: [{'action': {'callType': 'call', 'from': '0x7435ed30a8b4aeb0877cef0c6e8cffe834eb865f', 'gas': '0x133d8', 'input': '0x9736938dfb9724ff656d6974', 'to': '0x7dcd17433742f4c0ca53122ab541d0ba67fc27df', 'value': '0x2'}, 'blockHash': '0x02c0947b32708a79fc87079eeaf420742175d4097d234e39b8380bccc24d53be', 'blo

**Erigon · 3.8.3 · 0c8ba465** (`3.8.3-0c8ba465`)

- [H10](../../../decisions/H10.md): A mined call’s root frame enters with the transaction gas less the intrinsic gas of EIP-2780 and an empty state reservoir. Expected {'action': {'gas': '0x133d8', 'stateGasReservoir': '0x0'}}; got {'action': {'callType': 'call', 'from': '0x7435ed30a8b4aeb0877cef0c6e8cffe834eb865f', 'gas': '0x133d8', 'input': '0x9736938dfb9724ff656d6974', 'to': '0x7dcd17433742f4c0ca53122ab541d0ba67fc27df', 'value': '0x2'}, 'blockHash': '0x02c0947b32708a79fc87079eeaf420742175d4097d234e39b8380bccc24d53be', 'blockNumber': 58, 'error': 'Out of gas', 'result': None, 'subtraces': 0, 'traceAddress': [], 'transactionHash': '0x9117624aeba24b35fec724154870d2ebf04b6a06ce0cf1f8905875039a2b69d8', 'transactionPosition': 0, 'type': 'call'}

**Nethermind · 2.4.0-preview · 167b641f** (`2.4.0-preview+167b641f`)

- [H10](../../../decisions/H10.md): A mined call’s root frame enters with the transaction gas less the intrinsic gas of EIP-2780 and an empty state reservoir. Expected {'action': {'gas': '0x133d8', 'stateGasReservoir': '0x0'}}; got {'action': {'callType': 'call', 'from': '0x7435ed30a8b4aeb0877cef0c6e8cffe834eb865f', 'gas': '0x133d8', 'input': '0x9736938dfb9724ff656d6974', 'to': '0x7dcd17433742f4c0ca53122ab541d0ba67fc27df', 'value': '0x2'}, 'blockHash': '0x02c0947b32708a79fc87079eeaf420742175d4097d234e39b8380bccc24d53be', 'blockNumber': 58, 'error': 'Out of gas', 'result': None, 'subtraces': 0, 'traceAddress': [], 'transactionHash': '0x9117624aeba24b35fec724154870d2ebf04b6a06ce0cf1f8905875039a2b69d8', 'transactionPosition': 0, 'type': 'call'}

**Nethermind · 2.3.0 · 8b187c8c** (`2.3.0+8b187c8c`)

- [H10](../../../decisions/H10.md): A mined call’s root frame enters with the transaction gas less the intrinsic gas of EIP-2780 and an empty state reservoir. Expected {'action': {'gas': '0x133d8', 'stateGasReservoir': '0x0'}}; got {'action': {'callType': 'call', 'from': '0x7435ed30a8b4aeb0877cef0c6e8cffe834eb865f', 'gas': '0x133d8', 'input': '0x9736938dfb9724ff656d6974', 'to': '0x7dcd17433742f4c0ca53122ab541d0ba67fc27df', 'value': '0x2'}, 'blockHash': '0x02c0947b32708a79fc87079eeaf420742175d4097d234e39b8380bccc24d53be', 'blockNumber': 58, 'error': 'Out of gas', 'result': None, 'subtraces': 0, 'traceAddress': [], 'transactionHash': '0x9117624aeba24b35fec724154870d2ebf04b6a06ce0cf1f8905875039a2b69d8', 'transactionPosition': 0, 'type': 'call'}

**Nimbus · 0.4.5 · e2f4acfe** (`Nimbus/v0.4.5-e2f4acfe/linux-amd64/Nim-2.2.14`)

- [H10](../../../decisions/H10.md): A mined call’s root frame enters with the transaction gas less the intrinsic gas of EIP-2780 and an empty state reservoir. Expected {'action': {'gas': '0x133d8', 'stateGasReservoir': '0x0'}}; got {'action': {'callType': 'call', 'from': '0x7435ed30a8b4aeb0877cef0c6e8cffe834eb865f', 'gas': '0x133d8', 'input': '0x9736938dfb9724ff656d6974', 'to': '0x7dcd17433742f4c0ca53122ab541d0ba67fc27df', 'value': '0x2'}, 'blockHash': '0x02c0947b32708a79fc87079eeaf420742175d4097d234e39b8380bccc24d53be', 'blockNumber': 58, 'error': 'Out of gas', 'result': None, 'subtraces': 0, 'traceAddress': [], 'transactionHash': '0x9117624aeba24b35fec724154870d2ebf04b6a06ce0cf1f8905875039a2b69d8', 'transactionPosition': 0, 'type': 'call'}

**Reth · 2.12.1 · 94cda3c9** (`Reth Version: 2.12.1+94cda3c9`)

- [H10](../../../decisions/H10.md): A mined call’s root frame enters with the transaction gas less the intrinsic gas of EIP-2780 and an empty state reservoir. Expected {'action': {'gas': '0x133d8', 'stateGasReservoir': '0x0'}}; got {'action': {'callType': 'call', 'from': '0x7435ed30a8b4aeb0877cef0c6e8cffe834eb865f', 'gas': '0x133d8', 'input': '0x9736938dfb9724ff656d6974', 'to': '0x7dcd17433742f4c0ca53122ab541d0ba67fc27df', 'value': '0x2'}, 'blockHash': '0x02c0947b32708a79fc87079eeaf420742175d4097d234e39b8380bccc24d53be', 'blockNumber': 58, 'error': 'Out of gas', 'result': None, 'subtraces': 0, 'traceAddress': [], 'transactionHash': '0x9117624aeba24b35fec724154870d2ebf04b6a06ce0cf1f8905875039a2b69d8', 'transactionPosition': 0, 'type': 'call'}

**Reth · 2.12.1 · 749867fe** (`Reth Version: 2.12.1+749867fe`)

- [H10](../../../decisions/H10.md): A mined call’s root frame enters with the transaction gas less the intrinsic gas of EIP-2780 and an empty state reservoir. Expected {'action': {'gas': '0x133d8', 'stateGasReservoir': '0x0'}}; got {'action': {'callType': 'call', 'from': '0x7435ed30a8b4aeb0877cef0c6e8cffe834eb865f', 'gas': '0x133d8', 'input': '0x9736938dfb9724ff656d6974', 'to': '0x7dcd17433742f4c0ca53122ab541d0ba67fc27df', 'value': '0x2'}, 'blockHash': '0x02c0947b32708a79fc87079eeaf420742175d4097d234e39b8380bccc24d53be', 'blockNumber': 58, 'error': 'Out of gas', 'result': None, 'subtraces': 0, 'traceAddress': [], 'transactionHash': '0x9117624aeba24b35fec724154870d2ebf04b6a06ce0cf1f8905875039a2b69d8', 'transactionPosition': 0, 'type': 'call'}

</details>
