# Fork/many create revert

`trace_callMany` · amsterdam · [All reports](../../../README.md)

**What this checks:** Return one execution envelope per input call, in order. Failed frames have an error string; an exceptional halt carries result null. A REVERT frame keeps result {gasUsed, output}; a reverted CREATE has no address or code. From Amsterdam every frame of a child creation that writes a slot and reverts reports the execution gas and the state reservoir at entry, and the execution gas and the signed state gas it used; a reverted frame used no state gas. Each step reports its execution cost, its signed state gas cost, and the execution balance and state reservoir after it; a state charge with an empty reservoir comes out of the execution balance. A step omits stateGasCost and ex.stateUsed when they are zero and reports them otherwise. At every VM depth, every pc lies inside the code, PUSH matches bytecode, each step deducts its cost and a call or creation also receives its child leftover or, entering no frame, includes the gas it forwarded, subtraces appear only on calls and creations, MLOAD mem is its loaded word, call mem is the output window or the copied return data, and RETURN/REVERT report no mem. Root VM bytecode equals the creation input.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.11.3 · 88978bb4](../../../clients/besu_release.md) | 1 records | ⚠️ Differs; ⚠️ result shape differs | [Response](../../../../evidence/2026-12-10/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/amsterdam/manifest.json) |
| [Besu · 26.12-develop · af034515](../../../clients/besu_development.md) | 1 records | ⚠️ Differs; ⚠️ result shape differs | [Response](../../../../evidence/2026-12-10/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/amsterdam/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../../clients/erigon_release.md) | 1 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-10/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/amsterdam/manifest.json) |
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
    "0x3c"
  ]
}
```

**Besu · 26.12-develop · af034515** (`besu/v26.12-develop-af03451/linux-x86_64/openjdk-java-25`)

- [H09](../../../decisions/H09.md): A REVERT frame keeps result {gasUsed, output}; a reverted CREATE has no address or code. First at traceAddress [0]: error 'Reverted', result null.
- [H10](../../../decisions/H10.md): From Amsterdam every frame of a child creation that writes a slot and reverts reports the execution gas and the state reservoir at entry, and the execution gas and the signed state gas it used; a reverted frame used no state gas. record 0: expected {'action': {'gas': '0xc1636', 'stateGasReservoir': '0x0'}, 'result': {'gasUsed': '0x5e47', 'stateGasUsed': '0x0'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x0000000000000000000000000000000000000000', 'gas': '0xc1636', 'init': '0x69600160005560006000fd600052600a60166000f000', 'value': '0x0'}, 'result': {'address': '0xbd770416a3345f91e4b34576cb804a576fa48eb1', 'code': '0x', 'gasUsed': '0x5e47'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}
- [H20](../../../decisions/H20.md): Each step reports its execution cost, its signed state gas cost, and the execution balance and state reservoir after it; a state charge with an empty reservoir comes out of the execution balance. pc 20 CREATE: expected {'cost': 599177, 'stateGasCost': 183600, 'used': 767983, 'stateUsed': 0}, got {'cost': 599177, 'stateGasCost': 0, 'used': 767983, 'stateUsed': 0}
- [H21](../../../decisions/H21.md): A step omits stateGasCost and ex.stateUsed when they are zero and reports them otherwise. pc 20 CREATE: stateGasCost is omitted; expected 183600
- [H20](../../../decisions/H20.md): At every VM depth, every pc lies inside the code, PUSH matches bytecode, each step deducts its cost and a call or creation also receives its child leftover or, entering no frame, includes the gas it forwarded, subtraces appear only on calls and creations, MLOAD mem is its loaded word, call mem is the output window or the copied return data, and RETURN/REVERT report no mem. operation 6 post-step gas does not deduct its cost and return the child leftover; subtrace 6: operation 3 post-step gas does not deduct this operation cost
- Result shape at `0/trace/1`: {'action': {'creationMethod': 'create', 'from': '0xbd770416a3345f91e4b34576cb804a576fa48eb1', 'gas': '0xbb7a3', 'init': '0x600160005560006000fd', 'value': '0x0'}, 'error': 'Reverted', 'subtraces': 0, 'traceAddress': [0], 'type': 'create'} is not valid under any of the given schemas
- Result shape at `0/vmTrace`: {'code': '0x69600160005560006000fd600052600a60166000f000', 'ops': [{'cost': 3, 'ex': {'mem': None, 'push': ['0x600160005560006000fd'], 'store': None, 'used': 792115}, 'pc': 0, 'sub': None}, {'cost': 3, 'ex': {'mem': None, 'push': ['0x0'], 'store': None, 'used': 792112}, 'pc': 11, 'sub': None}, {'cos

**Besu · 26.11.3 · 88978bb4** (`besu/v26.11.3/linux-x86_64/openjdk-java-25`)

- [H09](../../../decisions/H09.md): A REVERT frame keeps result {gasUsed, output}; a reverted CREATE has no address or code. First at traceAddress [0]: error 'Reverted', result null.
- [H10](../../../decisions/H10.md): From Amsterdam every frame of a child creation that writes a slot and reverts reports the execution gas and the state reservoir at entry, and the execution gas and the signed state gas it used; a reverted frame used no state gas. record 0: expected {'action': {'gas': '0xc1636', 'stateGasReservoir': '0x0'}, 'result': {'gasUsed': '0x5e47', 'stateGasUsed': '0x0'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x0000000000000000000000000000000000000000', 'gas': '0xc1636', 'init': '0x69600160005560006000fd600052600a60166000f000', 'value': '0x0'}, 'result': {'address': '0xbd770416a3345f91e4b34576cb804a576fa48eb1', 'code': '0x', 'gasUsed': '0x5e47'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}
- [H20](../../../decisions/H20.md): Each step reports its execution cost, its signed state gas cost, and the execution balance and state reservoir after it; a state charge with an empty reservoir comes out of the execution balance. pc 20 CREATE: expected {'cost': 599177, 'stateGasCost': 183600, 'used': 767983, 'stateUsed': 0}, got {'cost': 599177, 'stateGasCost': 0, 'used': 767983, 'stateUsed': 0}
- [H21](../../../decisions/H21.md): A step omits stateGasCost and ex.stateUsed when they are zero and reports them otherwise. pc 20 CREATE: stateGasCost is omitted; expected 183600
- [H20](../../../decisions/H20.md): At every VM depth, every pc lies inside the code, PUSH matches bytecode, each step deducts its cost and a call or creation also receives its child leftover or, entering no frame, includes the gas it forwarded, subtraces appear only on calls and creations, MLOAD mem is its loaded word, call mem is the output window or the copied return data, and RETURN/REVERT report no mem. operation 6 post-step gas does not deduct its cost and return the child leftover; subtrace 6: operation 3 post-step gas does not deduct this operation cost
- Result shape at `0/trace/1`: {'action': {'creationMethod': 'create', 'from': '0xbd770416a3345f91e4b34576cb804a576fa48eb1', 'gas': '0xbb7a3', 'init': '0x600160005560006000fd', 'value': '0x0'}, 'error': 'Reverted', 'subtraces': 0, 'traceAddress': [0], 'type': 'create'} is not valid under any of the given schemas
- Result shape at `0/vmTrace`: {'code': '0x69600160005560006000fd600052600a60166000f000', 'ops': [{'cost': 3, 'ex': {'mem': None, 'push': ['0x600160005560006000fd'], 'store': None, 'used': 792115}, 'pc': 0, 'sub': None}, {'cost': 3, 'ex': {'mem': None, 'push': ['0x0'], 'store': None, 'used': 792112}, 'pc': 11, 'sub': None}, {'cos

**Nethermind · 2.4.0-preview · 167b641f** (`2.4.0-preview+167b641f`)

- [H10](../../../decisions/H10.md): From Amsterdam every frame of a child creation that writes a slot and reverts reports the execution gas and the state reservoir at entry, and the execution gas and the signed state gas it used; a reverted frame used no state gas. record 0: expected {'action': {'gas': '0xc1636', 'stateGasReservoir': '0x0'}, 'result': {'gasUsed': '0x5e47', 'stateGasUsed': '0x0'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x0000000000000000000000000000000000000000', 'gas': '0xc1636', 'init': '0x69600160005560006000fd600052600a60166000f000', 'value': '0x0'}, 'result': {'address': '0xbd770416a3345f91e4b34576cb804a576fa48eb1', 'code': '0x', 'gasUsed': '0x5e47'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}
- [H20](../../../decisions/H20.md): Each step reports its execution cost, its signed state gas cost, and the execution balance and state reservoir after it; a state charge with an empty reservoir comes out of the execution balance. pc 20 CREATE: expected {'cost': 599177, 'stateGasCost': 183600, 'used': 767983, 'stateUsed': 0}, got {'cost': 782777, 'stateGasCost': 0, 'used': 767983, 'stateUsed': 0}
- [H21](../../../decisions/H21.md): A step omits stateGasCost and ex.stateUsed when they are zero and reports them otherwise. pc 20 CREATE: stateGasCost is omitted; expected 183600
- [H20](../../../decisions/H20.md): At every VM depth, every pc lies inside the code, PUSH matches bytecode, each step deducts its cost and a call or creation also receives its child leftover or, entering no frame, includes the gas it forwarded, subtraces appear only on calls and creations, MLOAD mem is its loaded word, call mem is the output window or the copied return data, and RETURN/REVERT report no mem. operation 6 post-step gas does not deduct its cost and return the child leftover

**Nethermind · 2.3.0 · 8b187c8c** (`2.3.0+8b187c8c`)

- [H10](../../../decisions/H10.md): From Amsterdam every frame of a child creation that writes a slot and reverts reports the execution gas and the state reservoir at entry, and the execution gas and the signed state gas it used; a reverted frame used no state gas. record 0: expected {'action': {'gas': '0xc1636', 'stateGasReservoir': '0x0'}, 'result': {'gasUsed': '0x5e47', 'stateGasUsed': '0x0'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x0000000000000000000000000000000000000000', 'gas': '0xc1636', 'init': '0x69600160005560006000fd600052600a60166000f000', 'value': '0x0'}, 'result': {'address': '0xbd770416a3345f91e4b34576cb804a576fa48eb1', 'code': '0x', 'gasUsed': '0x5e47'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}
- [H20](../../../decisions/H20.md): Each step reports its execution cost, its signed state gas cost, and the execution balance and state reservoir after it; a state charge with an empty reservoir comes out of the execution balance. pc 20 CREATE: expected {'cost': 599177, 'stateGasCost': 183600, 'used': 767983, 'stateUsed': 0}, got {'cost': 782777, 'stateGasCost': 0, 'used': 767983, 'stateUsed': 0}
- [H21](../../../decisions/H21.md): A step omits stateGasCost and ex.stateUsed when they are zero and reports them otherwise. pc 20 CREATE: stateGasCost is omitted; expected 183600
- [H20](../../../decisions/H20.md): At every VM depth, every pc lies inside the code, PUSH matches bytecode, each step deducts its cost and a call or creation also receives its child leftover or, entering no frame, includes the gas it forwarded, subtraces appear only on calls and creations, MLOAD mem is its loaded word, call mem is the output window or the copied return data, and RETURN/REVERT report no mem. operation 6 post-step gas does not deduct its cost and return the child leftover

**Nimbus · 0.4.5 · e2f4acfe** (`Nimbus/v0.4.5-e2f4acfe/linux-amd64/Nim-2.2.14`)

- [H10](../../../decisions/H10.md): From Amsterdam every frame of a child creation that writes a slot and reverts reports the execution gas and the state reservoir at entry, and the execution gas and the signed state gas it used; a reverted frame used no state gas. record 0: expected {'action': {'gas': '0xc1636', 'stateGasReservoir': '0x0'}, 'result': {'gasUsed': '0x5e47', 'stateGasUsed': '0x0'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x0000000000000000000000000000000000000000', 'gas': '0xee366', 'init': '0x69600160005560006000fd600052600a60166000f000', 'value': '0x0'}, 'result': {'address': '0xbd770416a3345f91e4b34576cb804a576fa48eb1', 'code': '0x', 'gasUsed': '0x32b77'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}
- [H20](../../../decisions/H20.md): Each step reports its execution cost, its signed state gas cost, and the execution balance and state reservoir after it; a state charge with an empty reservoir comes out of the execution balance. expected steps at pc [0, 11, 13, 14, 16, 18, 20, 21], got [0, 11, 13, 14, 16, 18, 20]
- [H21](../../../decisions/H21.md): A step omits stateGasCost and ex.stateUsed when they are zero and reports them otherwise. expected 8 steps to check state members, got 7
- [H20](../../../decisions/H20.md): At every VM depth, every pc lies inside the code, PUSH matches bytecode, each step deducts its cost and a call or creation also receives its child leftover or, entering no frame, includes the gas it forwarded, subtraces appear only on calls and creations, MLOAD mem is its loaded word, call mem is the output window or the copied return data, and RETURN/REVERT report no mem. operation 6 post-step gas does not deduct its cost and return the child leftover; subtrace 6: operation 2 post-step gas does not deduct this operation cost

**Reth · 2.12.1 · 94cda3c9** (`Reth Version: 2.12.1+94cda3c9`)

- [H10](../../../decisions/H10.md): From Amsterdam every frame of a child creation that writes a slot and reverts reports the execution gas and the state reservoir at entry, and the execution gas and the signed state gas it used; a reverted frame used no state gas. record 0: expected {'action': {'gas': '0xc1636', 'stateGasReservoir': '0x0'}, 'result': {'gasUsed': '0x5e47', 'stateGasUsed': '0x0'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x0000000000000000000000000000000000000000', 'gas': '0xc1636', 'init': '0x69600160005560006000fd600052600a60166000f000', 'value': '0x0'}, 'result': {'address': '0xbd770416a3345f91e4b34576cb804a576fa48eb1', 'code': '0x', 'gasUsed': '0x5e47'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}
- [H20](../../../decisions/H20.md): Each step reports its execution cost, its signed state gas cost, and the execution balance and state reservoir after it; a state charge with an empty reservoir comes out of the execution balance. pc 20 CREATE: expected {'cost': 599177, 'stateGasCost': 183600, 'used': 767983, 'stateUsed': 0}, got {'cost': 12002, 'stateGasCost': 0, 'used': 767983, 'stateUsed': 0}
- [H21](../../../decisions/H21.md): A step omits stateGasCost and ex.stateUsed when they are zero and reports them otherwise. pc 20 CREATE: stateGasCost is omitted; expected 183600
- [H20](../../../decisions/H20.md): At every VM depth, every pc lies inside the code, PUSH matches bytecode, each step deducts its cost and a call or creation also receives its child leftover or, entering no frame, includes the gas it forwarded, subtraces appear only on calls and creations, MLOAD mem is its loaded word, call mem is the output window or the copied return data, and RETURN/REVERT report no mem. operation 6 post-step gas does not deduct its cost and return the child leftover; subtrace 6: operation 2 post-step gas does not deduct this operation cost

**Reth · 2.12.1 · 749867fe** (`Reth Version: 2.12.1+749867fe`)

- [H10](../../../decisions/H10.md): From Amsterdam every frame of a child creation that writes a slot and reverts reports the execution gas and the state reservoir at entry, and the execution gas and the signed state gas it used; a reverted frame used no state gas. record 0: expected {'action': {'gas': '0xc1636', 'stateGasReservoir': '0x0'}, 'result': {'gasUsed': '0x5e47', 'stateGasUsed': '0x0'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x0000000000000000000000000000000000000000', 'gas': '0xc1636', 'init': '0x69600160005560006000fd600052600a60166000f000', 'value': '0x0'}, 'result': {'address': '0xbd770416a3345f91e4b34576cb804a576fa48eb1', 'code': '0x', 'gasUsed': '0x5e47'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}
- [H20](../../../decisions/H20.md): Each step reports its execution cost, its signed state gas cost, and the execution balance and state reservoir after it; a state charge with an empty reservoir comes out of the execution balance. pc 20 CREATE: expected {'cost': 599177, 'stateGasCost': 183600, 'used': 767983, 'stateUsed': 0}, got {'cost': 12002, 'stateGasCost': 0, 'used': 767983, 'stateUsed': 0}
- [H21](../../../decisions/H21.md): A step omits stateGasCost and ex.stateUsed when they are zero and reports them otherwise. pc 20 CREATE: stateGasCost is omitted; expected 183600
- [H20](../../../decisions/H20.md): At every VM depth, every pc lies inside the code, PUSH matches bytecode, each step deducts its cost and a call or creation also receives its child leftover or, entering no frame, includes the gas it forwarded, subtraces appear only on calls and creations, MLOAD mem is its loaded word, call mem is the output window or the copied return data, and RETURN/REVERT report no mem. operation 6 post-step gas does not deduct its cost and return the child leftover; subtrace 6: operation 2 post-step gas does not deduct this operation cost

</details>
