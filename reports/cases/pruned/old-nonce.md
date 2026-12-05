# Old nonce

`eth_getTransactionCount` · pruned · [All reports](../../README.md)

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Reth · 2.11.0 · b9abbcc1](../../clients/reth_release.md) | RPC error `4444` | ⚪ Not assessed | [Response](../../../evidence/2026-12-05/eval/pruned/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/pruned/manifest.json) |
| [Reth · 2.11.0 · e8dbfd2f](../../clients/reth_development.md) | RPC error `4444` | ⚪ Not assessed | [Response](../../../evidence/2026-12-05/eval/pruned/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/pruned/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "eth_getTransactionCount",
  "params": [
    "0x7435ed30a8b4aeb0877cef0c6e8cffe834eb865f",
    "0x2"
  ]
}
```

</details>
