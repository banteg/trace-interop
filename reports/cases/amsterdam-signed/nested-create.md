# Nested create

`trace_rawTransaction` · amsterdam-signed · [All reports](../../README.md)

**What this checks:** Return one complete JSON-RPC response; never wrap an error envelope as a successful result. Unrequested stateDiff is null. Output remains a byte string under every trace selection. Every operation names its op and has only the specified members; stack words and storage operands use minimal hex quantities at every depth. The signed execution budget is capped at 2^24 before intrinsic gas. Both CREATEs pass the full remaining reservoir to the child. The grandchild charges a fresh storage slot. Every step includes the execution charge, signed state charge and remaining balances through every child, with no extra operations. A step reports each state gas member exactly when nonzero. The replay/raw root VM is an object with the frozen initcode or resolved one-hop execution code, 0x when no code runs. At every VM depth, every pc lies inside the code, PUSH matches bytecode, each step deducts its cost and a call or creation also receives its child leftover or, entering no frame, includes the gas it forwarded, subtraces appear only on calls and creations, MLOAD mem is its loaded word, call mem is the output window or the copied return data, and RETURN/REVERT report no mem.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.12.1 · fd5c6b04](../../clients/besu_release.md) | 3 call frames; output `0x` | ⚠️ Differs; ⚠️ result shape differs | [Response](../../../evidence/2026-12-23/eval/amsterdam-signed/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/amsterdam-signed/manifest.json) |
| [Besu · 26.12-develop · 7c0b3058](../../clients/besu_development.md) | 3 call frames; output `0x` | ⚠️ Differs; ⚠️ result shape differs | [Response](../../../evidence/2026-12-23/eval/amsterdam-signed/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/amsterdam-signed/manifest.json) |
| [Erigon · 3.9.0 · f18cfaa3](../../clients/erigon_release.md) | 3 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/amsterdam-signed/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/amsterdam-signed/manifest.json) |
| [Erigon · 3.10.0-dev · 06e6448f](../../clients/erigon_development.md) | 3 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/amsterdam-signed/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/amsterdam-signed/manifest.json) |
| [Geth · 1.17.12-stable · d3ba1c85](../../clients/go-ethereum_release.md) | 3 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/amsterdam-signed/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/amsterdam-signed/manifest.json) |
| [Geth · 1.17.13-unstable · 9c1288ed](../../clients/go-ethereum_trace.md) | 3 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/amsterdam-signed/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/amsterdam-signed/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | 3 call frames; output `0x` | ⚠️ Differs | [Response](../../../evidence/2026-12-23/eval/amsterdam-signed/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/amsterdam-signed/manifest.json) |
| [Nethermind · 2.4.0-preview · e891d126](../../clients/nethermind_development.md) | 3 call frames; output `0x` | ⚠️ Differs | [Response](../../../evidence/2026-12-23/eval/amsterdam-signed/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/amsterdam-signed/manifest.json) |
| [Nimbus · 0.4.5 · 0ccd0218](../../clients/nimbus-el_development.md) | 3 call frames; output `0x` | ⚠️ Differs | [Response](../../../evidence/2026-12-23/eval/amsterdam-signed/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/amsterdam-signed/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | 3 call frames; output `0x` | ⚠️ Differs | [Response](../../../evidence/2026-12-23/eval/amsterdam-signed/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/amsterdam-signed/manifest.json) |
| [Reth · 2.12.1 · 9932dde7](../../clients/reth_development.md) | 3 call frames; output `0x` | ⚠️ Differs | [Response](../../../evidence/2026-12-23/eval/amsterdam-signed/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/amsterdam-signed/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "trace_rawTransaction",
  "params": [
    "0xf8768084773594008401c9c38080809e71656001600055006000526006601a6000f0006000526012600e6000f0008718e5bb3abd10a0a02b99c5fa435f03b700910732ec1282d32850e21d4a7583dc77c827adff8b71bda06cd168070e812618883cb7aafefd3d2c6bba90dc5c3ca756b0a8c7e6d6116283",
    [
      "trace",
      "vmTrace"
    ]
  ]
}
```

**Besu · 26.12-develop · 7c0b3058** (`besu/v26.12-develop-7c0b305/linux-x86_64/openjdk-java-25`)

- [H21](../../decisions/H21.md): Every operation names its op and has only the specified members; stack words and storage operands use minimal hex quantities at every depth. First at root pc 0: members ['cost', 'ex', 'pc', 'sub'] (20 in total).
- [H10](../../decisions/H10.md): The signed execution budget is capped at 2^24 before intrinsic gas. Both CREATEs pass the full remaining reservoir to the child. The grandchild charges a fresh storage slot. record 0: expected {'action': {'gas': '0xffa0be', 'stateGasReservoir': '0xc6f650'}, 'result': {'gasUsed': '0x8d38', 'stateGasUsed': '0x718e0'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x84e75c28348fb86acea1a93a39426d7d60f4cc46', 'gas': '0xffa0be', 'init': '0x71656001600055006000526006601a6000f0006000526012600e6000f000', 'value': '0x0'}, 'result': {'address': '0x8f5f2010035e665e196b022236f98b33de7c72ca', 'code': '0x', 'gasUsed': '0x8d38'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}
- [H20](../../decisions/H20.md): Every step includes the execution charge, signed state charge and remaining balances through every child, with no extra operations. pc 0 PUSH18: expected {'cost': 3, 'stateGasCost': 0, 'used': 16752827, 'stateUsed': 13039184}, got {'cost': 3, 'stateGasCost': 0, 'used': 16752827, 'stateUsed': 0}
- [H21](../../decisions/H21.md): A step reports each state gas member exactly when nonzero. pc 0 PUSH18: stateUsed is omitted; expected 13039184
- Result shape at `vmTrace`: {'code': '0x71656001600055006000526006601a6000f0006000526012600e6000f000', 'ops': [{'cost': 3, 'ex': {'mem': None, 'push': ['0x656001600055006000526006601a6000f000'], 'store': None, 'used': 16752827}, 'pc': 0, 'sub': None}, {'cost': 3, 'ex': {'mem': None, 'push': ['0x0'], 'store': None, 'used': 1675

**Besu · 26.12.1 · fd5c6b04** (`besu/v26.12.1/linux-x86_64/openjdk-java-25`)

- [H21](../../decisions/H21.md): Every operation names its op and has only the specified members; stack words and storage operands use minimal hex quantities at every depth. First at root pc 0: members ['cost', 'ex', 'pc', 'sub'] (20 in total).
- [H10](../../decisions/H10.md): The signed execution budget is capped at 2^24 before intrinsic gas. Both CREATEs pass the full remaining reservoir to the child. The grandchild charges a fresh storage slot. record 0: expected {'action': {'gas': '0xffa0be', 'stateGasReservoir': '0xc6f650'}, 'result': {'gasUsed': '0x8d38', 'stateGasUsed': '0x718e0'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x84e75c28348fb86acea1a93a39426d7d60f4cc46', 'gas': '0xffa0be', 'init': '0x71656001600055006000526006601a6000f0006000526012600e6000f000', 'value': '0x0'}, 'result': {'address': '0x8f5f2010035e665e196b022236f98b33de7c72ca', 'code': '0x', 'gasUsed': '0x8d38'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}
- [H20](../../decisions/H20.md): Every step includes the execution charge, signed state charge and remaining balances through every child, with no extra operations. pc 0 PUSH18: expected {'cost': 3, 'stateGasCost': 0, 'used': 16752827, 'stateUsed': 13039184}, got {'cost': 3, 'stateGasCost': 0, 'used': 16752827, 'stateUsed': 0}
- [H21](../../decisions/H21.md): A step reports each state gas member exactly when nonzero. pc 0 PUSH18: stateUsed is omitted; expected 13039184
- Result shape at `vmTrace`: {'code': '0x71656001600055006000526006601a6000f0006000526012600e6000f000', 'ops': [{'cost': 3, 'ex': {'mem': None, 'push': ['0x656001600055006000526006601a6000f000'], 'store': None, 'used': 16752827}, 'pc': 0, 'sub': None}, {'cost': 3, 'ex': {'mem': None, 'push': ['0x0'], 'store': None, 'used': 1675

**Nethermind · 2.4.0-preview · e891d126** (`2.4.0-preview+e891d126`)

- [H10](../../decisions/H10.md): The signed execution budget is capped at 2^24 before intrinsic gas. Both CREATEs pass the full remaining reservoir to the child. The grandchild charges a fresh storage slot. record 0: expected {'action': {'gas': '0xffa0be', 'stateGasReservoir': '0xc6f650'}, 'result': {'gasUsed': '0x8d38', 'stateGasUsed': '0x718e0'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x84e75c28348fb86acea1a93a39426d7d60f4cc46', 'gas': '0xffa0be', 'init': '0x71656001600055006000526006601a6000f0006000526012600e6000f000', 'value': '0x0'}, 'result': {'address': '0x8f5f2010035e665e196b022236f98b33de7c72ca', 'code': '0x', 'gasUsed': '0x8d38'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}
- [H20](../../decisions/H20.md): Every step includes the execution charge, signed state charge and remaining balances through every child, with no extra operations. pc 0 PUSH18: expected {'cost': 3, 'stateGasCost': 0, 'used': 16752827, 'stateUsed': 13039184}, got {'cost': 3, 'stateGasCost': 0, 'used': 16752827, 'stateUsed': 0}
- [H21](../../decisions/H21.md): A step reports each state gas member exactly when nonzero. pc 0 PUSH18: stateUsed is omitted; expected 13039184

**Nethermind · 2.3.0 · 8b187c8c** (`2.3.0+8b187c8c`)

- [H10](../../decisions/H10.md): The signed execution budget is capped at 2^24 before intrinsic gas. Both CREATEs pass the full remaining reservoir to the child. The grandchild charges a fresh storage slot. record 0: expected {'action': {'gas': '0xffa0be', 'stateGasReservoir': '0xc6f650'}, 'result': {'gasUsed': '0x8d38', 'stateGasUsed': '0x718e0'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x84e75c28348fb86acea1a93a39426d7d60f4cc46', 'gas': '0xffa0be', 'init': '0x71656001600055006000526006601a6000f0006000526012600e6000f000', 'value': '0x0'}, 'result': {'address': '0x8f5f2010035e665e196b022236f98b33de7c72ca', 'code': '0x', 'gasUsed': '0x8d38'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}
- [H20](../../decisions/H20.md): Every step includes the execution charge, signed state charge and remaining balances through every child, with no extra operations. pc 0 PUSH18: expected {'cost': 3, 'stateGasCost': 0, 'used': 16752827, 'stateUsed': 13039184}, got {'cost': 3, 'stateGasCost': 0, 'used': 16752827, 'stateUsed': 0}
- [H21](../../decisions/H21.md): A step reports each state gas member exactly when nonzero. pc 0 PUSH18: stateUsed is omitted; expected 13039184

**Nimbus · 0.4.5 · 0ccd0218** (`Nimbus/v0.4.5-0ccd0218/linux-amd64/Nim-2.4.4`)

- [H10](../../decisions/H10.md): The signed execution budget is capped at 2^24 before intrinsic gas. Both CREATEs pass the full remaining reservoir to the child. The grandchild charges a fresh storage slot. record 0: expected {'action': {'gas': '0xffa0be', 'stateGasReservoir': '0xc6f650'}, 'result': {'gasUsed': '0x8d38', 'stateGasUsed': '0x718e0'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x84e75c28348fb86acea1a93a39426d7d60f4cc46', 'gas': '0xffa0be', 'init': '0x71656001600055006000526006601a6000f0006000526012600e6000f000', 'value': '0x0'}, 'result': {'address': '0x8f5f2010035e665e196b022236f98b33de7c72ca', 'code': '0x', 'gasUsed': '0x8d38'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}
- [H20](../../decisions/H20.md): Every step includes the execution charge, signed state charge and remaining balances through every child, with no extra operations. expected steps at pc [0, 19, 21, 22, 24, 26, 28, 29], got [0, 19, 21, 22, 24, 26, 28]
- [H21](../../decisions/H21.md): A step reports each state gas member exactly when nonzero. expected 8 steps to check state members, got 7
- [H20](../../decisions/H20.md): At every VM depth, every pc lies inside the code, PUSH matches bytecode, each step deducts its cost and a call or creation also receives its child leftover or, entering no frame, includes the gas it forwarded, subtraces appear only on calls and creations, MLOAD mem is its loaded word, call mem is the output window or the copied return data, and RETURN/REVERT report no mem. operation 6 post-step gas does not deduct its cost and return the child leftover; subtrace 6: operation 6 post-step gas does not deduct its cost and return the child leftover

**Reth · 2.12.1 · 9932dde7** (`Reth Version: 2.12.1+9932dde7`)

- [H10](../../decisions/H10.md): The signed execution budget is capped at 2^24 before intrinsic gas. Both CREATEs pass the full remaining reservoir to the child. The grandchild charges a fresh storage slot. record 0: expected {'action': {'gas': '0xffa0be', 'stateGasReservoir': '0xc6f650'}, 'result': {'gasUsed': '0x8d38', 'stateGasUsed': '0x718e0'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x84e75c28348fb86acea1a93a39426d7d60f4cc46', 'gas': '0xffa0be', 'init': '0x71656001600055006000526006601a6000f0006000526012600e6000f000', 'value': '0x0'}, 'result': {'address': '0x8f5f2010035e665e196b022236f98b33de7c72ca', 'code': '0x', 'gasUsed': '0x8d38'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}
- [H20](../../decisions/H20.md): Every step includes the execution charge, signed state charge and remaining balances through every child, with no extra operations. pc 0 PUSH18: expected {'cost': 3, 'stateGasCost': 0, 'used': 16752827, 'stateUsed': 13039184}, got {'cost': 3, 'stateGasCost': 0, 'used': 16752827, 'stateUsed': 0}
- [H21](../../decisions/H21.md): A step reports each state gas member exactly when nonzero. pc 0 PUSH18: stateUsed is omitted; expected 13039184
- [H20](../../decisions/H20.md): At every VM depth, every pc lies inside the code, PUSH matches bytecode, each step deducts its cost and a call or creation also receives its child leftover or, entering no frame, includes the gas it forwarded, subtraces appear only on calls and creations, MLOAD mem is its loaded word, call mem is the output window or the copied return data, and RETURN/REVERT report no mem. operation 6 post-step gas does not deduct its cost and return the child leftover; subtrace 6: operation 6 post-step gas does not deduct its cost and return the child leftover

**Reth · 2.12.1 · 749867fe** (`Reth Version: 2.12.1+749867fe`)

- [H10](../../decisions/H10.md): The signed execution budget is capped at 2^24 before intrinsic gas. Both CREATEs pass the full remaining reservoir to the child. The grandchild charges a fresh storage slot. record 0: expected {'action': {'gas': '0xffa0be', 'stateGasReservoir': '0xc6f650'}, 'result': {'gasUsed': '0x8d38', 'stateGasUsed': '0x718e0'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x84e75c28348fb86acea1a93a39426d7d60f4cc46', 'gas': '0xffa0be', 'init': '0x71656001600055006000526006601a6000f0006000526012600e6000f000', 'value': '0x0'}, 'result': {'address': '0x8f5f2010035e665e196b022236f98b33de7c72ca', 'code': '0x', 'gasUsed': '0x8d38'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}
- [H20](../../decisions/H20.md): Every step includes the execution charge, signed state charge and remaining balances through every child, with no extra operations. pc 0 PUSH18: expected {'cost': 3, 'stateGasCost': 0, 'used': 16752827, 'stateUsed': 13039184}, got {'cost': 3, 'stateGasCost': 0, 'used': 16752827, 'stateUsed': 0}
- [H21](../../decisions/H21.md): A step reports each state gas member exactly when nonzero. pc 0 PUSH18: stateUsed is omitted; expected 13039184
- [H20](../../decisions/H20.md): At every VM depth, every pc lies inside the code, PUSH matches bytecode, each step deducts its cost and a call or creation also receives its child leftover or, entering no frame, includes the gas it forwarded, subtraces appear only on calls and creations, MLOAD mem is its loaded word, call mem is the output window or the copied return data, and RETURN/REVERT report no mem. operation 6 post-step gas does not deduct its cost and return the child leftover; subtrace 6: operation 6 post-step gas does not deduct its cost and return the child leftover

</details>
