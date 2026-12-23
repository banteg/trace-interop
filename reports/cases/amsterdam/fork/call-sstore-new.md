# Fork/call sstore new

`trace_call` · amsterdam · [All reports](../../../README.md)

**What this checks:** Unrequested stateDiff is null. Output remains a byte string under every trace selection. Every creation names its creationMethod; a successful one uses address, code and gasUsed. Every operation names its op and has only the specified members; stack words and storage operands use minimal hex quantities at every depth. From Amsterdam every frame of a new storage slot reports the execution gas and the state reservoir at entry, and the execution gas and the signed state gas it used; a reverted frame used no state gas. Each step reports its execution cost, its signed state gas cost, and the execution balance and state reservoir after it; a state charge with an empty reservoir comes out of the execution balance. A step omits stateGasCost and ex.stateUsed when they are zero and reports them otherwise. At every VM depth, every pc lies inside the code, PUSH matches bytecode, each step deducts its cost and a call or creation also receives its child leftover or, entering no frame, includes the gas it forwarded, subtraces appear only on calls and creations, MLOAD mem is its loaded word, call mem is the output window or the copied return data, and RETURN/REVERT report no mem. Root VM bytecode equals the creation input.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.12.1 · fd5c6b04](../../../clients/besu_release.md) | 1 call frames; output `0x` | ⚠️ Differs; ⚠️ result shape differs | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |
| [Besu · 26.12-develop · 7c0b3058](../../../clients/besu_development.md) | 1 call frames; output `0x` | ⚠️ Differs; ⚠️ result shape differs | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |
| [Erigon · 3.9.0 · f18cfaa3](../../../clients/erigon_release.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |
| [Erigon · 3.10.0-dev · 06e6448f](../../../clients/erigon_development.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |
| [Geth · 1.17.12-stable · d3ba1c85](../../../clients/go-ethereum_release.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |
| [Geth · 1.17.13-unstable · 9c1288ed](../../../clients/go-ethereum_trace.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../../clients/nethermind_release.md) | 1 call frames; output `0x` | ⚠️ Differs | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |
| [Nethermind · 2.4.0-preview · e891d126](../../../clients/nethermind_development.md) | 1 call frames; output `0x` | ⚠️ Differs | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |
| [Nimbus · 0.4.5 · 0ccd0218](../../../clients/nimbus-el_development.md) | 1 call frames; output `0x` | ⚠️ Differs | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../../clients/reth_release.md) | 1 call frames; output `0x` | ⚠️ Differs | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |
| [Reth · 2.12.1 · 9932dde7](../../../clients/reth_development.md) | 1 call frames; output `0x` | ⚠️ Differs | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "trace_call",
  "params": [
    {
      "data": "0x600160005500",
      "gas": "0xf4240"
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

- [H21](../../../decisions/H21.md): Every operation names its op and has only the specified members; stack words and storage operands use minimal hex quantities at every depth. First at root pc 0: members ['cost', 'ex', 'pc', 'sub'] (4 in total).
- [H10](../../../decisions/H10.md): From Amsterdam every frame of a new storage slot reports the execution gas and the state reservoir at entry, and the execution gas and the signed state gas it used; a reverted frame used no state gas. record 0: expected {'action': {'gas': '0xc1706', 'stateGasReservoir': '0x0'}, 'result': {'gasUsed': '0x2f4a', 'stateGasUsed': '0x17e80'}, 'subtraces': 0, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x0000000000000000000000000000000000000000', 'gas': '0xc1706', 'init': '0x600160005500', 'value': '0x0'}, 'result': {'address': '0xbd770416a3345f91e4b34576cb804a576fa48eb1', 'code': '0x', 'gasUsed': '0x1adca'}, 'subtraces': 0, 'traceAddress': [], 'type': 'create'}
- [H20](../../../decisions/H20.md): Each step reports its execution cost, its signed state gas cost, and the execution balance and state reservoir after it; a state charge with an empty reservoir comes out of the execution balance. pc 4 SSTORE: expected {'cost': 12100, 'stateGasCost': 97920, 'used': 682300, 'stateUsed': 0}, got {'cost': 12100, 'stateGasCost': 0, 'used': 780220, 'stateUsed': 0}
- [H21](../../../decisions/H21.md): A step omits stateGasCost and ex.stateUsed when they are zero and reports them otherwise. pc 4 SSTORE: stateGasCost is omitted; expected 97920
- [H20](../../../decisions/H20.md): At every VM depth, every pc lies inside the code, PUSH matches bytecode, each step deducts its cost and a call or creation also receives its child leftover or, entering no frame, includes the gas it forwarded, subtraces appear only on calls and creations, MLOAD mem is its loaded word, call mem is the output window or the copied return data, and RETURN/REVERT report no mem. operation 3 post-step gas does not deduct this operation cost
- Result shape at `vmTrace`: {'code': '0x600160005500', 'ops': [{'cost': 3, 'ex': {'mem': None, 'push': ['0x1'], 'store': None, 'used': 792323}, 'pc': 0, 'sub': None}, {'cost': 3, 'ex': {'mem': None, 'push': ['0x0'], 'store': None, 'used': 792320}, 'pc': 2, 'sub': None}, {'cost': 12100, 'ex': {'mem': None, 'push': [], 'store':

**Besu · 26.12.1 · fd5c6b04** (`besu/v26.12.1/linux-x86_64/openjdk-java-25`)

- [H21](../../../decisions/H21.md): Every operation names its op and has only the specified members; stack words and storage operands use minimal hex quantities at every depth. First at root pc 0: members ['cost', 'ex', 'pc', 'sub'] (4 in total).
- [H10](../../../decisions/H10.md): From Amsterdam every frame of a new storage slot reports the execution gas and the state reservoir at entry, and the execution gas and the signed state gas it used; a reverted frame used no state gas. record 0: expected {'action': {'gas': '0xc1706', 'stateGasReservoir': '0x0'}, 'result': {'gasUsed': '0x2f4a', 'stateGasUsed': '0x17e80'}, 'subtraces': 0, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x0000000000000000000000000000000000000000', 'gas': '0xc1706', 'init': '0x600160005500', 'value': '0x0'}, 'result': {'address': '0xbd770416a3345f91e4b34576cb804a576fa48eb1', 'code': '0x', 'gasUsed': '0x1adca'}, 'subtraces': 0, 'traceAddress': [], 'type': 'create'}
- [H20](../../../decisions/H20.md): Each step reports its execution cost, its signed state gas cost, and the execution balance and state reservoir after it; a state charge with an empty reservoir comes out of the execution balance. pc 4 SSTORE: expected {'cost': 12100, 'stateGasCost': 97920, 'used': 682300, 'stateUsed': 0}, got {'cost': 12100, 'stateGasCost': 0, 'used': 780220, 'stateUsed': 0}
- [H21](../../../decisions/H21.md): A step omits stateGasCost and ex.stateUsed when they are zero and reports them otherwise. pc 4 SSTORE: stateGasCost is omitted; expected 97920
- [H20](../../../decisions/H20.md): At every VM depth, every pc lies inside the code, PUSH matches bytecode, each step deducts its cost and a call or creation also receives its child leftover or, entering no frame, includes the gas it forwarded, subtraces appear only on calls and creations, MLOAD mem is its loaded word, call mem is the output window or the copied return data, and RETURN/REVERT report no mem. operation 3 post-step gas does not deduct this operation cost
- Result shape at `vmTrace`: {'code': '0x600160005500', 'ops': [{'cost': 3, 'ex': {'mem': None, 'push': ['0x1'], 'store': None, 'used': 792323}, 'pc': 0, 'sub': None}, {'cost': 3, 'ex': {'mem': None, 'push': ['0x0'], 'store': None, 'used': 792320}, 'pc': 2, 'sub': None}, {'cost': 12100, 'ex': {'mem': None, 'push': [], 'store':

**Nethermind · 2.4.0-preview · e891d126** (`2.4.0-preview+e891d126`)

- [H10](../../../decisions/H10.md): From Amsterdam every frame of a new storage slot reports the execution gas and the state reservoir at entry, and the execution gas and the signed state gas it used; a reverted frame used no state gas. record 0: expected {'action': {'gas': '0xc1706', 'stateGasReservoir': '0x0'}, 'result': {'gasUsed': '0x2f4a', 'stateGasUsed': '0x17e80'}, 'subtraces': 0, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x0000000000000000000000000000000000000000', 'gas': '0xc1706', 'init': '0x600160005500', 'value': '0x0'}, 'result': {'address': '0xbd770416a3345f91e4b34576cb804a576fa48eb1', 'code': '0x', 'gasUsed': '0x1adca'}, 'subtraces': 0, 'traceAddress': [], 'type': 'create'}
- [H20](../../../decisions/H20.md): Each step reports its execution cost, its signed state gas cost, and the execution balance and state reservoir after it; a state charge with an empty reservoir comes out of the execution balance. pc 4 SSTORE: expected {'cost': 12100, 'stateGasCost': 97920, 'used': 682300, 'stateUsed': 0}, got {'cost': 110020, 'stateGasCost': 0, 'used': 682300, 'stateUsed': 0}
- [H21](../../../decisions/H21.md): A step omits stateGasCost and ex.stateUsed when they are zero and reports them otherwise. pc 4 SSTORE: stateGasCost is omitted; expected 97920

**Nethermind · 2.3.0 · 8b187c8c** (`2.3.0+8b187c8c`)

- [H10](../../../decisions/H10.md): From Amsterdam every frame of a new storage slot reports the execution gas and the state reservoir at entry, and the execution gas and the signed state gas it used; a reverted frame used no state gas. record 0: expected {'action': {'gas': '0xc1706', 'stateGasReservoir': '0x0'}, 'result': {'gasUsed': '0x2f4a', 'stateGasUsed': '0x17e80'}, 'subtraces': 0, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x0000000000000000000000000000000000000000', 'gas': '0xc1706', 'init': '0x600160005500', 'value': '0x0'}, 'result': {'address': '0xbd770416a3345f91e4b34576cb804a576fa48eb1', 'code': '0x', 'gasUsed': '0x1adca'}, 'subtraces': 0, 'traceAddress': [], 'type': 'create'}
- [H20](../../../decisions/H20.md): Each step reports its execution cost, its signed state gas cost, and the execution balance and state reservoir after it; a state charge with an empty reservoir comes out of the execution balance. pc 4 SSTORE: expected {'cost': 12100, 'stateGasCost': 97920, 'used': 682300, 'stateUsed': 0}, got {'cost': 110020, 'stateGasCost': 0, 'used': 682300, 'stateUsed': 0}
- [H21](../../../decisions/H21.md): A step omits stateGasCost and ex.stateUsed when they are zero and reports them otherwise. pc 4 SSTORE: stateGasCost is omitted; expected 97920

**Nimbus · 0.4.5 · 0ccd0218** (`Nimbus/v0.4.5-0ccd0218/linux-amd64/Nim-2.4.4`)

- [H10](../../../decisions/H10.md): From Amsterdam every frame of a new storage slot reports the execution gas and the state reservoir at entry, and the execution gas and the signed state gas it used; a reverted frame used no state gas. record 0: expected {'action': {'gas': '0xc1706', 'stateGasReservoir': '0x0'}, 'result': {'gasUsed': '0x2f4a', 'stateGasUsed': '0x17e80'}, 'subtraces': 0, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x0000000000000000000000000000000000000000', 'gas': '0xee436', 'init': '0x600160005500', 'value': '0x0'}, 'result': {'address': '0xbd770416a3345f91e4b34576cb804a576fa48eb1', 'code': '0x', 'gasUsed': '0x47afa'}, 'subtraces': 0, 'traceAddress': [], 'type': 'create'}
- [H20](../../../decisions/H20.md): Each step reports its execution cost, its signed state gas cost, and the execution balance and state reservoir after it; a state charge with an empty reservoir comes out of the execution balance. expected steps at pc [0, 2, 4, 5], got [0, 2, 4]
- [H21](../../../decisions/H21.md): A step omits stateGasCost and ex.stateUsed when they are zero and reports them otherwise. expected 4 steps to check state members, got 3
- [H20](../../../decisions/H20.md): At every VM depth, every pc lies inside the code, PUSH matches bytecode, each step deducts its cost and a call or creation also receives its child leftover or, entering no frame, includes the gas it forwarded, subtraces appear only on calls and creations, MLOAD mem is its loaded word, call mem is the output window or the copied return data, and RETURN/REVERT report no mem. operation 2 post-step gas does not deduct this operation cost

**Reth · 2.12.1 · 9932dde7** (`Reth Version: 2.12.1+9932dde7`)

- [H10](../../../decisions/H10.md): From Amsterdam every frame of a new storage slot reports the execution gas and the state reservoir at entry, and the execution gas and the signed state gas it used; a reverted frame used no state gas. record 0: expected {'action': {'gas': '0xc1706', 'stateGasReservoir': '0x0'}, 'result': {'gasUsed': '0x2f4a', 'stateGasUsed': '0x17e80'}, 'subtraces': 0, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x0000000000000000000000000000000000000000', 'gas': '0xc1706', 'init': '0x600160005500', 'value': '0x0'}, 'result': {'address': '0xbd770416a3345f91e4b34576cb804a576fa48eb1', 'code': '0x', 'gasUsed': '0x1adca'}, 'subtraces': 0, 'traceAddress': [], 'type': 'create'}
- [H20](../../../decisions/H20.md): Each step reports its execution cost, its signed state gas cost, and the execution balance and state reservoir after it; a state charge with an empty reservoir comes out of the execution balance. pc 4 SSTORE: expected {'cost': 12100, 'stateGasCost': 97920, 'used': 682300, 'stateUsed': 0}, got {'cost': 12100, 'stateGasCost': 0, 'used': 682300, 'stateUsed': 0}
- [H21](../../../decisions/H21.md): A step omits stateGasCost and ex.stateUsed when they are zero and reports them otherwise. pc 4 SSTORE: stateGasCost is omitted; expected 97920
- [H20](../../../decisions/H20.md): At every VM depth, every pc lies inside the code, PUSH matches bytecode, each step deducts its cost and a call or creation also receives its child leftover or, entering no frame, includes the gas it forwarded, subtraces appear only on calls and creations, MLOAD mem is its loaded word, call mem is the output window or the copied return data, and RETURN/REVERT report no mem. operation 2 post-step gas does not deduct this operation cost

**Reth · 2.12.1 · 749867fe** (`Reth Version: 2.12.1+749867fe`)

- [H10](../../../decisions/H10.md): From Amsterdam every frame of a new storage slot reports the execution gas and the state reservoir at entry, and the execution gas and the signed state gas it used; a reverted frame used no state gas. record 0: expected {'action': {'gas': '0xc1706', 'stateGasReservoir': '0x0'}, 'result': {'gasUsed': '0x2f4a', 'stateGasUsed': '0x17e80'}, 'subtraces': 0, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x0000000000000000000000000000000000000000', 'gas': '0xc1706', 'init': '0x600160005500', 'value': '0x0'}, 'result': {'address': '0xbd770416a3345f91e4b34576cb804a576fa48eb1', 'code': '0x', 'gasUsed': '0x1adca'}, 'subtraces': 0, 'traceAddress': [], 'type': 'create'}
- [H20](../../../decisions/H20.md): Each step reports its execution cost, its signed state gas cost, and the execution balance and state reservoir after it; a state charge with an empty reservoir comes out of the execution balance. pc 4 SSTORE: expected {'cost': 12100, 'stateGasCost': 97920, 'used': 682300, 'stateUsed': 0}, got {'cost': 12100, 'stateGasCost': 0, 'used': 682300, 'stateUsed': 0}
- [H21](../../../decisions/H21.md): A step omits stateGasCost and ex.stateUsed when they are zero and reports them otherwise. pc 4 SSTORE: stateGasCost is omitted; expected 97920
- [H20](../../../decisions/H20.md): At every VM depth, every pc lies inside the code, PUSH matches bytecode, each step deducts its cost and a call or creation also receives its child leftover or, entering no frame, includes the gas it forwarded, subtraces appear only on calls and creations, MLOAD mem is its loaded word, call mem is the output window or the copied return data, and RETURN/REVERT report no mem. operation 2 post-step gas does not deduct this operation cost

</details>
