# Selfdestruct

`trace_rawTransaction` · amsterdam-signed · [All reports](../../README.md)

**What this checks:** Return one complete JSON-RPC response; never wrap an error envelope as a successful result. Unrequested stateDiff is null. Output remains a byte string under every trace selection. Every operation names its op and has only the specified members; stack words and storage operands use minimal hex quantities at every depth. Reward and SELFDESTRUCT records carry result null. The signed execution budget is capped at 2^24 before intrinsic gas. SELFDESTRUCT charges for a fresh beneficiary without refunding the creating account. Every step includes the execution charge, signed state charge and remaining balances through every child, with no extra operations. A step reports each state gas member exactly when nonzero. The replay/raw root VM is an object with the frozen initcode or resolved one-hop execution code, 0x when no code runs. At every VM depth, every pc lies inside the code, PUSH matches bytecode, each step deducts its cost and a call or creation also receives its child leftover or, entering no frame, includes the gas it forwarded, subtraces appear only on calls and creations, MLOAD mem is its loaded word, call mem is the output window or the copied return data, and RETURN/REVERT report no mem.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.12.1 · fd5c6b04](../../clients/besu_release.md) | 2 call frames; output `0x` | ⚠️ Differs; ⚠️ result shape differs | [Response](../../../evidence/2026-12-23/eval/amsterdam-signed/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/amsterdam-signed/manifest.json) |
| [Besu · 26.12-develop · 7c0b3058](../../clients/besu_development.md) | 2 call frames; output `0x` | ⚠️ Differs; ⚠️ result shape differs | [Response](../../../evidence/2026-12-23/eval/amsterdam-signed/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/amsterdam-signed/manifest.json) |
| [Erigon · 3.9.0 · f18cfaa3](../../clients/erigon_release.md) | 2 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/amsterdam-signed/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/amsterdam-signed/manifest.json) |
| [Erigon · 3.10.0-dev · 06e6448f](../../clients/erigon_development.md) | 2 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/amsterdam-signed/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/amsterdam-signed/manifest.json) |
| [Geth · 1.17.12-stable · d3ba1c85](../../clients/go-ethereum_release.md) | 2 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/amsterdam-signed/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/amsterdam-signed/manifest.json) |
| [Geth · 1.17.13-unstable · 9c1288ed](../../clients/go-ethereum_trace.md) | 2 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/amsterdam-signed/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/amsterdam-signed/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | 2 call frames; output `0x` | ⚠️ Differs | [Response](../../../evidence/2026-12-23/eval/amsterdam-signed/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/amsterdam-signed/manifest.json) |
| [Nethermind · 2.4.0-preview · e891d126](../../clients/nethermind_development.md) | 2 call frames; output `0x` | ⚠️ Differs | [Response](../../../evidence/2026-12-23/eval/amsterdam-signed/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/amsterdam-signed/manifest.json) |
| [Nimbus · 0.4.5 · 0ccd0218](../../clients/nimbus-el_development.md) | 2 call frames; output `0x` | ⚠️ Differs | [Response](../../../evidence/2026-12-23/eval/amsterdam-signed/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/amsterdam-signed/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | 2 call frames; output `0x` | ⚠️ Differs | [Response](../../../evidence/2026-12-23/eval/amsterdam-signed/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/amsterdam-signed/manifest.json) |
| [Reth · 2.12.1 · 9932dde7](../../clients/reth_development.md) | 2 call frames; output `0x` | ⚠️ Differs | [Response](../../../evidence/2026-12-23/eval/amsterdam-signed/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/amsterdam-signed/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "trace_rawTransaction",
  "params": [
    "0xf85c8084773594008401c9c38080018461feedff8718e5bb3abd109fa09979ce2432ad504037d00ae0556da0656d6b74aa869c86fd4c5cc98b7e1eb07ca01228bd4d4d98b7d5381412979fb5a97656e5ef28f5bcc4b5d9788308f9e6615e",
    [
      "trace",
      "vmTrace"
    ]
  ]
}
```

**Besu · 26.12-develop · 7c0b3058** (`besu/v26.12-develop-7c0b305/linux-x86_64/openjdk-java-25`)

- [H21](../../decisions/H21.md): Every operation names its op and has only the specified members; stack words and storage operands use minimal hex quantities at every depth. First at root pc 0: members ['cost', 'ex', 'pc', 'sub'] (2 in total).
- [H10](../../decisions/H10.md): The signed execution budget is capped at 2^24 before intrinsic gas. SELFDESTRUCT charges for a fresh beneficiary without refunding the creating account. record 0: expected {'action': {'gas': '0xffa1fe', 'stateGasReservoir': '0xc6f650'}, 'result': {'gasUsed': '0x426b', 'stateGasUsed': '0x2cd30'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x84e75c28348fb86acea1a93a39426d7d60f4cc46', 'gas': '0xffa1fe', 'init': '0x61feedff', 'value': '0x1'}, 'result': {'address': '0x8f5f2010035e665e196b022236f98b33de7c72ca', 'code': '0x', 'gasUsed': '0x426b'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}
- [H20](../../decisions/H20.md): Every step includes the execution charge, signed state charge and remaining balances through every child, with no extra operations. pc 0 PUSH2: expected {'cost': 3, 'stateGasCost': 0, 'used': 16753147, 'stateUsed': 13039184}, got {'cost': 3, 'stateGasCost': 0, 'used': 16753147, 'stateUsed': 0}
- [H21](../../decisions/H21.md): A step reports each state gas member exactly when nonzero. pc 0 PUSH2: stateUsed is omitted; expected 13039184
- Result shape at `vmTrace`: {'code': '0x61feedff', 'ops': [{'cost': 3, 'ex': {'mem': None, 'push': ['0xfeed'], 'store': None, 'used': 16753147}, 'pc': 0, 'sub': None}, {'cost': 17000, 'ex': {'mem': None, 'push': [], 'store': None, 'used': 16736147}, 'pc': 3, 'sub': None}]} is not valid under any of the given schemas

**Besu · 26.12.1 · fd5c6b04** (`besu/v26.12.1/linux-x86_64/openjdk-java-25`)

- [H21](../../decisions/H21.md): Every operation names its op and has only the specified members; stack words and storage operands use minimal hex quantities at every depth. First at root pc 0: members ['cost', 'ex', 'pc', 'sub'] (2 in total).
- [H10](../../decisions/H10.md): The signed execution budget is capped at 2^24 before intrinsic gas. SELFDESTRUCT charges for a fresh beneficiary without refunding the creating account. record 0: expected {'action': {'gas': '0xffa1fe', 'stateGasReservoir': '0xc6f650'}, 'result': {'gasUsed': '0x426b', 'stateGasUsed': '0x2cd30'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x84e75c28348fb86acea1a93a39426d7d60f4cc46', 'gas': '0xffa1fe', 'init': '0x61feedff', 'value': '0x1'}, 'result': {'address': '0x8f5f2010035e665e196b022236f98b33de7c72ca', 'code': '0x', 'gasUsed': '0x426b'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}
- [H20](../../decisions/H20.md): Every step includes the execution charge, signed state charge and remaining balances through every child, with no extra operations. pc 0 PUSH2: expected {'cost': 3, 'stateGasCost': 0, 'used': 16753147, 'stateUsed': 13039184}, got {'cost': 3, 'stateGasCost': 0, 'used': 16753147, 'stateUsed': 0}
- [H21](../../decisions/H21.md): A step reports each state gas member exactly when nonzero. pc 0 PUSH2: stateUsed is omitted; expected 13039184
- Result shape at `vmTrace`: {'code': '0x61feedff', 'ops': [{'cost': 3, 'ex': {'mem': None, 'push': ['0xfeed'], 'store': None, 'used': 16753147}, 'pc': 0, 'sub': None}, {'cost': 17000, 'ex': {'mem': None, 'push': [], 'store': None, 'used': 16736147}, 'pc': 3, 'sub': None}]} is not valid under any of the given schemas

**Nethermind · 2.4.0-preview · e891d126** (`2.4.0-preview+e891d126`)

- [H10](../../decisions/H10.md): The signed execution budget is capped at 2^24 before intrinsic gas. SELFDESTRUCT charges for a fresh beneficiary without refunding the creating account. record 0: expected {'action': {'gas': '0xffa1fe', 'stateGasReservoir': '0xc6f650'}, 'result': {'gasUsed': '0x426b', 'stateGasUsed': '0x2cd30'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x84e75c28348fb86acea1a93a39426d7d60f4cc46', 'gas': '0xffa1fe', 'init': '0x61feedff', 'value': '0x1'}, 'result': {'address': '0x8f5f2010035e665e196b022236f98b33de7c72ca', 'code': '0x', 'gasUsed': '0x426b'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}
- [H20](../../decisions/H20.md): Every step includes the execution charge, signed state charge and remaining balances through every child, with no extra operations. pc 0 PUSH2: expected {'cost': 3, 'stateGasCost': 0, 'used': 16753147, 'stateUsed': 13039184}, got {'cost': 3, 'stateGasCost': 0, 'used': 16753147, 'stateUsed': 0}
- [H21](../../decisions/H21.md): A step reports each state gas member exactly when nonzero. pc 0 PUSH2: stateUsed is omitted; expected 13039184

**Nethermind · 2.3.0 · 8b187c8c** (`2.3.0+8b187c8c`)

- [H10](../../decisions/H10.md): The signed execution budget is capped at 2^24 before intrinsic gas. SELFDESTRUCT charges for a fresh beneficiary without refunding the creating account. record 0: expected {'action': {'gas': '0xffa1fe', 'stateGasReservoir': '0xc6f650'}, 'result': {'gasUsed': '0x426b', 'stateGasUsed': '0x2cd30'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x84e75c28348fb86acea1a93a39426d7d60f4cc46', 'gas': '0xffa1fe', 'init': '0x61feedff', 'value': '0x1'}, 'result': {'address': '0x8f5f2010035e665e196b022236f98b33de7c72ca', 'code': '0x', 'gasUsed': '0x426b'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}
- [H20](../../decisions/H20.md): Every step includes the execution charge, signed state charge and remaining balances through every child, with no extra operations. pc 0 PUSH2: expected {'cost': 3, 'stateGasCost': 0, 'used': 16753147, 'stateUsed': 13039184}, got {'cost': 3, 'stateGasCost': 0, 'used': 16753147, 'stateUsed': 0}
- [H21](../../decisions/H21.md): A step reports each state gas member exactly when nonzero. pc 0 PUSH2: stateUsed is omitted; expected 13039184

**Nimbus · 0.4.5 · 0ccd0218** (`Nimbus/v0.4.5-0ccd0218/linux-amd64/Nim-2.4.4`)

- [H10](../../decisions/H10.md): The signed execution budget is capped at 2^24 before intrinsic gas. SELFDESTRUCT charges for a fresh beneficiary without refunding the creating account. record 0: expected {'action': {'gas': '0xffa1fe', 'stateGasReservoir': '0xc6f650'}, 'result': {'gasUsed': '0x426b', 'stateGasUsed': '0x2cd30'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x84e75c28348fb86acea1a93a39426d7d60f4cc46', 'gas': '0xffa1fe', 'init': '0x61feedff', 'value': '0x1'}, 'result': {'address': '0x8f5f2010035e665e196b022236f98b33de7c72ca', 'code': '0x', 'gasUsed': '0x426b'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}
- [H20](../../decisions/H20.md): Every step includes the execution charge, signed state charge and remaining balances through every child, with no extra operations. pc 0 PUSH2: expected {'cost': 3, 'stateGasCost': 0, 'used': 16753147, 'stateUsed': 13039184}, got {'cost': 3, 'stateGasCost': 0, 'used': 16753147, 'stateUsed': 0}
- [H21](../../decisions/H21.md): A step reports each state gas member exactly when nonzero. pc 0 PUSH2: stateUsed is omitted; expected 13039184

**Reth · 2.12.1 · 9932dde7** (`Reth Version: 2.12.1+9932dde7`)

- [H10](../../decisions/H10.md): The signed execution budget is capped at 2^24 before intrinsic gas. SELFDESTRUCT charges for a fresh beneficiary without refunding the creating account. record 0: expected {'action': {'gas': '0xffa1fe', 'stateGasReservoir': '0xc6f650'}, 'result': {'gasUsed': '0x426b', 'stateGasUsed': '0x2cd30'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x84e75c28348fb86acea1a93a39426d7d60f4cc46', 'gas': '0xffa1fe', 'init': '0x61feedff', 'value': '0x1'}, 'result': {'address': '0x8f5f2010035e665e196b022236f98b33de7c72ca', 'code': '0x', 'gasUsed': '0x426b'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}
- [H20](../../decisions/H20.md): Every step includes the execution charge, signed state charge and remaining balances through every child, with no extra operations. pc 0 PUSH2: expected {'cost': 3, 'stateGasCost': 0, 'used': 16753147, 'stateUsed': 13039184}, got {'cost': 3, 'stateGasCost': 0, 'used': 16753147, 'stateUsed': 0}
- [H21](../../decisions/H21.md): A step reports each state gas member exactly when nonzero. pc 0 PUSH2: stateUsed is omitted; expected 13039184

**Reth · 2.12.1 · 749867fe** (`Reth Version: 2.12.1+749867fe`)

- [H10](../../decisions/H10.md): The signed execution budget is capped at 2^24 before intrinsic gas. SELFDESTRUCT charges for a fresh beneficiary without refunding the creating account. record 0: expected {'action': {'gas': '0xffa1fe', 'stateGasReservoir': '0xc6f650'}, 'result': {'gasUsed': '0x426b', 'stateGasUsed': '0x2cd30'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x84e75c28348fb86acea1a93a39426d7d60f4cc46', 'gas': '0xffa1fe', 'init': '0x61feedff', 'value': '0x1'}, 'result': {'address': '0x8f5f2010035e665e196b022236f98b33de7c72ca', 'code': '0x', 'gasUsed': '0x426b'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}
- [H20](../../decisions/H20.md): Every step includes the execution charge, signed state charge and remaining balances through every child, with no extra operations. pc 0 PUSH2: expected {'cost': 3, 'stateGasCost': 0, 'used': 16753147, 'stateUsed': 13039184}, got {'cost': 3, 'stateGasCost': 0, 'used': 16753147, 'stateUsed': 0}
- [H21](../../decisions/H21.md): A step reports each state gas member exactly when nonzero. pc 0 PUSH2: stateUsed is omitted; expected 13039184

</details>
