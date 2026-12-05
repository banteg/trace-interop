# Filter null fromblock

`trace_filter` · probes-forks · [All reports](../../README.md)

**What this checks:** Reward and SELFDESTRUCT records carry result null. Reward records carry null transactionHash and transactionPosition. A null fromBlock is omitted, so it resolves to the same latest head.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.11.3 · 88978bb4](../../clients/besu_release.md) | 3 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/probes-forks/manifest.json) |
| [Besu · 26.12-develop · affbd0b3](../../clients/besu_development.md) | 3 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/probes-forks/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../clients/erigon_release.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/probes-forks/manifest.json) |
| [Erigon · 3.10.0-dev · b7164237](../../clients/erigon_development.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/probes-forks/manifest.json) |
| [Geth · 1.17.12-unstable · 91bc0a94](../../clients/go-ethereum_trace.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/probes-forks/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/probes-forks/manifest.json) |
| [Nethermind · 2.4.0-preview · 7f868247](../../clients/nethermind_development.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/probes-forks/manifest.json) |
| [Reth · 2.11.0 · b9abbcc1](../../clients/reth_release.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/probes-forks/manifest.json) |
| [Reth · 2.11.0 · e8dbfd2f](../../clients/reth_development.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/probes-forks/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "trace_filter",
  "params": [
    {
      "fromBlock": null,
      "toBlock": "0x48"
    }
  ]
}
```

</details>
