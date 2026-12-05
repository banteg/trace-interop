# Withdrawal filter 52

`trace_filter` · fork-followup · [All reports](../../README.md)

**What this checks:** Filter the anchored canonical inventory before applying after/count, including count zero and past-end pages. The declared PoS range contains no synthetic PoW reward records, including withdrawal blocks.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.11.3 · 88978bb4](../../clients/besu_release.md) | `[]` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/fork-followup/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/fork-followup/manifest.json) |
| [Besu · 26.12-develop · affbd0b3](../../clients/besu_development.md) | `[]` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/fork-followup/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/fork-followup/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../clients/erigon_release.md) | `[]` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/fork-followup/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/fork-followup/manifest.json) |
| [Erigon · 3.10.0-dev · b7164237](../../clients/erigon_development.md) | `[]` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/fork-followup/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/fork-followup/manifest.json) |
| [Geth · 1.17.12-unstable · 91bc0a94](../../clients/go-ethereum_trace.md) | `[]` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/fork-followup/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/fork-followup/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | `[]` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/fork-followup/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/fork-followup/manifest.json) |
| [Nethermind · 2.4.0-preview · 7f868247](../../clients/nethermind_development.md) | `[]` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/fork-followup/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/fork-followup/manifest.json) |
| [Reth · 2.11.0 · b9abbcc1](../../clients/reth_release.md) | `[]` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/fork-followup/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/fork-followup/manifest.json) |
| [Reth · 2.11.0 · e8dbfd2f](../../clients/reth_development.md) | `[]` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/fork-followup/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/fork-followup/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "trace_filter",
  "params": [
    {
      "fromBlock": "0x34",
      "toBlock": "0x34",
      "toAddress": [
        "0x717f8aa2b982bee0e29f573d31df288663e1ce16"
      ]
    }
  ]
}
```

</details>
