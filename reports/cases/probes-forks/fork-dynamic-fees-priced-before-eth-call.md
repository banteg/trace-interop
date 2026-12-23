# Fork dynamic fees priced before eth call

`eth_call` · probes-forks · [All reports](../../README.md)

**What this checks:** Dynamic fee fields at block 35, before London (block 36), name a feature not active at the selected block, so the call is rejected (-32003 recommended), never run with the fees ignored or reinterpreted.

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
      "data": "0x3a60005260206000f3",
      "from": "0x7435ed30a8b4aeb0877cef0c6e8cffe834eb865f",
      "gas": "0x186a0",
      "maxFeePerGas": "0x77359400",
      "maxPriorityFeePerGas": "0x3b9aca00"
    },
    "0x23"
  ]
}
```

**Besu · 26.12-develop · 7c0b3058** (`besu/v26.12-develop-7c0b305/linux-x86_64/openjdk-java-25`)

- [H14](../../decisions/H14.md): Dynamic fee fields at block 35, before London (block 36), name a feature not active at the selected block, so the call is rejected (-32003 recommended), never run with the fees ignored or reinterpreted. eth_call parity control for fork-dynamic-fees-priced-before. Observed: Observed rpc_error -32602: Invalid transaction type (Transaction type EIP1559 is invalid, accepted transaction types are [FRONTIER, ACCESS_LIST]) (-32003 recommended)

**Besu · 26.12.1 · fd5c6b04** (`besu/v26.12.1/linux-x86_64/openjdk-java-25`)

- [H14](../../decisions/H14.md): Dynamic fee fields at block 35, before London (block 36), name a feature not active at the selected block, so the call is rejected (-32003 recommended), never run with the fees ignored or reinterpreted. eth_call parity control for fork-dynamic-fees-priced-before. Observed: Observed rpc_error -32602: Invalid transaction type (Transaction type EIP1559 is invalid, accepted transaction types are [FRONTIER, ACCESS_LIST]) (-32003 recommended)

**Erigon · 3.10.0-dev · 06e6448f** (`3.10.0-dev-06e6448f`)

- [H14](../../decisions/H14.md): Dynamic fee fields at block 35, before London (block 36), name a feature not active at the selected block, so the call is rejected (-32003 recommended), never run with the fees ignored or reinterpreted. eth_call parity control for fork-dynamic-fees-priced-before. Observed: Observed rpc_error -32000: eip-1559 transactions require London (-32003 recommended)

**Erigon · 3.9.0 · f18cfaa3** (`3.9.0-f18cfaa3`)

- [H14](../../decisions/H14.md): Dynamic fee fields at block 35, before London (block 36), name a feature not active at the selected block, so the call is rejected (-32003 recommended), never run with the fees ignored or reinterpreted. eth_call parity control for fork-dynamic-fees-priced-before. Observed: Observed rpc_error -32000: eip-1559 transactions require London (-32003 recommended)

**Geth · 1.17.12-stable · d3ba1c85** (`Geth/v1.17.12-stable-d3ba1c85/linux-amd64/go1.27.5`)

- [H14](../../decisions/H14.md): Dynamic fee fields at block 35, before London (block 36), name a feature not active at the selected block, so the call is rejected (-32003 recommended), never run with the fees ignored or reinterpreted. eth_call parity control for fork-dynamic-fees-priced-before. Observed: Observed rpc_error -32000: maxFeePerGas and maxPriorityFeePerGas are not valid before London is active (-32003 recommended)

**Geth · 1.17.13-unstable · 9c1288ed** (`Geth/v1.17.13-unstable-9c1288ed-2026-12-23/linux-amd64/go1.26.1`)

- [H14](../../decisions/H14.md): Dynamic fee fields at block 35, before London (block 36), name a feature not active at the selected block, so the call is rejected (-32003 recommended), never run with the fees ignored or reinterpreted. eth_call parity control for fork-dynamic-fees-priced-before. Observed: Observed rpc_error -32000: maxFeePerGas and maxPriorityFeePerGas are not valid before London is active (-32003 recommended)

**Nethermind · 2.4.0-preview · e891d126** (`2.4.0-preview+e891d126`)

- [H14](../../decisions/H14.md): Dynamic fee fields at block 35, before London (block 36), name a feature not active at the selected block, so the call is rejected (-32003 recommended), never run with the fees ignored or reinterpreted. eth_call parity control for fork-dynamic-fees-priced-before. Observed: Observed rpc_error -32000: InvalidTxType: Transaction type in Custom is not supported. (-32003 recommended)

**Nethermind · 2.3.0 · 8b187c8c** (`2.3.0+8b187c8c`)

- [H14](../../decisions/H14.md): Dynamic fee fields at block 35, before London (block 36), name a feature not active at the selected block, so the call is rejected (-32003 recommended), never run with the fees ignored or reinterpreted. eth_call parity control for fork-dynamic-fees-priced-before. Observed: Observed rpc_error -32000: InvalidTxType: Transaction type in Custom is not supported. (-32003 recommended)

**Nimbus · 0.4.5 · 0ccd0218** (`Nimbus/v0.4.5-0ccd0218/linux-amd64/Nim-2.4.4`)

- [H14](../../decisions/H14.md): Dynamic fee fields at block 35, before London (block 36), name a feature not active at the selected block, so the call is rejected (-32003 recommended), never run with the fees ignored or reinterpreted. eth_call parity control for fork-dynamic-fees-priced-before. Observed: Observed rpc_error -32000: rpcCallEvm error: maxFeePerGas or maxPriorityFeePerGas field before London (-32003 recommended)

**Reth · 2.12.1 · 9932dde7** (`Reth Version: 2.12.1+9932dde7`)

- [H14](../../decisions/H14.md): Dynamic fee fields at block 35, before London (block 36), name a feature not active at the selected block, so the call is rejected (-32003 recommended), never run with the fees ignored or reinterpreted. eth_call parity control for fork-dynamic-fees-priced-before. Observed: Observed rpc_error -32000: transaction type not supported (-32003 recommended)

**Reth · 2.12.1 · 749867fe** (`Reth Version: 2.12.1+749867fe`)

- [H14](../../decisions/H14.md): Dynamic fee fields at block 35, before London (block 36), name a feature not active at the selected block, so the call is rejected (-32003 recommended), never run with the fees ignored or reinterpreted. eth_call parity control for fork-dynamic-fees-priced-before. Observed: Observed rpc_error -32000: transaction type not supported (-32003 recommended)

</details>
