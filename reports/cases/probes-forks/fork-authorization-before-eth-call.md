# Fork authorization before eth call

`eth_call` · probes-forks · [All reports](../../README.md)

**What this checks:** The authorization fields at block 59, before Prague (block 60) name a feature not active at the selected block, so the call is rejected (-32003 recommended).

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.12.1 · fd5c6b04](../../clients/besu_release.md) | RPC error `-32602` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |
| [Besu · 26.12-develop · 7c0b3058](../../clients/besu_development.md) | RPC error `-32602` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |
| [Erigon · 3.9.0 · f18cfaa3](../../clients/erigon_release.md) | RPC error `-32000` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |
| [Erigon · 3.10.0-dev · 06e6448f](../../clients/erigon_development.md) | RPC error `-32000` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |
| [Geth · 1.17.12-stable · d3ba1c85](../../clients/go-ethereum_release.md) | RPC error `-32000` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |
| [Geth · 1.17.13-unstable · 9c1288ed](../../clients/go-ethereum_trace.md) | RPC error `-32000` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | RPC error `-32000` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |
| [Nethermind · 2.4.0-preview · e891d126](../../clients/nethermind_development.md) | RPC error `-32000` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |
| [Nimbus · 0.4.5 · 0ccd0218](../../clients/nimbus-el_development.md) | RPC error `-32000` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | RPC error `-32000` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |
| [Reth · 2.12.1 · 9932dde7](../../clients/reth_development.md) | RPC error `-32000` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "eth_call",
  "params": [
    {
      "authorizationList": [
        {
          "address": "0x00000000000000000000000000000000000000ee",
          "chainId": "0xc72dd9d5e883e",
          "nonce": "0x0",
          "r": "0x86af3a52abd32c04ce6704ee2710dab8447f7af79930e97d893a2ec773c02964",
          "s": "0x4043b2933aefee93438b1a0599d16ee5f806844140a43d4883e5a2f99423862b",
          "yParity": "0x1"
        }
      ],
      "data": "0x",
      "from": "0x7435ed30a8b4aeb0877cef0c6e8cffe834eb865f",
      "gas": "0x186a0",
      "maxFeePerGas": "0x0",
      "maxPriorityFeePerGas": "0x0",
      "to": "0x00000000000000000000000000000000000000ee"
    },
    "0x3b"
  ]
}
```

**Besu · 26.12-develop · 7c0b3058** (`besu/v26.12-develop-7c0b305/linux-x86_64/openjdk-java-25`)

- [H14](../../decisions/H14.md): The authorization fields at block 59, before Prague (block 60) name a feature not active at the selected block, so the call is rejected (-32003 recommended). eth_call parity control for fork-authorization-before. Observed: Observed rpc_error -32602: Invalid transaction type (Transaction type DELEGATE_CODE is invalid, accepted transaction types are [EIP1559, FRONTIER,  (-32003 recommended)

**Besu · 26.12.1 · fd5c6b04** (`besu/v26.12.1/linux-x86_64/openjdk-java-25`)

- [H14](../../decisions/H14.md): The authorization fields at block 59, before Prague (block 60) name a feature not active at the selected block, so the call is rejected (-32003 recommended). eth_call parity control for fork-authorization-before. Observed: Observed rpc_error -32602: Invalid transaction type (Transaction type DELEGATE_CODE is invalid, accepted transaction types are [BLOB, EIP1559, FRON (-32003 recommended)

**Erigon · 3.10.0-dev · 06e6448f** (`3.10.0-dev-06e6448f`)

- [H14](../../decisions/H14.md): The authorization fields at block 59, before Prague (block 60) name a feature not active at the selected block, so the call is rejected (-32003 recommended). eth_call parity control for fork-authorization-before. Observed: Observed rpc_error -32000: SetCode transaction not allowed before Prague fork (-32003 recommended)

**Erigon · 3.9.0 · f18cfaa3** (`3.9.0-f18cfaa3`)

- [H14](../../decisions/H14.md): The authorization fields at block 59, before Prague (block 60) name a feature not active at the selected block, so the call is rejected (-32003 recommended). eth_call parity control for fork-authorization-before. Observed: Observed rpc_error -32000: SetCode transaction not allowed before Prague fork (-32003 recommended)

**Geth · 1.17.12-stable · d3ba1c85** (`Geth/v1.17.12-stable-d3ba1c85/linux-amd64/go1.27.5`)

- [H14](../../decisions/H14.md): The authorization fields at block 59, before Prague (block 60) name a feature not active at the selected block, so the call is rejected (-32003 recommended). eth_call parity control for fork-authorization-before. Observed: Observed rpc_error -32000: err: transaction type not supported: setcode tx (sender 0x7435ed30A8b4AEb0877CEf0c6E8cFFe834eb865f) (supplied gas 100000 (-32003 recommended)

**Geth · 1.17.13-unstable · 9c1288ed** (`Geth/v1.17.13-unstable-9c1288ed-2026-12-23/linux-amd64/go1.26.1`)

- [H14](../../decisions/H14.md): The authorization fields at block 59, before Prague (block 60) name a feature not active at the selected block, so the call is rejected (-32003 recommended). eth_call parity control for fork-authorization-before. Observed: Observed rpc_error -32000: err: transaction type not supported: setcode tx (sender 0x7435ed30A8b4AEb0877CEf0c6E8cFFe834eb865f) (supplied gas 100000 (-32003 recommended)

**Nethermind · 2.4.0-preview · e891d126** (`2.4.0-preview+e891d126`)

- [H14](../../decisions/H14.md): The authorization fields at block 59, before Prague (block 60) name a feature not active at the selected block, so the call is rejected (-32003 recommended). eth_call parity control for fork-authorization-before. Observed: Observed rpc_error -32000: InvalidTxType: Transaction type in Custom is not supported. (-32003 recommended)

**Nethermind · 2.3.0 · 8b187c8c** (`2.3.0+8b187c8c`)

- [H14](../../decisions/H14.md): The authorization fields at block 59, before Prague (block 60) name a feature not active at the selected block, so the call is rejected (-32003 recommended). eth_call parity control for fork-authorization-before. Observed: Observed rpc_error -32000: InvalidTxType: Transaction type in Custom is not supported. (-32003 recommended)

**Nimbus · 0.4.5 · 0ccd0218** (`Nimbus/v0.4.5-0ccd0218/linux-amd64/Nim-2.4.4`)

- [H14](../../decisions/H14.md): The authorization fields at block 59, before Prague (block 60) name a feature not active at the selected block, so the call is rejected (-32003 recommended). eth_call parity control for fork-authorization-before. Observed: Observed rpc_error -32000: rpcCallEvm error: authorizationList field before Prague (-32003 recommended)

**Reth · 2.12.1 · 9932dde7** (`Reth Version: 2.12.1+9932dde7`)

- [H14](../../decisions/H14.md): The authorization fields at block 59, before Prague (block 60) name a feature not active at the selected block, so the call is rejected (-32003 recommended). eth_call parity control for fork-authorization-before. Observed: Observed rpc_error -32000: transaction type not supported (-32003 recommended)

**Reth · 2.12.1 · 749867fe** (`Reth Version: 2.12.1+749867fe`)

- [H14](../../decisions/H14.md): The authorization fields at block 59, before Prague (block 60) name a feature not active at the selected block, so the call is rejected (-32003 recommended). eth_call parity control for fork-authorization-before. Observed: Observed rpc_error -32000: transaction type not supported (-32003 recommended)

</details>
