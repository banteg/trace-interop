# Filter earliest

`trace_filter` · filter-tags · [All reports](../../README.md)

**What this checks:** Resolve earliest consistently and return its ordered canonical transaction roots. Failed frames have an error string; an exceptional halt carries result null. A REVERT frame keeps result {gasUsed, output}; a reverted CREATE has no address or code. Reward and SELFDESTRUCT records carry result null. Reward records carry null transactionHash and transactionPosition.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.11.0 · a8548715](../../clients/anvil_release.md) | RPC error `-32602` | ⚠️ Differs | [Response](../../../evidence/2026-12-23/eval/filter-tags/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/filter-tags/manifest.json) |
| [Anvil · 1.11.0-nightly · e0d6316a](../../clients/anvil_development.md) | RPC error `-32602` | ⚠️ Differs | [Response](../../../evidence/2026-12-23/eval/filter-tags/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/filter-tags/manifest.json) |
| [Besu · 26.12.1 · fd5c6b04](../../clients/besu_release.md) | 18 records | ⚠️ Differs; ⚠️ result shape differs | [Response](../../../evidence/2026-12-23/eval/filter-tags/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/filter-tags/manifest.json) |
| [Besu · 26.12-develop · 7c0b3058](../../clients/besu_development.md) | 18 records | ⚠️ Differs; ⚠️ result shape differs | [Response](../../../evidence/2026-12-23/eval/filter-tags/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/filter-tags/manifest.json) |
| [Erigon · 3.9.0 · f18cfaa3](../../clients/erigon_release.md) | 16 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/filter-tags/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/filter-tags/manifest.json) |
| [Erigon · 3.10.0-dev · 06e6448f](../../clients/erigon_development.md) | 16 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/filter-tags/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/filter-tags/manifest.json) |
| [Geth · 1.17.12-stable · d3ba1c85](../../clients/go-ethereum_release.md) | 16 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/filter-tags/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/filter-tags/manifest.json) |
| [Geth · 1.17.13-unstable · 9c1288ed](../../clients/go-ethereum_trace.md) | 16 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/filter-tags/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/filter-tags/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | 16 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/filter-tags/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/filter-tags/manifest.json) |
| [Nethermind · 2.4.0-preview · e891d126](../../clients/nethermind_development.md) | 16 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/filter-tags/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/filter-tags/manifest.json) |
| [Nimbus · 0.4.5 · 0ccd0218](../../clients/nimbus-el_development.md) | 16 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/filter-tags/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/filter-tags/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | RPC error `-32602` | ⚠️ Differs | [Response](../../../evidence/2026-12-23/eval/filter-tags/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/filter-tags/manifest.json) |
| [Reth · 2.12.1 · 9932dde7](../../clients/reth_development.md) | RPC error `-32602` | ⚠️ Differs | [Response](../../../evidence/2026-12-23/eval/filter-tags/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/filter-tags/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "trace_filter",
  "params": [
    {
      "fromBlock": "earliest",
      "toBlock": "0x2"
    }
  ]
}
```

**Anvil · 1.11.0-nightly · e0d6316a** (`anvil Version: 1.11.0-nightly+e0d6316a`)

- [H32](../../decisions/H32.md): Resolve earliest consistently and return its ordered canonical transaction roots. earliest is available at 0x0. Got rpc_error {'code': -32602, 'message': 'invalid value: string "earliest", expected a 8 byte hex string'}.

**Anvil · 1.11.0 · a8548715** (`anvil Version: 1.11.0+a8548715`)

- [H32](../../decisions/H32.md): Resolve earliest consistently and return its ordered canonical transaction roots. earliest is available at 0x0. Got rpc_error {'code': -32602, 'message': 'invalid value: string "earliest", expected a 8 byte hex string'}.

**Besu · 26.12-develop · 7c0b3058** (`besu/v26.12-develop-7c0b305/linux-x86_64/openjdk-java-25`)

- [H09](../../decisions/H09.md): A REVERT frame keeps result {gasUsed, output}; a reverted CREATE has no address or code. First at traceAddress []: error 'Reverted', result omitted.
- Result shape at `4`: {'action': {'callType': 'call', 'from': '0x7435ed30a8b4aeb0877cef0c6e8cffe834eb865f', 'gas': '0x13488', 'input': '0x01', 'to': '0x9dcd17433742f4c0ca53122ab541d0ba67fc27d3', 'value': '0x0'}, 'blockHash': '0xf5de2a84c954882baa45ac90c79baa2a966ddf7d8ea14d8a87e1e17c449d123e', 'blockNumber': 2, 'error':
- Result shape at `7`: {'action': {'callType': 'call', 'from': '0x9dcd17433742f4c0ca53122ab541d0ba67fc27d0', 'gas': '0xea60', 'input': '0x0000000000000000000000000000000000000000000000000000000000000001', 'to': '0x9dcd17433742f4c0ca53122ab541d0ba67fc27d3', 'value': '0x0'}, 'blockHash': '0xf5de2a84c954882baa45ac90c79baa2a9
- Result shape at `9`: {'action': {'callType': 'staticcall', 'from': '0x9dcd17433742f4c0ca53122ab541d0ba67fc27d0', 'gas': '0xea60', 'input': '0x', 'to': '0x7dcd17433742f4c0ca53122ab541d0ba67fc27df', 'value': '0x0'}, 'blockHash': '0xf5de2a84c954882baa45ac90c79baa2a966ddf7d8ea14d8a87e1e17c449d123e', 'blockNumber': 2, 'error

**Besu · 26.12.1 · fd5c6b04** (`besu/v26.12.1/linux-x86_64/openjdk-java-25`)

- [H09](../../decisions/H09.md): A REVERT frame keeps result {gasUsed, output}; a reverted CREATE has no address or code. First at traceAddress []: error 'Reverted', result omitted.
- Result shape at `4`: {'action': {'callType': 'call', 'from': '0x7435ed30a8b4aeb0877cef0c6e8cffe834eb865f', 'gas': '0x13488', 'input': '0x01', 'to': '0x9dcd17433742f4c0ca53122ab541d0ba67fc27d3', 'value': '0x0'}, 'blockHash': '0xf5de2a84c954882baa45ac90c79baa2a966ddf7d8ea14d8a87e1e17c449d123e', 'blockNumber': 2, 'error':
- Result shape at `7`: {'action': {'callType': 'call', 'from': '0x9dcd17433742f4c0ca53122ab541d0ba67fc27d0', 'gas': '0xea60', 'input': '0x0000000000000000000000000000000000000000000000000000000000000001', 'to': '0x9dcd17433742f4c0ca53122ab541d0ba67fc27d3', 'value': '0x0'}, 'blockHash': '0xf5de2a84c954882baa45ac90c79baa2a9
- Result shape at `9`: {'action': {'callType': 'staticcall', 'from': '0x9dcd17433742f4c0ca53122ab541d0ba67fc27d0', 'gas': '0xea60', 'input': '0x', 'to': '0x7dcd17433742f4c0ca53122ab541d0ba67fc27df', 'value': '0x0'}, 'blockHash': '0xf5de2a84c954882baa45ac90c79baa2a966ddf7d8ea14d8a87e1e17c449d123e', 'blockNumber': 2, 'error

**Reth · 2.12.1 · 9932dde7** (`Reth Version: 2.12.1+9932dde7`)

- [H32](../../decisions/H32.md): Resolve earliest consistently and return its ordered canonical transaction roots. earliest is available at 0x0. Got rpc_error {'code': -32602, 'message': 'invalid value: string "earliest", expected a 8 byte hex string at line 1 column 24'}.

**Reth · 2.12.1 · 749867fe** (`Reth Version: 2.12.1+749867fe`)

- [H32](../../decisions/H32.md): Resolve earliest consistently and return its ordered canonical transaction roots. earliest is available at 0x0. Got rpc_error {'code': -32602, 'message': 'invalid value: string "earliest", expected a 8 byte hex string at line 1 column 24'}.

</details>
