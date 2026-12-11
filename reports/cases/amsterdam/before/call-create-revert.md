# Before/call create revert

`trace_call` · amsterdam · [All reports](../../../README.md)

**What this checks:** Unrequested stateDiff is null. Output remains a byte string under every trace selection. Every creation names its creationMethod; a successful one uses address, code and gasUsed. Every operation names its op and has only the specified members; stack words and storage operands use minimal hex quantities at every depth. Failed frames have an error string; an exceptional halt carries result null. A REVERT frame keeps result {gasUsed, output}; a reverted CREATE has no address or code. Before Amsterdam no frame carries stateGasReservoir or stateGasUsed. Before Amsterdam no step carries stateGasCost or ex.stateUsed.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.11.3 · 88978bb4](../../../clients/besu_release.md) | 2 call frames; output `0x` | ⚠️ Differs; ⚠️ result shape differs | [Response](../../../../evidence/2026-12-10/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/amsterdam/manifest.json) |
| [Besu · 26.12-develop · af034515](../../../clients/besu_development.md) | 2 call frames; output `0x` | ⚠️ Differs; ⚠️ result shape differs | [Response](../../../../evidence/2026-12-10/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/amsterdam/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../../clients/erigon_release.md) | 2 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-10/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/amsterdam/manifest.json) |
| [Erigon · 3.10.0-dev · 6eb5bc7c](../../../clients/erigon_development.md) | 2 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-10/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/amsterdam/manifest.json) |
| [Geth · 1.17.12-unstable · a136837b](../../../clients/go-ethereum_trace.md) | 2 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-10/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/amsterdam/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../../clients/nethermind_release.md) | 2 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-10/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/amsterdam/manifest.json) |
| [Nethermind · 2.4.0-preview · 167b641f](../../../clients/nethermind_development.md) | 2 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-10/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/amsterdam/manifest.json) |
| [Nimbus · 0.4.5 · e2f4acfe](../../../clients/nimbus-el_development.md) | 2 call frames; output `0x` | ⚠️ Differs | [Response](../../../../evidence/2026-12-10/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/amsterdam/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../../clients/reth_release.md) | 2 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-10/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/amsterdam/manifest.json) |
| [Reth · 2.12.1 · 94cda3c9](../../../clients/reth_development.md) | 2 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-10/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/amsterdam/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "trace_call",
  "params": [
    {
      "data": "0x69600160005560006000fd600052600a60166000f000",
      "gas": "0xf4240"
    },
    [
      "trace",
      "vmTrace"
    ],
    "0x38"
  ]
}
```

**Besu · 26.12-develop · af034515** (`besu/v26.12-develop-af03451/linux-x86_64/openjdk-java-25`)

- [H21](../../../decisions/H21.md): Every operation names its op and has only the specified members; stack words and storage operands use minimal hex quantities at every depth. First at root pc 0: members ['cost', 'ex', 'pc', 'sub'] (14 in total).
- [H09](../../../decisions/H09.md): A REVERT frame keeps result {gasUsed, output}; a reverted CREATE has no address or code. First at traceAddress [0]: error 'Reverted', result omitted.
- [H10](../../../decisions/H10.md): Before Amsterdam no frame carries stateGasReservoir or stateGasUsed. record 1: expected {'action': {'missing': ['stateGasReservoir']}, 'result': {'missing': ['stateGasUsed']}, 'subtraces': 0, 'traceAddress': [0], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0xbd770416a3345f91e4b34576cb804a576fa48eb1', 'gas': '0xdbd33', 'init': '0x600160005560006000fd', 'value': '0x0'}, 'error': 'Reverted', 'subtraces': 0, 'traceAddress': [0], 'type': 'create'}
- Result shape at `trace/1`: {'action': {'creationMethod': 'create', 'from': '0xbd770416a3345f91e4b34576cb804a576fa48eb1', 'gas': '0xdbd33', 'init': '0x600160005560006000fd', 'value': '0x0'}, 'error': 'Reverted', 'subtraces': 0, 'traceAddress': [0], 'type': 'create'} is not valid under any of the given schemas
- Result shape at `vmTrace`: {'code': '0x69600160005560006000fd600052600a60166000f000', 'ops': [{'cost': 3, 'ex': {'mem': None, 'push': ['0x600160005560006000fd'], 'store': None, 'used': 946715}, 'pc': 0, 'sub': None}, {'cost': 3, 'ex': {'mem': None, 'push': ['0x0'], 'store': None, 'used': 946712}, 'pc': 11, 'sub': None}, {'cos

**Besu · 26.11.3 · 88978bb4** (`besu/v26.11.3/linux-x86_64/openjdk-java-25`)

- [H21](../../../decisions/H21.md): Every operation names its op and has only the specified members; stack words and storage operands use minimal hex quantities at every depth. First at root pc 0: members ['cost', 'ex', 'pc', 'sub'] (14 in total).
- [H09](../../../decisions/H09.md): A REVERT frame keeps result {gasUsed, output}; a reverted CREATE has no address or code. First at traceAddress [0]: error 'Reverted', result omitted.
- [H10](../../../decisions/H10.md): Before Amsterdam no frame carries stateGasReservoir or stateGasUsed. record 1: expected {'action': {'missing': ['stateGasReservoir']}, 'result': {'missing': ['stateGasUsed']}, 'subtraces': 0, 'traceAddress': [0], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0xbd770416a3345f91e4b34576cb804a576fa48eb1', 'gas': '0xdbd33', 'init': '0x600160005560006000fd', 'value': '0x0'}, 'error': 'Reverted', 'subtraces': 0, 'traceAddress': [0], 'type': 'create'}
- Result shape at `trace/1`: {'action': {'creationMethod': 'create', 'from': '0xbd770416a3345f91e4b34576cb804a576fa48eb1', 'gas': '0xdbd33', 'init': '0x600160005560006000fd', 'value': '0x0'}, 'error': 'Reverted', 'subtraces': 0, 'traceAddress': [0], 'type': 'create'} is not valid under any of the given schemas
- Result shape at `vmTrace`: {'code': '0x69600160005560006000fd600052600a60166000f000', 'ops': [{'cost': 3, 'ex': {'mem': None, 'push': ['0x600160005560006000fd'], 'store': None, 'used': 946715}, 'pc': 0, 'sub': None}, {'cost': 3, 'ex': {'mem': None, 'push': ['0x0'], 'store': None, 'used': 946712}, 'pc': 11, 'sub': None}, {'cos

**Nimbus · 0.4.5 · e2f4acfe** (`Nimbus/v0.4.5-e2f4acfe/linux-amd64/Nim-2.2.14`)

- [H21](../../../decisions/H21.md): Before Amsterdam no step carries stateGasCost or ex.stateUsed. expected 8 steps to check state members, got 7

</details>
