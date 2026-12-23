# Before/many create revert

`trace_callMany` · amsterdam · [All reports](../../../README.md)

**What this checks:** Return one execution envelope per input call, in order. Failed frames have an error string; an exceptional halt carries result null. A REVERT frame keeps result {gasUsed, output}; a reverted CREATE has no address or code. Before Amsterdam no frame carries stateGasReservoir or stateGasUsed. Before Amsterdam no step carries stateGasCost or ex.stateUsed.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.12.1 · fd5c6b04](../../../clients/besu_release.md) | 1 records | ⚠️ Differs; ⚠️ result shape differs | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |
| [Besu · 26.12-develop · 7c0b3058](../../../clients/besu_development.md) | 1 records | ⚠️ Differs; ⚠️ result shape differs | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |
| [Erigon · 3.9.0 · f18cfaa3](../../../clients/erigon_release.md) | 1 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |
| [Erigon · 3.10.0-dev · 06e6448f](../../../clients/erigon_development.md) | 1 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |
| [Geth · 1.17.12-stable · d3ba1c85](../../../clients/go-ethereum_release.md) | 1 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |
| [Geth · 1.17.13-unstable · 9c1288ed](../../../clients/go-ethereum_trace.md) | 1 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../../clients/nethermind_release.md) | 1 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |
| [Nethermind · 2.4.0-preview · e891d126](../../../clients/nethermind_development.md) | 1 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |
| [Nimbus · 0.4.5 · 0ccd0218](../../../clients/nimbus-el_development.md) | 1 records | ⚠️ Differs | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../../clients/reth_release.md) | 1 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |
| [Reth · 2.12.1 · 9932dde7](../../../clients/reth_development.md) | 1 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |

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
          "data": "0x69600160005560006000fd600052600a60166000f000",
          "gas": "0xf4240"
        },
        [
          "trace",
          "vmTrace"
        ]
      ]
    ],
    "0x38"
  ]
}
```

**Besu · 26.12-develop · 7c0b3058** (`besu/v26.12-develop-7c0b305/linux-x86_64/openjdk-java-25`)

- [H09](../../../decisions/H09.md): A REVERT frame keeps result {gasUsed, output}; a reverted CREATE has no address or code. First at traceAddress [0]: error 'Reverted', result omitted.
- [H10](../../../decisions/H10.md): Before Amsterdam no frame carries stateGasReservoir or stateGasUsed. record 1: expected {'action': {'missing': ['stateGasReservoir']}, 'result': {'missing': ['stateGasUsed']}, 'subtraces': 0, 'traceAddress': [0], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0xbd770416a3345f91e4b34576cb804a576fa48eb1', 'gas': '0xdbd33', 'init': '0x600160005560006000fd', 'value': '0x0'}, 'error': 'Reverted', 'subtraces': 0, 'traceAddress': [0], 'type': 'create'}
- Result shape at `0/trace/1`: {'action': {'creationMethod': 'create', 'from': '0xbd770416a3345f91e4b34576cb804a576fa48eb1', 'gas': '0xdbd33', 'init': '0x600160005560006000fd', 'value': '0x0'}, 'error': 'Reverted', 'subtraces': 0, 'traceAddress': [0], 'type': 'create'} is not valid under any of the given schemas
- Result shape at `0/vmTrace`: {'code': '0x69600160005560006000fd600052600a60166000f000', 'ops': [{'cost': 3, 'ex': {'mem': None, 'push': ['0x600160005560006000fd'], 'store': None, 'used': 946715}, 'pc': 0, 'sub': None}, {'cost': 3, 'ex': {'mem': None, 'push': ['0x0'], 'store': None, 'used': 946712}, 'pc': 11, 'sub': None}, {'cos

**Besu · 26.12.1 · fd5c6b04** (`besu/v26.12.1/linux-x86_64/openjdk-java-25`)

- [H09](../../../decisions/H09.md): A REVERT frame keeps result {gasUsed, output}; a reverted CREATE has no address or code. First at traceAddress [0]: error 'Reverted', result omitted.
- [H10](../../../decisions/H10.md): Before Amsterdam no frame carries stateGasReservoir or stateGasUsed. record 1: expected {'action': {'missing': ['stateGasReservoir']}, 'result': {'missing': ['stateGasUsed']}, 'subtraces': 0, 'traceAddress': [0], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0xbd770416a3345f91e4b34576cb804a576fa48eb1', 'gas': '0xdbd33', 'init': '0x600160005560006000fd', 'value': '0x0'}, 'error': 'Reverted', 'subtraces': 0, 'traceAddress': [0], 'type': 'create'}
- Result shape at `0/trace/1`: {'action': {'creationMethod': 'create', 'from': '0xbd770416a3345f91e4b34576cb804a576fa48eb1', 'gas': '0xdbd33', 'init': '0x600160005560006000fd', 'value': '0x0'}, 'error': 'Reverted', 'subtraces': 0, 'traceAddress': [0], 'type': 'create'} is not valid under any of the given schemas
- Result shape at `0/vmTrace`: {'code': '0x69600160005560006000fd600052600a60166000f000', 'ops': [{'cost': 3, 'ex': {'mem': None, 'push': ['0x600160005560006000fd'], 'store': None, 'used': 946715}, 'pc': 0, 'sub': None}, {'cost': 3, 'ex': {'mem': None, 'push': ['0x0'], 'store': None, 'used': 946712}, 'pc': 11, 'sub': None}, {'cos

**Nimbus · 0.4.5 · 0ccd0218** (`Nimbus/v0.4.5-0ccd0218/linux-amd64/Nim-2.4.4`)

- [H21](../../../decisions/H21.md): Before Amsterdam no step carries stateGasCost or ex.stateUsed. expected 8 steps to check state members, got 7

</details>
