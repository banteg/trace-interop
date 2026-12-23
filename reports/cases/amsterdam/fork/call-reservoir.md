# Fork/call reservoir

`trace_call` · amsterdam · [All reports](../../../README.md)

**What this checks:** Unrequested stateDiff is null. Output remains a byte string under every trace selection. Every creation names its creationMethod; a successful one uses address, code and gasUsed. Every operation names its op and has only the specified members; stack words and storage operands use minimal hex quantities at every depth. With more gas than the transaction gas limit the frames report either the lifted execution budget with an empty reservoir or the capped budget with the excess as the reservoir, passed to the child in full. A state charge draws the reservoir before the execution balance, and each step reports the reservoir left. A step omits stateGasCost and ex.stateUsed when they are zero and reports them otherwise. At every VM depth, every pc lies inside the code, PUSH matches bytecode, each step deducts its cost and a call or creation also receives its child leftover or, entering no frame, includes the gas it forwarded, subtraces appear only on calls and creations, MLOAD mem is its loaded word, call mem is the output window or the copied return data, and RETURN/REVERT report no mem. Root VM bytecode equals the creation input.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.12.1 · fd5c6b04](../../../clients/besu_release.md) | 2 call frames; output `0x` | ⚠️ Differs; ⚠️ result shape differs | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |
| [Besu · 26.12-develop · 7c0b3058](../../../clients/besu_development.md) | 2 call frames; output `0x` | ⚠️ Differs; ⚠️ result shape differs | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |
| [Erigon · 3.9.0 · f18cfaa3](../../../clients/erigon_release.md) | 2 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |
| [Erigon · 3.10.0-dev · 06e6448f](../../../clients/erigon_development.md) | 2 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |
| [Geth · 1.17.12-stable · d3ba1c85](../../../clients/go-ethereum_release.md) | 2 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |
| [Geth · 1.17.13-unstable · 9c1288ed](../../../clients/go-ethereum_trace.md) | 2 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../../clients/nethermind_release.md) | 2 call frames; output `0x` | ⚠️ Differs | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |
| [Nethermind · 2.4.0-preview · e891d126](../../../clients/nethermind_development.md) | 2 call frames; output `0x` | ⚠️ Differs | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |
| [Nimbus · 0.4.5 · 0ccd0218](../../../clients/nimbus-el_development.md) | 2 call frames; output `0x` | ⚠️ Differs | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../../clients/reth_release.md) | 2 call frames; output `0x` | ⚠️ Differs | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |
| [Reth · 2.12.1 · 9932dde7](../../../clients/reth_development.md) | 2 call frames; output `0x` | ⚠️ Differs | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "trace_call",
  "params": [
    {
      "data": "0x6460206000f36000526005601b6000f000",
      "gas": "0x1c9c380"
    },
    [
      "trace",
      "vmTrace"
    ],
    "0x3c"
  ]
}
```

**Besu · 26.12-develop · 7c0b3058** (`besu/v26.12-develop-7c0b305/linux-x86_64/openjdk-java-25`)

- [H21](../../../decisions/H21.md): Every operation names its op and has only the specified members; stack words and storage operands use minimal hex quantities at every depth. First at root pc 0: members ['cost', 'ex', 'pc', 'sub'] (11 in total).
- [H10](../../../decisions/H10.md): With more gas than the transaction gas limit the frames report either the lifted execution budget with an empty reservoir or the capped budget with the excess as the reservoir, passed to the child in full. record 0: expected {'action': {'gas': '0x1c697ae', 'stateGasReservoir': '0x0'}, 'result': {'gasUsed': '0x2f06', 'stateGasUsed': '0x38c70'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x0000000000000000000000000000000000000000', 'gas': '0xffa15e', 'init': '0x6460206000f36000526005601b6000f000', 'value': '0x0'}, 'result': {'address': '0xbd770416a3345f91e4b34576cb804a576fa48eb1', 'code': '0x', 'gasUsed': '0x2f06'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}. The rest of the response follows this accounting: Lifted the execution gas limit, as eth_call may: no reservoir.
- [H20](../../../decisions/H20.md): A state charge draws the reservoir before the execution balance, and each step reports the reservoir left. pc 0 PUSH5: expected {'cost': 3, 'stateGasCost': 0, 'used': 29792171, 'stateUsed': 0}, got {'cost': 3, 'stateGasCost': 0, 'used': 16752987, 'stateUsed': 0}. The rest of the response follows this accounting: Lifted the execution gas limit, as eth_call may: no reservoir.
- [H21](../../../decisions/H21.md): A step omits stateGasCost and ex.stateUsed when they are zero and reports them otherwise. pc 15 CREATE: stateGasCost is omitted; expected 183600. The rest of the response follows this accounting: Lifted the execution gas limit, as eth_call may: no reservoir.
- Result shape at `vmTrace`: {'code': '0x6460206000f36000526005601b6000f000', 'ops': [{'cost': 3, 'ex': {'mem': None, 'push': ['0x60206000f3'], 'store': None, 'used': 16752987}, 'pc': 0, 'sub': None}, {'cost': 3, 'ex': {'mem': None, 'push': ['0x0'], 'store': None, 'used': 16752984}, 'pc': 6, 'sub': None}, {'cost': 6, 'ex': {'me

**Besu · 26.12.1 · fd5c6b04** (`besu/v26.12.1/linux-x86_64/openjdk-java-25`)

- [H21](../../../decisions/H21.md): Every operation names its op and has only the specified members; stack words and storage operands use minimal hex quantities at every depth. First at root pc 0: members ['cost', 'ex', 'pc', 'sub'] (11 in total).
- [H10](../../../decisions/H10.md): With more gas than the transaction gas limit the frames report either the lifted execution budget with an empty reservoir or the capped budget with the excess as the reservoir, passed to the child in full. record 0: expected {'action': {'gas': '0x1c697ae', 'stateGasReservoir': '0x0'}, 'result': {'gasUsed': '0x2f06', 'stateGasUsed': '0x38c70'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x0000000000000000000000000000000000000000', 'gas': '0xffa15e', 'init': '0x6460206000f36000526005601b6000f000', 'value': '0x0'}, 'result': {'address': '0xbd770416a3345f91e4b34576cb804a576fa48eb1', 'code': '0x', 'gasUsed': '0x2f06'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}. The rest of the response follows this accounting: Lifted the execution gas limit, as eth_call may: no reservoir.
- [H20](../../../decisions/H20.md): A state charge draws the reservoir before the execution balance, and each step reports the reservoir left. pc 0 PUSH5: expected {'cost': 3, 'stateGasCost': 0, 'used': 29792171, 'stateUsed': 0}, got {'cost': 3, 'stateGasCost': 0, 'used': 16752987, 'stateUsed': 0}. The rest of the response follows this accounting: Lifted the execution gas limit, as eth_call may: no reservoir.
- [H21](../../../decisions/H21.md): A step omits stateGasCost and ex.stateUsed when they are zero and reports them otherwise. pc 15 CREATE: stateGasCost is omitted; expected 183600. The rest of the response follows this accounting: Lifted the execution gas limit, as eth_call may: no reservoir.
- Result shape at `vmTrace`: {'code': '0x6460206000f36000526005601b6000f000', 'ops': [{'cost': 3, 'ex': {'mem': None, 'push': ['0x60206000f3'], 'store': None, 'used': 16752987}, 'pc': 0, 'sub': None}, {'cost': 3, 'ex': {'mem': None, 'push': ['0x0'], 'store': None, 'used': 16752984}, 'pc': 6, 'sub': None}, {'cost': 6, 'ex': {'me

**Nethermind · 2.4.0-preview · e891d126** (`2.4.0-preview+e891d126`)

- [H10](../../../decisions/H10.md): With more gas than the transaction gas limit the frames report either the lifted execution budget with an empty reservoir or the capped budget with the excess as the reservoir, passed to the child in full. record 0: expected {'action': {'gas': '0x1c697ae', 'stateGasReservoir': '0x0'}, 'result': {'gasUsed': '0x2f06', 'stateGasUsed': '0x38c70'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x0000000000000000000000000000000000000000', 'gas': '0xffa15e', 'init': '0x6460206000f36000526005601b6000f000', 'value': '0x0'}, 'result': {'address': '0xbd770416a3345f91e4b34576cb804a576fa48eb1', 'code': '0x', 'gasUsed': '0x2f06'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}. The rest of the response follows this accounting: Lifted the execution gas limit, as eth_call may: no reservoir.
- [H20](../../../decisions/H20.md): A state charge draws the reservoir before the execution balance, and each step reports the reservoir left. pc 0 PUSH5: expected {'cost': 3, 'stateGasCost': 0, 'used': 29792171, 'stateUsed': 0}, got {'cost': 3, 'stateGasCost': 0, 'used': 16752987, 'stateUsed': 0}. The rest of the response follows this accounting: Lifted the execution gas limit, as eth_call may: no reservoir.
- [H21](../../../decisions/H21.md): A step omits stateGasCost and ex.stateUsed when they are zero and reports them otherwise. pc 15 CREATE: stateGasCost is omitted; expected 183600. The rest of the response follows this accounting: Lifted the execution gas limit, as eth_call may: no reservoir.

**Nethermind · 2.3.0 · 8b187c8c** (`2.3.0+8b187c8c`)

- [H10](../../../decisions/H10.md): With more gas than the transaction gas limit the frames report either the lifted execution budget with an empty reservoir or the capped budget with the excess as the reservoir, passed to the child in full. record 0: expected {'action': {'gas': '0x1c697ae', 'stateGasReservoir': '0x0'}, 'result': {'gasUsed': '0x2f06', 'stateGasUsed': '0x38c70'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x0000000000000000000000000000000000000000', 'gas': '0xffa15e', 'init': '0x6460206000f36000526005601b6000f000', 'value': '0x0'}, 'result': {'address': '0xbd770416a3345f91e4b34576cb804a576fa48eb1', 'code': '0x', 'gasUsed': '0x2f06'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}. The rest of the response follows this accounting: Lifted the execution gas limit, as eth_call may: no reservoir.
- [H20](../../../decisions/H20.md): A state charge draws the reservoir before the execution balance, and each step reports the reservoir left. pc 0 PUSH5: expected {'cost': 3, 'stateGasCost': 0, 'used': 29792171, 'stateUsed': 0}, got {'cost': 3, 'stateGasCost': 0, 'used': 16752987, 'stateUsed': 0}. The rest of the response follows this accounting: Lifted the execution gas limit, as eth_call may: no reservoir.
- [H21](../../../decisions/H21.md): A step omits stateGasCost and ex.stateUsed when they are zero and reports them otherwise. pc 15 CREATE: stateGasCost is omitted; expected 183600. The rest of the response follows this accounting: Lifted the execution gas limit, as eth_call may: no reservoir.

**Nimbus · 0.4.5 · 0ccd0218** (`Nimbus/v0.4.5-0ccd0218/linux-amd64/Nim-2.4.4`)

- [H10](../../../decisions/H10.md): With more gas than the transaction gas limit the frames report either the lifted execution budget with an empty reservoir or the capped budget with the excess as the reservoir, passed to the child in full. record 0: expected {'action': {'gas': '0x1c697ae', 'stateGasReservoir': '0x0'}, 'result': {'gasUsed': '0x2f06', 'stateGasUsed': '0x38c70'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x0000000000000000000000000000000000000000', 'gas': '0xffa15e', 'init': '0x6460206000f36000526005601b6000f000', 'value': '0x0'}, 'result': {'address': '0xbd770416a3345f91e4b34576cb804a576fa48eb1', 'code': '0x', 'gasUsed': '0x2f06'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}. The rest of the response follows this accounting: Lifted the execution gas limit, as eth_call may: no reservoir.
- [H20](../../../decisions/H20.md): A state charge draws the reservoir before the execution balance, and each step reports the reservoir left. expected steps at pc [0, 6, 8, 9, 11, 13, 15, 16], got [0, 6, 8, 9, 11, 13, 15]. The rest of the response follows this accounting: Lifted the execution gas limit, as eth_call may: no reservoir.
- [H21](../../../decisions/H21.md): A step omits stateGasCost and ex.stateUsed when they are zero and reports them otherwise. expected 8 steps to check state members, got 7. The rest of the response follows this accounting: Lifted the execution gas limit, as eth_call may: no reservoir.

**Reth · 2.12.1 · 9932dde7** (`Reth Version: 2.12.1+9932dde7`)

- [H10](../../../decisions/H10.md): With more gas than the transaction gas limit the frames report either the lifted execution budget with an empty reservoir or the capped budget with the excess as the reservoir, passed to the child in full. record 0: expected {'action': {'gas': '0x1c697ae', 'stateGasReservoir': '0x0'}, 'result': {'gasUsed': '0x2f06', 'stateGasUsed': '0x38c70'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x0000000000000000000000000000000000000000', 'gas': '0x1c697ae', 'init': '0x6460206000f36000526005601b6000f000', 'value': '0x0'}, 'result': {'address': '0xbd770416a3345f91e4b34576cb804a576fa48eb1', 'code': '0x', 'gasUsed': '0x3bb76'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}. The rest of the response follows this accounting: Lifted the execution gas limit, as eth_call may: no reservoir.
- [H20](../../../decisions/H20.md): A state charge draws the reservoir before the execution balance, and each step reports the reservoir left. pc 15 CREATE: expected {'cost': 29146107, 'stateGasCost': 183600, 'used': 29547576, 'stateUsed': 0}, got {'cost': 12002, 'stateGasCost': 0, 'used': 29547576, 'stateUsed': 0}. The rest of the response follows this accounting: Lifted the execution gas limit, as eth_call may: no reservoir.
- [H21](../../../decisions/H21.md): A step omits stateGasCost and ex.stateUsed when they are zero and reports them otherwise. pc 15 CREATE: stateGasCost is omitted; expected 183600. The rest of the response follows this accounting: Lifted the execution gas limit, as eth_call may: no reservoir.

**Reth · 2.12.1 · 749867fe** (`Reth Version: 2.12.1+749867fe`)

- [H10](../../../decisions/H10.md): With more gas than the transaction gas limit the frames report either the lifted execution budget with an empty reservoir or the capped budget with the excess as the reservoir, passed to the child in full. record 0: expected {'action': {'gas': '0x1c697ae', 'stateGasReservoir': '0x0'}, 'result': {'gasUsed': '0x2f06', 'stateGasUsed': '0x38c70'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x0000000000000000000000000000000000000000', 'gas': '0x1c697ae', 'init': '0x6460206000f36000526005601b6000f000', 'value': '0x0'}, 'result': {'address': '0xbd770416a3345f91e4b34576cb804a576fa48eb1', 'code': '0x', 'gasUsed': '0x3bb76'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}. The rest of the response follows this accounting: Lifted the execution gas limit, as eth_call may: no reservoir.
- [H20](../../../decisions/H20.md): A state charge draws the reservoir before the execution balance, and each step reports the reservoir left. pc 15 CREATE: expected {'cost': 29146107, 'stateGasCost': 183600, 'used': 29547576, 'stateUsed': 0}, got {'cost': 12002, 'stateGasCost': 0, 'used': 29547576, 'stateUsed': 0}. The rest of the response follows this accounting: Lifted the execution gas limit, as eth_call may: no reservoir.
- [H21](../../../decisions/H21.md): A step omits stateGasCost and ex.stateUsed when they are zero and reports them otherwise. pc 15 CREATE: stateGasCost is omitted; expected 183600. The rest of the response follows this accounting: Lifted the execution gas limit, as eth_call may: no reservoir.

</details>
