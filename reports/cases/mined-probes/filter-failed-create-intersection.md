# Filter failed create intersection

`trace_filter` · mined-probes · [All reports](../../README.md)

**What this checks:** A failed CREATE has no recipient side, so an intersection with its would-be address is empty.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.10.1 · 7c15a1dd](../../clients/anvil_release.md) | `[]` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/mined-probes/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/mined-probes/manifest.json) |
| [Anvil · 1.10.2-nightly · ff1ee578](../../clients/anvil_development.md) | `[]` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/mined-probes/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/mined-probes/manifest.json) |
| [Besu · 26.11.3 · 88978bb4](../../clients/besu_release.md) | `[]` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/mined-probes/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/mined-probes/manifest.json) |
| [Besu · 26.12-develop · affbd0b3](../../clients/besu_development.md) | `[]` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/mined-probes/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/mined-probes/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../clients/erigon_release.md) | `[]` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/mined-probes/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/mined-probes/manifest.json) |
| [Erigon · 3.10.0-dev · b7164237](../../clients/erigon_development.md) | `[]` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/mined-probes/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/mined-probes/manifest.json) |
| [Geth · 1.17.12-unstable · 91bc0a94](../../clients/go-ethereum_trace.md) | `[]` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/mined-probes/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/mined-probes/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | `[]` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/mined-probes/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/mined-probes/manifest.json) |
| [Nethermind · 2.4.0-preview · 7f868247](../../clients/nethermind_development.md) | `[]` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/mined-probes/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/mined-probes/manifest.json) |
| [Reth · 2.11.0 · b9abbcc1](../../clients/reth_release.md) | `[]` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/mined-probes/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/mined-probes/manifest.json) |
| [Reth · 2.11.0 · e8dbfd2f](../../clients/reth_development.md) | `[]` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/mined-probes/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/mined-probes/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "trace_filter",
  "params": [
    {
      "fromAddress": [
        "0x000000000000000000000000000000000000fac0"
      ],
      "fromBlock": "0x3",
      "toAddress": [
        "0xd8353791c13be48589d7247c3284625edca5aa72"
      ],
      "toBlock": "0x3"
    }
  ]
}
```

</details>
