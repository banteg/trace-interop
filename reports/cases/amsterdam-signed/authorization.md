# Authorization

`trace_rawTransaction` · amsterdam-signed · [All reports](../../README.md)

**What this checks:** Return one complete JSON-RPC response; never wrap an error envelope as a successful result. Unrequested stateDiff is null. Output remains a byte string under every trace selection. Every operation names its op and has only the specified members; stack words and storage operands use minimal hex quantities at every depth. The signed execution budget is capped at 2^24 before intrinsic gas. A new EIP-7702 authority pays for its account and delegation before root entry, outside frame usage. Every step includes the execution charge, signed state charge and remaining balances through every child, with no extra operations. A step reports each state gas member exactly when nonzero. The replay/raw root VM is an object with the frozen initcode or resolved one-hop execution code, 0x when no code runs. At every VM depth, every pc lies inside the code, PUSH matches bytecode, each step deducts its cost and a call or creation also receives its child leftover or, entering no frame, includes the gas it forwarded, subtraces appear only on calls and creations, MLOAD mem is its loaded word, call mem is the output window or the copied return data, and RETURN/REVERT report no mem.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.11.3 · 88978bb4](../../clients/besu_release.md) | 1 call frames; output `0x` | ⚠️ Differs | [Response](../../../evidence/2026-12-11/supplement/amsterdam-signed/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/amsterdam-signed/manifest.json) |
| [Besu · 26.12-develop · af034515](../../clients/besu_development.md) | 1 call frames; output `0x` | ⚠️ Differs | [Response](../../../evidence/2026-12-11/supplement/amsterdam-signed/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/amsterdam-signed/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../clients/erigon_release.md) | 1 call frames; output `0x` | ⚠️ Differs | [Response](../../../evidence/2026-12-11/supplement/amsterdam-signed/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/amsterdam-signed/manifest.json) |
| [Erigon · 3.10.0-dev · 6eb5bc7c](../../clients/erigon_development.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/amsterdam-signed/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/amsterdam-signed/manifest.json) |
| [Geth · 1.17.12-unstable · a136837b](../../clients/go-ethereum_trace.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/amsterdam-signed/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/amsterdam-signed/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | 1 call frames; output `0x` | ⚠️ Differs | [Response](../../../evidence/2026-12-11/supplement/amsterdam-signed/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/amsterdam-signed/manifest.json) |
| [Nethermind · 2.4.0-preview · 167b641f](../../clients/nethermind_development.md) | 1 call frames; output `0x` | ⚠️ Differs | [Response](../../../evidence/2026-12-11/supplement/amsterdam-signed/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/amsterdam-signed/manifest.json) |
| [Nimbus · 0.4.5 · e2f4acfe](../../clients/nimbus-el_development.md) | 1 call frames; output `0x` | ⚠️ Differs | [Response](../../../evidence/2026-12-11/supplement/amsterdam-signed/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/amsterdam-signed/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | 1 call frames; output `0x` | ⚠️ Differs | [Response](../../../evidence/2026-12-11/supplement/amsterdam-signed/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/amsterdam-signed/manifest.json) |
| [Reth · 2.12.1 · 94cda3c9](../../clients/reth_development.md) | 1 call frames; output `0x` | ⚠️ Differs | [Response](../../../evidence/2026-12-11/supplement/amsterdam-signed/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/amsterdam-signed/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "trace_rawTransaction",
  "params": [
    "0x04f8d4870c72dd9d5e883e808084773594008401c9c38094000000000000000000000000000000000000feed8080c0f863f861870c72dd9d5e883e948f5f2010035e665e196b022236f98b33de7c72ca8001a086efe70de8286f9e3d9bad6550292d2ad4bd156405a6c19e1f419a89c64d4d9ca028be8637693663c6ac33e1535474f8080199901a9bf080151790edc899fdd56580a0afcf90395cfd5f2ec1640a58acaaf8bf835b431ca3fab74d6c2ca30f6d357141a0774c73fa9f4e84fd61924ba5428a065173a1d85df6e44acd5e59baf7fc475a54",
    [
      "trace",
      "vmTrace"
    ]
  ]
}
```

**Besu · 26.12-develop · af034515** (`besu/v26.12-develop-af03451/linux-x86_64/openjdk-java-25`)

- [H10](../../decisions/H10.md): The signed execution budget is capped at 2^24 before intrinsic gas. A new EIP-7702 authority pays for its account and delegation before root entry, outside frame usage. record 0: expected {'action': {'gas': '0xff83b8', 'stateGasReservoir': '0xc66cda'}, 'result': {'gasUsed': '0x0', 'stateGasUsed': '0x0'}, 'subtraces': 0, 'traceAddress': [], 'type': 'call'}, got {'action': {'callType': 'call', 'from': '0x84e75c28348fb86acea1a93a39426d7d60f4cc46', 'gas': '0xff83b8', 'input': '0x', 'to': '0x000000000000000000000000000000000000feed', 'value': '0x0'}, 'result': {'gasUsed': '0x0', 'output': '0x'}, 'subtraces': 0, 'traceAddress': [], 'type': 'call'}

**Besu · 26.11.3 · 88978bb4** (`besu/v26.11.3/linux-x86_64/openjdk-java-25`)

- [H10](../../decisions/H10.md): The signed execution budget is capped at 2^24 before intrinsic gas. A new EIP-7702 authority pays for its account and delegation before root entry, outside frame usage. record 0: expected {'action': {'gas': '0xff83b8', 'stateGasReservoir': '0xc66cda'}, 'result': {'gasUsed': '0x0', 'stateGasUsed': '0x0'}, 'subtraces': 0, 'traceAddress': [], 'type': 'call'}, got {'action': {'callType': 'call', 'from': '0x84e75c28348fb86acea1a93a39426d7d60f4cc46', 'gas': '0xff83b8', 'input': '0x', 'to': '0x000000000000000000000000000000000000feed', 'value': '0x0'}, 'result': {'gasUsed': '0x0', 'output': '0x'}, 'subtraces': 0, 'traceAddress': [], 'type': 'call'}

**Erigon · 3.8.3 · 0c8ba465** (`3.8.3-0c8ba465`)

- [H10](../../decisions/H10.md): The signed execution budget is capped at 2^24 before intrinsic gas. A new EIP-7702 authority pays for its account and delegation before root entry, outside frame usage. record 0: expected {'action': {'gas': '0xff83b8', 'stateGasReservoir': '0xc66cda'}, 'result': {'gasUsed': '0x0', 'stateGasUsed': '0x0'}, 'subtraces': 0, 'traceAddress': [], 'type': 'call'}, got {'action': {'callType': 'call', 'from': '0x84e75c28348fb86acea1a93a39426d7d60f4cc46', 'gas': '0xff83b8', 'input': '0x', 'to': '0x000000000000000000000000000000000000feed', 'value': '0x0'}, 'result': {'gasUsed': '0x0', 'output': '0x', 'stateGasUsed': '0x0'}, 'subtraces': 0, 'traceAddress': [], 'type': 'call'}

**Nethermind · 2.4.0-preview · 167b641f** (`2.4.0-preview+167b641f`)

- [H10](../../decisions/H10.md): The signed execution budget is capped at 2^24 before intrinsic gas. A new EIP-7702 authority pays for its account and delegation before root entry, outside frame usage. record 0: expected {'action': {'gas': '0xff83b8', 'stateGasReservoir': '0xc66cda'}, 'result': {'gasUsed': '0x0', 'stateGasUsed': '0x0'}, 'subtraces': 0, 'traceAddress': [], 'type': 'call'}, got {'action': {'callType': 'call', 'from': '0x84e75c28348fb86acea1a93a39426d7d60f4cc46', 'gas': '0xff83b8', 'input': '0x', 'to': '0x000000000000000000000000000000000000feed', 'value': '0x0'}, 'result': {'gasUsed': '0x0', 'output': '0x'}, 'subtraces': 0, 'traceAddress': [], 'type': 'call'}

**Nethermind · 2.3.0 · 8b187c8c** (`2.3.0+8b187c8c`)

- [H10](../../decisions/H10.md): The signed execution budget is capped at 2^24 before intrinsic gas. A new EIP-7702 authority pays for its account and delegation before root entry, outside frame usage. record 0: expected {'action': {'gas': '0xff83b8', 'stateGasReservoir': '0xc66cda'}, 'result': {'gasUsed': '0x0', 'stateGasUsed': '0x0'}, 'subtraces': 0, 'traceAddress': [], 'type': 'call'}, got {'action': {'callType': 'call', 'from': '0x84e75c28348fb86acea1a93a39426d7d60f4cc46', 'gas': '0xff83b8', 'input': '0x', 'to': '0x000000000000000000000000000000000000feed', 'value': '0x0'}, 'result': {'gasUsed': '0x0', 'output': '0x'}, 'subtraces': 0, 'traceAddress': [], 'type': 'call'}

**Nimbus · 0.4.5 · e2f4acfe** (`Nimbus/v0.4.5-e2f4acfe/linux-amd64/Nim-2.2.14`)

- [H10](../../decisions/H10.md): The signed execution budget is capped at 2^24 before intrinsic gas. A new EIP-7702 authority pays for its account and delegation before root entry, outside frame usage. record 0: expected {'action': {'gas': '0xff83b8', 'stateGasReservoir': '0xc66cda'}, 'result': {'gasUsed': '0x0', 'stateGasUsed': '0x0'}, 'subtraces': 0, 'traceAddress': [], 'type': 'call'}, got {'action': {'callType': 'call', 'from': '0x84e75c28348fb86acea1a93a39426d7d60f4cc46', 'gas': '0xffa6e0', 'input': '0x', 'to': '0x000000000000000000000000000000000000feed', 'value': '0x0'}, 'result': {'gasUsed': '0x2328', 'output': '0x'}, 'subtraces': 0, 'traceAddress': [], 'type': 'call'}

**Reth · 2.12.1 · 94cda3c9** (`Reth Version: 2.12.1+94cda3c9`)

- [H10](../../decisions/H10.md): The signed execution budget is capped at 2^24 before intrinsic gas. A new EIP-7702 authority pays for its account and delegation before root entry, outside frame usage. record 0: expected {'action': {'gas': '0xff83b8', 'stateGasReservoir': '0xc66cda'}, 'result': {'gasUsed': '0x0', 'stateGasUsed': '0x0'}, 'subtraces': 0, 'traceAddress': [], 'type': 'call'}, got {'action': {'callType': 'call', 'from': '0x84e75c28348fb86acea1a93a39426d7d60f4cc46', 'gas': '0xff83b8', 'input': '0x', 'to': '0x000000000000000000000000000000000000feed', 'value': '0x0'}, 'result': {'gasUsed': '0x0', 'output': '0x'}, 'subtraces': 0, 'traceAddress': [], 'type': 'call'}

**Reth · 2.12.1 · 749867fe** (`Reth Version: 2.12.1+749867fe`)

- [H10](../../decisions/H10.md): The signed execution budget is capped at 2^24 before intrinsic gas. A new EIP-7702 authority pays for its account and delegation before root entry, outside frame usage. record 0: expected {'action': {'gas': '0xff83b8', 'stateGasReservoir': '0xc66cda'}, 'result': {'gasUsed': '0x0', 'stateGasUsed': '0x0'}, 'subtraces': 0, 'traceAddress': [], 'type': 'call'}, got {'action': {'callType': 'call', 'from': '0x84e75c28348fb86acea1a93a39426d7d60f4cc46', 'gas': '0xff83b8', 'input': '0x', 'to': '0x000000000000000000000000000000000000feed', 'value': '0x0'}, 'result': {'gasUsed': '0x0', 'output': '0x'}, 'subtraces': 0, 'traceAddress': [], 'type': 'call'}

</details>
