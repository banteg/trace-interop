# Filter finalized

`trace_filter` · filter-tags · [All reports](../../README.md)

**What this checks:** Resolve finalized consistently and return its ordered canonical transaction roots. Reward and SELFDESTRUCT records carry result null. Reward records carry null transactionHash and transactionPosition.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.11.0 · a8548715](../../clients/anvil_release.md) | RPC error `-32602` | ⚠️ Differs | [Response](../../../evidence/2026-12-23/eval/filter-tags/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/filter-tags/manifest.json) |
| [Anvil · 1.11.0-nightly · e0d6316a](../../clients/anvil_development.md) | RPC error `-32602` | ⚠️ Differs | [Response](../../../evidence/2026-12-23/eval/filter-tags/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/filter-tags/manifest.json) |
| [Besu · 26.12.1 · fd5c6b04](../../clients/besu_release.md) | 4 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/filter-tags/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/filter-tags/manifest.json) |
| [Besu · 26.12-develop · 7c0b3058](../../clients/besu_development.md) | 4 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/filter-tags/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/filter-tags/manifest.json) |
| [Erigon · 3.9.0 · f18cfaa3](../../clients/erigon_release.md) | 3 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/filter-tags/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/filter-tags/manifest.json) |
| [Erigon · 3.10.0-dev · 06e6448f](../../clients/erigon_development.md) | 3 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/filter-tags/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/filter-tags/manifest.json) |
| [Geth · 1.17.12-stable · d3ba1c85](../../clients/go-ethereum_release.md) | 3 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/filter-tags/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/filter-tags/manifest.json) |
| [Geth · 1.17.13-unstable · 9c1288ed](../../clients/go-ethereum_trace.md) | 3 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/filter-tags/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/filter-tags/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | 3 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/filter-tags/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/filter-tags/manifest.json) |
| [Nethermind · 2.4.0-preview · e891d126](../../clients/nethermind_development.md) | 3 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/filter-tags/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/filter-tags/manifest.json) |
| [Nimbus · 0.4.5 · 0ccd0218](../../clients/nimbus-el_development.md) | 3 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/filter-tags/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/filter-tags/manifest.json) |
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
      "fromBlock": "finalized",
      "toBlock": "finalized"
    }
  ]
}
```

**Anvil · 1.11.0-nightly · e0d6316a** (`anvil Version: 1.11.0-nightly+e0d6316a`)

- [H32](../../decisions/H32.md): Resolve finalized consistently and return its ordered canonical transaction roots. finalized is available at 0x0. Got rpc_error {'code': -32602, 'message': 'invalid value: string "finalized", expected a 8 byte hex string'}.

**Anvil · 1.11.0 · a8548715** (`anvil Version: 1.11.0+a8548715`)

- [H32](../../decisions/H32.md): Resolve finalized consistently and return its ordered canonical transaction roots. finalized is available at 0x0. Got rpc_error {'code': -32602, 'message': 'invalid value: string "finalized", expected a 8 byte hex string'}.

**Reth · 2.12.1 · 9932dde7** (`Reth Version: 2.12.1+9932dde7`)

- [H32](../../decisions/H32.md): Resolve finalized consistently and return its ordered canonical transaction roots. finalized is available at 0x1c. Got rpc_error {'code': -32602, 'message': 'invalid value: string "finalized", expected a 8 byte hex string at line 1 column 25'}.

**Reth · 2.12.1 · 749867fe** (`Reth Version: 2.12.1+749867fe`)

- [H32](../../decisions/H32.md): Resolve finalized consistently and return its ordered canonical transaction roots. finalized is available at 0x1c. Got rpc_error {'code': -32602, 'message': 'invalid value: string "finalized", expected a 8 byte hex string at line 1 column 25'}.

</details>
