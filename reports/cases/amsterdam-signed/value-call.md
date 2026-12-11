# Value call

`trace_rawTransaction` · amsterdam-signed · [All reports](../../README.md)

**What this checks:** Return one complete JSON-RPC response; never wrap an error envelope as a successful result. Unrequested stateDiff is null. Output remains a byte string under every trace selection. Every operation names its op and has only the specified members; stack words and storage operands use minimal hex quantities at every depth. The signed execution budget is capped at 2^24 before intrinsic gas. The CALL creates the recipient before entry and gives the child its stipend. Every step includes the execution charge, signed state charge and remaining balances through every child, with no extra operations. A step reports each state gas member exactly when nonzero. The replay/raw root VM is an object with the frozen initcode or resolved one-hop execution code, 0x when no code runs. At every VM depth, every pc lies inside the code, PUSH matches bytecode, each step deducts its cost and a call or creation also receives its child leftover or, entering no frame, includes the gas it forwarded, subtraces appear only on calls and creations, MLOAD mem is its loaded word, call mem is the output window or the copied return data, and RETURN/REVERT report no mem.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.11.3 · 88978bb4](../../clients/besu_release.md) | 2 call frames; output `0x` | ⚠️ Differs; ⚠️ result shape differs | [Response](../../../evidence/2026-12-11/supplement/amsterdam-signed/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/amsterdam-signed/manifest.json) |
| [Besu · 26.12-develop · af034515](../../clients/besu_development.md) | 2 call frames; output `0x` | ⚠️ Differs; ⚠️ result shape differs | [Response](../../../evidence/2026-12-11/supplement/amsterdam-signed/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/amsterdam-signed/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../clients/erigon_release.md) | 2 call frames; output `0x` | ⚠️ Differs | [Response](../../../evidence/2026-12-11/supplement/amsterdam-signed/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/amsterdam-signed/manifest.json) |
| [Erigon · 3.10.0-dev · 6eb5bc7c](../../clients/erigon_development.md) | 2 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/amsterdam-signed/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/amsterdam-signed/manifest.json) |
| [Geth · 1.17.12-unstable · a136837b](../../clients/go-ethereum_trace.md) | 2 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/amsterdam-signed/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/amsterdam-signed/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | 2 call frames; output `0x` | ⚠️ Differs | [Response](../../../evidence/2026-12-11/supplement/amsterdam-signed/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/amsterdam-signed/manifest.json) |
| [Nethermind · 2.4.0-preview · 167b641f](../../clients/nethermind_development.md) | 2 call frames; output `0x` | ⚠️ Differs | [Response](../../../evidence/2026-12-11/supplement/amsterdam-signed/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/amsterdam-signed/manifest.json) |
| [Nimbus · 0.4.5 · e2f4acfe](../../clients/nimbus-el_development.md) | 2 call frames; output `0x` | ⚠️ Differs | [Response](../../../evidence/2026-12-11/supplement/amsterdam-signed/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/amsterdam-signed/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | 2 call frames; output `0x` | ⚠️ Differs | [Response](../../../evidence/2026-12-11/supplement/amsterdam-signed/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/amsterdam-signed/manifest.json) |
| [Reth · 2.12.1 · 94cda3c9](../../clients/reth_development.md) | 2 call frames; output `0x` | ⚠️ Differs | [Response](../../../evidence/2026-12-11/supplement/amsterdam-signed/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/amsterdam-signed/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "trace_rawTransaction",
  "params": [
    "0xf86a8084773594008401c9c3808001926000600060006000600161feed61c350f1008718e5bb3abd10a0a0655cf9a84b2d6dd4eb1e25da6c9a90c525f72fcef0f50067a0ce02f5d8683161a04bbcb09812b5f0ad5ecf8c646b32047a57df0527896911beab902b80eb0f56cd",
    [
      "trace",
      "vmTrace"
    ]
  ]
}
```

**Besu · 26.12-develop · af034515** (`besu/v26.12-develop-af03451/linux-x86_64/openjdk-java-25`)

- [H21](../../decisions/H21.md): Every operation names its op and has only the specified members; stack words and storage operands use minimal hex quantities at every depth. First at root pc 0: members ['cost', 'ex', 'pc', 'sub'] (9 in total).
- [H10](../../decisions/H10.md): The signed execution budget is capped at 2^24 before intrinsic gas. The CALL creates the recipient before entry and gives the child its stipend. record 0: expected {'action': {'gas': '0xffa15a', 'stateGasReservoir': '0xc6f650'}, 'result': {'gasUsed': '0x2ef5', 'stateGasUsed': '0x2cd30'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x84e75c28348fb86acea1a93a39426d7d60f4cc46', 'gas': '0xffa15a', 'init': '0x6000600060006000600161feed61c350f100', 'value': '0x1'}, 'result': {'address': '0x8f5f2010035e665e196b022236f98b33de7c72ca', 'code': '0x', 'gasUsed': '0x2ef5'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}
- [H20](../../decisions/H20.md): Every step includes the execution charge, signed state charge and remaining balances through every child, with no extra operations. pc 0 PUSH1: expected {'cost': 3, 'stateGasCost': 0, 'used': 16752983, 'stateUsed': 13039184}, got {'cost': 3, 'stateGasCost': 0, 'used': 16752983, 'stateUsed': 0}
- [H21](../../decisions/H21.md): A step reports each state gas member exactly when nonzero. pc 0 PUSH1: stateUsed is omitted; expected 13039184
- Result shape at `vmTrace`: {'code': '0x6000600060006000600161feed61c350f100', 'ops': [{'cost': 3, 'ex': {'mem': None, 'push': ['0x0'], 'store': None, 'used': 16752983}, 'pc': 0, 'sub': None}, {'cost': 3, 'ex': {'mem': None, 'push': ['0x0'], 'store': None, 'used': 16752980}, 'pc': 2, 'sub': None}, {'cost': 3, 'ex': {'mem': Non

**Besu · 26.11.3 · 88978bb4** (`besu/v26.11.3/linux-x86_64/openjdk-java-25`)

- [H21](../../decisions/H21.md): Every operation names its op and has only the specified members; stack words and storage operands use minimal hex quantities at every depth. First at root pc 0: members ['cost', 'ex', 'pc', 'sub'] (9 in total).
- [H10](../../decisions/H10.md): The signed execution budget is capped at 2^24 before intrinsic gas. The CALL creates the recipient before entry and gives the child its stipend. record 0: expected {'action': {'gas': '0xffa15a', 'stateGasReservoir': '0xc6f650'}, 'result': {'gasUsed': '0x2ef5', 'stateGasUsed': '0x2cd30'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x84e75c28348fb86acea1a93a39426d7d60f4cc46', 'gas': '0xffa15a', 'init': '0x6000600060006000600161feed61c350f100', 'value': '0x1'}, 'result': {'address': '0x8f5f2010035e665e196b022236f98b33de7c72ca', 'code': '0x', 'gasUsed': '0x2ef5'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}
- [H20](../../decisions/H20.md): Every step includes the execution charge, signed state charge and remaining balances through every child, with no extra operations. pc 0 PUSH1: expected {'cost': 3, 'stateGasCost': 0, 'used': 16752983, 'stateUsed': 13039184}, got {'cost': 3, 'stateGasCost': 0, 'used': 16752983, 'stateUsed': 0}
- [H21](../../decisions/H21.md): A step reports each state gas member exactly when nonzero. pc 0 PUSH1: stateUsed is omitted; expected 13039184
- Result shape at `vmTrace`: {'code': '0x6000600060006000600161feed61c350f100', 'ops': [{'cost': 3, 'ex': {'mem': None, 'push': ['0x0'], 'store': None, 'used': 16752983}, 'pc': 0, 'sub': None}, {'cost': 3, 'ex': {'mem': None, 'push': ['0x0'], 'store': None, 'used': 16752980}, 'pc': 2, 'sub': None}, {'cost': 3, 'ex': {'mem': Non

**Erigon · 3.8.3 · 0c8ba465** (`3.8.3-0c8ba465`)

- [H10](../../decisions/H10.md): The signed execution budget is capped at 2^24 before intrinsic gas. The CALL creates the recipient before entry and gives the child its stipend. record 1: expected {'action': {'gas': '0xcc4c', 'stateGasReservoir': '0xc42920'}, 'result': {'gasUsed': '0x0', 'stateGasUsed': '0x0'}, 'subtraces': 0, 'traceAddress': [0], 'type': 'call'}, got {'action': {'callType': 'call', 'from': '0x8f5f2010035e665e196b022236f98b33de7c72ca', 'gas': '0xcc4c', 'input': '0x', 'to': '0x000000000000000000000000000000000000feed', 'value': '0x1'}, 'result': {'gasUsed': '0x0', 'output': '0x', 'stateGasUsed': '0x0'}, 'subtraces': 0, 'traceAddress': [0], 'type': 'call'}

**Nethermind · 2.4.0-preview · 167b641f** (`2.4.0-preview+167b641f`)

- [H10](../../decisions/H10.md): The signed execution budget is capped at 2^24 before intrinsic gas. The CALL creates the recipient before entry and gives the child its stipend. record 0: expected {'action': {'gas': '0xffa15a', 'stateGasReservoir': '0xc6f650'}, 'result': {'gasUsed': '0x2ef5', 'stateGasUsed': '0x2cd30'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x84e75c28348fb86acea1a93a39426d7d60f4cc46', 'gas': '0xffa15a', 'init': '0x6000600060006000600161feed61c350f100', 'value': '0x1'}, 'result': {'address': '0x8f5f2010035e665e196b022236f98b33de7c72ca', 'code': '0x', 'gasUsed': '0x2ef5'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}
- [H20](../../decisions/H20.md): Every step includes the execution charge, signed state charge and remaining balances through every child, with no extra operations. pc 0 PUSH1: expected {'cost': 3, 'stateGasCost': 0, 'used': 16752983, 'stateUsed': 13039184}, got {'cost': 3, 'stateGasCost': 0, 'used': 16752983, 'stateUsed': 0}
- [H21](../../decisions/H21.md): A step reports each state gas member exactly when nonzero. pc 0 PUSH1: stateUsed is omitted; expected 13039184

**Nethermind · 2.3.0 · 8b187c8c** (`2.3.0+8b187c8c`)

- [H10](../../decisions/H10.md): The signed execution budget is capped at 2^24 before intrinsic gas. The CALL creates the recipient before entry and gives the child its stipend. record 0: expected {'action': {'gas': '0xffa15a', 'stateGasReservoir': '0xc6f650'}, 'result': {'gasUsed': '0x2ef5', 'stateGasUsed': '0x2cd30'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x84e75c28348fb86acea1a93a39426d7d60f4cc46', 'gas': '0xffa15a', 'init': '0x6000600060006000600161feed61c350f100', 'value': '0x1'}, 'result': {'address': '0x8f5f2010035e665e196b022236f98b33de7c72ca', 'code': '0x', 'gasUsed': '0x2ef5'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}
- [H20](../../decisions/H20.md): Every step includes the execution charge, signed state charge and remaining balances through every child, with no extra operations. pc 0 PUSH1: expected {'cost': 3, 'stateGasCost': 0, 'used': 16752983, 'stateUsed': 13039184}, got {'cost': 3, 'stateGasCost': 0, 'used': 16752983, 'stateUsed': 0}
- [H21](../../decisions/H21.md): A step reports each state gas member exactly when nonzero. pc 0 PUSH1: stateUsed is omitted; expected 13039184

**Nimbus · 0.4.5 · e2f4acfe** (`Nimbus/v0.4.5-e2f4acfe/linux-amd64/Nim-2.2.14`)

- [H10](../../decisions/H10.md): The signed execution budget is capped at 2^24 before intrinsic gas. The CALL creates the recipient before entry and gives the child its stipend. record 0: expected {'action': {'gas': '0xffa15a', 'stateGasReservoir': '0xc6f650'}, 'result': {'gasUsed': '0x2ef5', 'stateGasUsed': '0x2cd30'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x84e75c28348fb86acea1a93a39426d7d60f4cc46', 'gas': '0xffa15a', 'init': '0x6000600060006000600161feed61c350f100', 'value': '0x1'}, 'result': {'address': '0x8f5f2010035e665e196b022236f98b33de7c72ca', 'code': '0x', 'gasUsed': '0x2ef5'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}
- [H20](../../decisions/H20.md): Every step includes the execution charge, signed state charge and remaining balances through every child, with no extra operations. expected steps at pc [0, 2, 4, 6, 8, 10, 13, 16, 17], got [0, 2, 4, 6, 8, 10, 13, 16]
- [H21](../../decisions/H21.md): A step reports each state gas member exactly when nonzero. expected 9 steps to check state members, got 8

**Reth · 2.12.1 · 94cda3c9** (`Reth Version: 2.12.1+94cda3c9`)

- [H10](../../decisions/H10.md): The signed execution budget is capped at 2^24 before intrinsic gas. The CALL creates the recipient before entry and gives the child its stipend. record 0: expected {'action': {'gas': '0xffa15a', 'stateGasReservoir': '0xc6f650'}, 'result': {'gasUsed': '0x2ef5', 'stateGasUsed': '0x2cd30'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x84e75c28348fb86acea1a93a39426d7d60f4cc46', 'gas': '0xffa15a', 'init': '0x6000600060006000600161feed61c350f100', 'value': '0x1'}, 'result': {'address': '0x8f5f2010035e665e196b022236f98b33de7c72ca', 'code': '0x', 'gasUsed': '0x2ef5'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}
- [H20](../../decisions/H20.md): Every step includes the execution charge, signed state charge and remaining balances through every child, with no extra operations. pc 0 PUSH1: expected {'cost': 3, 'stateGasCost': 0, 'used': 16752983, 'stateUsed': 13039184}, got {'cost': 3, 'stateGasCost': 0, 'used': 16752983, 'stateUsed': 0}
- [H21](../../decisions/H21.md): A step reports each state gas member exactly when nonzero. pc 0 PUSH1: stateUsed is omitted; expected 13039184

**Reth · 2.12.1 · 749867fe** (`Reth Version: 2.12.1+749867fe`)

- [H10](../../decisions/H10.md): The signed execution budget is capped at 2^24 before intrinsic gas. The CALL creates the recipient before entry and gives the child its stipend. record 0: expected {'action': {'gas': '0xffa15a', 'stateGasReservoir': '0xc6f650'}, 'result': {'gasUsed': '0x2ef5', 'stateGasUsed': '0x2cd30'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x84e75c28348fb86acea1a93a39426d7d60f4cc46', 'gas': '0xffa15a', 'init': '0x6000600060006000600161feed61c350f100', 'value': '0x1'}, 'result': {'address': '0x8f5f2010035e665e196b022236f98b33de7c72ca', 'code': '0x', 'gasUsed': '0x2ef5'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}
- [H20](../../decisions/H20.md): Every step includes the execution charge, signed state charge and remaining balances through every child, with no extra operations. pc 0 PUSH1: expected {'cost': 3, 'stateGasCost': 0, 'used': 16752983, 'stateUsed': 13039184}, got {'cost': 3, 'stateGasCost': 0, 'used': 16752983, 'stateUsed': 0}
- [H21](../../decisions/H21.md): A step reports each state gas member exactly when nonzero. pc 0 PUSH1: stateUsed is omitted; expected 13039184

</details>
