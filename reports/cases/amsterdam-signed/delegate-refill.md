# Delegate refill

`trace_rawTransaction` · amsterdam-signed · [All reports](../../README.md)

**What this checks:** Return one complete JSON-RPC response; never wrap an error envelope as a successful result. Unrequested stateDiff is null. Output remains a byte string under every trace selection. Every operation names its op and has only the specified members; stack words and storage operands use minimal hex quantities at every depth. The signed execution budget is capped at 2^24 before intrinsic gas. The delegate clears its parent’s fresh slot and reports negative stateGasUsed. The refill repays outstanding execution gas before increasing the reservoir. Every step includes the execution charge, signed state charge and remaining balances through every child, with no extra operations. A step reports each state gas member exactly when nonzero. The replay/raw root VM is an object with the frozen initcode or resolved one-hop execution code, 0x when no code runs. At every VM depth, every pc lies inside the code, PUSH matches bytecode, each step deducts its cost and a call or creation also receives its child leftover or, entering no frame, includes the gas it forwarded, subtraces appear only on calls and creations, MLOAD mem is its loaded word, call mem is the output window or the copied return data, and RETURN/REVERT report no mem.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.11.3 · 88978bb4](../../clients/besu_release.md) | 3 call frames; output `0x` | ⚠️ Differs; ⚠️ result shape differs | [Response](../../../evidence/2026-12-11/supplement/amsterdam-signed/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/amsterdam-signed/manifest.json) |
| [Besu · 26.12-develop · af034515](../../clients/besu_development.md) | 3 call frames; output `0x` | ⚠️ Differs; ⚠️ result shape differs | [Response](../../../evidence/2026-12-11/supplement/amsterdam-signed/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/amsterdam-signed/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../clients/erigon_release.md) | 3 call frames; output `0x` | ⚠️ Differs | [Response](../../../evidence/2026-12-11/supplement/amsterdam-signed/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/amsterdam-signed/manifest.json) |
| [Erigon · 3.10.0-dev · 6eb5bc7c](../../clients/erigon_development.md) | 3 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/amsterdam-signed/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/amsterdam-signed/manifest.json) |
| [Geth · 1.17.12-unstable · a136837b](../../clients/go-ethereum_trace.md) | 3 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/amsterdam-signed/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/amsterdam-signed/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | 3 call frames; output `0x` | ⚠️ Differs | [Response](../../../evidence/2026-12-11/supplement/amsterdam-signed/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/amsterdam-signed/manifest.json) |
| [Nethermind · 2.4.0-preview · 167b641f](../../clients/nethermind_development.md) | 3 call frames; output `0x` | ⚠️ Differs | [Response](../../../evidence/2026-12-11/supplement/amsterdam-signed/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/amsterdam-signed/manifest.json) |
| [Nimbus · 0.4.5 · e2f4acfe](../../clients/nimbus-el_development.md) | 3 call frames; output `0x` | ⚠️ Differs | [Response](../../../evidence/2026-12-11/supplement/amsterdam-signed/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/amsterdam-signed/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | 3 call frames; output `0x` | ⚠️ Differs | [Response](../../../evidence/2026-12-11/supplement/amsterdam-signed/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/amsterdam-signed/manifest.json) |
| [Reth · 2.12.1 · 94cda3c9](../../clients/reth_development.md) | 3 call frames; output `0x` | ⚠️ Differs | [Response](../../../evidence/2026-12-11/supplement/amsterdam-signed/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/amsterdam-signed/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "trace_rawTransaction",
  "params": [
    "0xf89c8084773594008401c9c3808080b8436e656000600055006000526006601af3600052600f60116000f050600160005560006000600060007349a8db831864dd3fa92c41344c77a57b7c614d3b620186a0f4008718e5bb3abd109fa075c0c98305bbffc7c779c1c8a2040f1c7dd0515866f06c528eda4064d738ea52a04cfb3bcdce9122ecbb9af852c3b44763944bc235d50566f40eb0a51cbc6eccf9",
    [
      "trace",
      "vmTrace"
    ]
  ]
}
```

**Besu · 26.12-develop · af034515** (`besu/v26.12-develop-af03451/linux-x86_64/openjdk-java-25`)

- [H21](../../decisions/H21.md): Every operation names its op and has only the specified members; stack words and storage operands use minimal hex quantities at every depth. First at root pc 0: members ['cost', 'ex', 'pc', 'sub'] (29 in total).
- [H10](../../decisions/H10.md): The signed execution budget is capped at 2^24 before intrinsic gas. The delegate clears its parent’s fresh slot and reports negative stateGasUsed. The refill repays outstanding execution gas before increasing the reservoir. record 0: expected {'action': {'gas': '0xff9e9a', 'stateGasReservoir': '0xc6f650'}, 'result': {'gasUsed': '0x5f3b', 'stateGasUsed': '0x2f10c'}, 'subtraces': 2, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x84e75c28348fb86acea1a93a39426d7d60f4cc46', 'gas': '0xff9e9a', 'init': '0x6e656000600055006000526006601af3600052600f60116000f050600160005560006000600060007349a8db831864dd3fa92c41344c77a57b7c614d3b620186a0f400', 'value': '0x0'}, 'result': {'address': '0x8f5f2010035e665e196b022236f98b33de7c72ca', 'code': '0x', 'gasUsed': '0x5f3b'}, 'subtraces': 2, 'traceAddress': [], 'type': 'create'}
- [H20](../../decisions/H20.md): Every step includes the execution charge, signed state charge and remaining balances through every child, with no extra operations. pc 0 PUSH15: expected {'cost': 3, 'stateGasCost': 0, 'used': 16752279, 'stateUsed': 13039184}, got {'cost': 3, 'stateGasCost': 0, 'used': 16752279, 'stateUsed': 0}
- [H21](../../decisions/H21.md): A step reports each state gas member exactly when nonzero. pc 0 PUSH15: stateUsed is omitted; expected 13039184
- Result shape at `vmTrace`: {'code': '0x6e656000600055006000526006601af3600052600f60116000f050600160005560006000600060007349a8db831864dd3fa92c41344c77a57b7c614d3b620186a0f400', 'ops': [{'cost': 3, 'ex': {'mem': None, 'push': ['0x656000600055006000526006601af3'], 'store': None, 'used': 16752279}, 'pc': 0, 'sub': None}, {'cost':

**Besu · 26.11.3 · 88978bb4** (`besu/v26.11.3/linux-x86_64/openjdk-java-25`)

- [H21](../../decisions/H21.md): Every operation names its op and has only the specified members; stack words and storage operands use minimal hex quantities at every depth. First at root pc 0: members ['cost', 'ex', 'pc', 'sub'] (29 in total).
- [H10](../../decisions/H10.md): The signed execution budget is capped at 2^24 before intrinsic gas. The delegate clears its parent’s fresh slot and reports negative stateGasUsed. The refill repays outstanding execution gas before increasing the reservoir. record 0: expected {'action': {'gas': '0xff9e9a', 'stateGasReservoir': '0xc6f650'}, 'result': {'gasUsed': '0x5f3b', 'stateGasUsed': '0x2f10c'}, 'subtraces': 2, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x84e75c28348fb86acea1a93a39426d7d60f4cc46', 'gas': '0xff9e9a', 'init': '0x6e656000600055006000526006601af3600052600f60116000f050600160005560006000600060007349a8db831864dd3fa92c41344c77a57b7c614d3b620186a0f400', 'value': '0x0'}, 'result': {'address': '0x8f5f2010035e665e196b022236f98b33de7c72ca', 'code': '0x', 'gasUsed': '0x5f3b'}, 'subtraces': 2, 'traceAddress': [], 'type': 'create'}
- [H20](../../decisions/H20.md): Every step includes the execution charge, signed state charge and remaining balances through every child, with no extra operations. pc 0 PUSH15: expected {'cost': 3, 'stateGasCost': 0, 'used': 16752279, 'stateUsed': 13039184}, got {'cost': 3, 'stateGasCost': 0, 'used': 16752279, 'stateUsed': 0}
- [H21](../../decisions/H21.md): A step reports each state gas member exactly when nonzero. pc 0 PUSH15: stateUsed is omitted; expected 13039184
- Result shape at `vmTrace`: {'code': '0x6e656000600055006000526006601af3600052600f60116000f050600160005560006000600060007349a8db831864dd3fa92c41344c77a57b7c614d3b620186a0f400', 'ops': [{'cost': 3, 'ex': {'mem': None, 'push': ['0x656000600055006000526006601af3'], 'store': None, 'used': 16752279}, 'pc': 0, 'sub': None}, {'cost':

**Erigon · 3.8.3 · 0c8ba465** (`3.8.3-0c8ba465`)

- [H10](../../decisions/H10.md): The signed execution budget is capped at 2^24 before intrinsic gas. The delegate clears its parent’s fresh slot and reports negative stateGasUsed. The refill repays outstanding execution gas before increasing the reservoir. record 2: expected {'action': {'gas': '0x186a0', 'stateGasReservoir': '0xc286c4'}, 'result': {'gasUsed': '0x6a', 'stateGasUsed': '-0x17e80'}, 'subtraces': 0, 'traceAddress': [1], 'type': 'call'}, got {'action': {'callType': 'delegatecall', 'from': '0x8f5f2010035e665e196b022236f98b33de7c72ca', 'gas': '0x186a0', 'input': '0x', 'to': '0x49a8db831864dd3fa92c41344c77a57b7c614d3b', 'value': '0x0'}, 'result': {'gasUsed': '0x6a', 'output': '0x', 'stateGasUsed': '-0x17e80'}, 'subtraces': 0, 'traceAddress': [1], 'type': 'call'}

**Nethermind · 2.4.0-preview · 167b641f** (`2.4.0-preview+167b641f`)

- [H10](../../decisions/H10.md): The signed execution budget is capped at 2^24 before intrinsic gas. The delegate clears its parent’s fresh slot and reports negative stateGasUsed. The refill repays outstanding execution gas before increasing the reservoir. record 0: expected {'action': {'gas': '0xff9e9a', 'stateGasReservoir': '0xc6f650'}, 'result': {'gasUsed': '0x5f3b', 'stateGasUsed': '0x2f10c'}, 'subtraces': 2, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x84e75c28348fb86acea1a93a39426d7d60f4cc46', 'gas': '0xff9e9a', 'init': '0x6e656000600055006000526006601af3600052600f60116000f050600160005560006000600060007349a8db831864dd3fa92c41344c77a57b7c614d3b620186a0f400', 'value': '0x0'}, 'result': {'address': '0x8f5f2010035e665e196b022236f98b33de7c72ca', 'code': '0x', 'gasUsed': '0x5f3b'}, 'subtraces': 2, 'traceAddress': [], 'type': 'create'}
- [H20](../../decisions/H20.md): Every step includes the execution charge, signed state charge and remaining balances through every child, with no extra operations. pc 0 PUSH15: expected {'cost': 3, 'stateGasCost': 0, 'used': 16752279, 'stateUsed': 13039184}, got {'cost': 3, 'stateGasCost': 0, 'used': 16752279, 'stateUsed': 0}
- [H21](../../decisions/H21.md): A step reports each state gas member exactly when nonzero. pc 0 PUSH15: stateUsed is omitted; expected 13039184

**Nethermind · 2.3.0 · 8b187c8c** (`2.3.0+8b187c8c`)

- [H10](../../decisions/H10.md): The signed execution budget is capped at 2^24 before intrinsic gas. The delegate clears its parent’s fresh slot and reports negative stateGasUsed. The refill repays outstanding execution gas before increasing the reservoir. record 0: expected {'action': {'gas': '0xff9e9a', 'stateGasReservoir': '0xc6f650'}, 'result': {'gasUsed': '0x5f3b', 'stateGasUsed': '0x2f10c'}, 'subtraces': 2, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x84e75c28348fb86acea1a93a39426d7d60f4cc46', 'gas': '0xff9e9a', 'init': '0x6e656000600055006000526006601af3600052600f60116000f050600160005560006000600060007349a8db831864dd3fa92c41344c77a57b7c614d3b620186a0f400', 'value': '0x0'}, 'result': {'address': '0x8f5f2010035e665e196b022236f98b33de7c72ca', 'code': '0x', 'gasUsed': '0x5f3b'}, 'subtraces': 2, 'traceAddress': [], 'type': 'create'}
- [H20](../../decisions/H20.md): Every step includes the execution charge, signed state charge and remaining balances through every child, with no extra operations. pc 0 PUSH15: expected {'cost': 3, 'stateGasCost': 0, 'used': 16752279, 'stateUsed': 13039184}, got {'cost': 3, 'stateGasCost': 0, 'used': 16752279, 'stateUsed': 0}
- [H21](../../decisions/H21.md): A step reports each state gas member exactly when nonzero. pc 0 PUSH15: stateUsed is omitted; expected 13039184

**Nimbus · 0.4.5 · e2f4acfe** (`Nimbus/v0.4.5-e2f4acfe/linux-amd64/Nim-2.2.14`)

- [H10](../../decisions/H10.md): The signed execution budget is capped at 2^24 before intrinsic gas. The delegate clears its parent’s fresh slot and reports negative stateGasUsed. The refill repays outstanding execution gas before increasing the reservoir. record 0: expected {'action': {'gas': '0xff9e9a', 'stateGasReservoir': '0xc6f650'}, 'result': {'gasUsed': '0x5f3b', 'stateGasUsed': '0x2f10c'}, 'subtraces': 2, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x84e75c28348fb86acea1a93a39426d7d60f4cc46', 'gas': '0xff9e9a', 'init': '0x6e656000600055006000526006601af3600052600f60116000f050600160005560006000600060007349a8db831864dd3fa92c41344c77a57b7c614d3b620186a0f400', 'value': '0x0'}, 'result': {'address': '0x8f5f2010035e665e196b022236f98b33de7c72ca', 'code': '0x', 'gasUsed': '0x5f3b'}, 'subtraces': 2, 'traceAddress': [], 'type': 'create'}
- [H20](../../decisions/H20.md): Every step includes the execution charge, signed state charge and remaining balances through every child, with no extra operations. expected steps at pc [0, 16, 18, 19, 21, 23, 25, 26, 27, 29, 31, 32, 34, 36, 38, 40, 61, 65, 66], got [0, 16, 18, 19, 21, 23, 25, 26, 27, 29, 31, 32, 34, 36, 38, 40, 61, 65]
- [H21](../../decisions/H21.md): A step reports each state gas member exactly when nonzero. expected 19 steps to check state members, got 18
- [H20](../../decisions/H20.md): At every VM depth, every pc lies inside the code, PUSH matches bytecode, each step deducts its cost and a call or creation also receives its child leftover or, entering no frame, includes the gas it forwarded, subtraces appear only on calls and creations, MLOAD mem is its loaded word, call mem is the output window or the copied return data, and RETURN/REVERT report no mem. operation 17 post-step gas does not deduct its cost and return the child leftover

**Reth · 2.12.1 · 94cda3c9** (`Reth Version: 2.12.1+94cda3c9`)

- [H10](../../decisions/H10.md): The signed execution budget is capped at 2^24 before intrinsic gas. The delegate clears its parent’s fresh slot and reports negative stateGasUsed. The refill repays outstanding execution gas before increasing the reservoir. record 0: expected {'action': {'gas': '0xff9e9a', 'stateGasReservoir': '0xc6f650'}, 'result': {'gasUsed': '0x5f3b', 'stateGasUsed': '0x2f10c'}, 'subtraces': 2, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x84e75c28348fb86acea1a93a39426d7d60f4cc46', 'gas': '0xff9e9a', 'init': '0x6e656000600055006000526006601af3600052600f60116000f050600160005560006000600060007349a8db831864dd3fa92c41344c77a57b7c614d3b620186a0f400', 'value': '0x0'}, 'result': {'address': '0x8f5f2010035e665e196b022236f98b33de7c72ca', 'code': '0x', 'gasUsed': '0x5f3b'}, 'subtraces': 2, 'traceAddress': [], 'type': 'create'}
- [H20](../../decisions/H20.md): Every step includes the execution charge, signed state charge and remaining balances through every child, with no extra operations. pc 0 PUSH15: expected {'cost': 3, 'stateGasCost': 0, 'used': 16752279, 'stateUsed': 13039184}, got {'cost': 3, 'stateGasCost': 0, 'used': 16752279, 'stateUsed': 0}
- [H21](../../decisions/H21.md): A step reports each state gas member exactly when nonzero. pc 0 PUSH15: stateUsed is omitted; expected 13039184

**Reth · 2.12.1 · 749867fe** (`Reth Version: 2.12.1+749867fe`)

- [H10](../../decisions/H10.md): The signed execution budget is capped at 2^24 before intrinsic gas. The delegate clears its parent’s fresh slot and reports negative stateGasUsed. The refill repays outstanding execution gas before increasing the reservoir. record 0: expected {'action': {'gas': '0xff9e9a', 'stateGasReservoir': '0xc6f650'}, 'result': {'gasUsed': '0x5f3b', 'stateGasUsed': '0x2f10c'}, 'subtraces': 2, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x84e75c28348fb86acea1a93a39426d7d60f4cc46', 'gas': '0xff9e9a', 'init': '0x6e656000600055006000526006601af3600052600f60116000f050600160005560006000600060007349a8db831864dd3fa92c41344c77a57b7c614d3b620186a0f400', 'value': '0x0'}, 'result': {'address': '0x8f5f2010035e665e196b022236f98b33de7c72ca', 'code': '0x', 'gasUsed': '0x5f3b'}, 'subtraces': 2, 'traceAddress': [], 'type': 'create'}
- [H20](../../decisions/H20.md): Every step includes the execution charge, signed state charge and remaining balances through every child, with no extra operations. pc 0 PUSH15: expected {'cost': 3, 'stateGasCost': 0, 'used': 16752279, 'stateUsed': 13039184}, got {'cost': 3, 'stateGasCost': 0, 'used': 16752279, 'stateUsed': 0}
- [H21](../../decisions/H21.md): A step reports each state gas member exactly when nonzero. pc 0 PUSH15: stateUsed is omitted; expected 13039184

</details>
