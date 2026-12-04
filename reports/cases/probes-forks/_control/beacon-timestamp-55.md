# _control/beacon timestamp 55

`eth_getStorageAt` · probes-forks · [All reports](../../../README.md)

**What this checks:** State at block 55 predates block 56's beacon-root write: the timestamp slot reads zero.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.11.2 · 09b9e94d](../../../clients/besu_release.md) | `0x0000000000000000000000000000000000000000000000000000000000000000` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-03/h26-rewrite/probes-forks/observations.json.gz) · [Build/run](../../../../evidence/2026-12-03/h26-rewrite/probes-forks/manifest.json) |
| [Besu · 26.11-develop · f58f40e2](../../../clients/besu_development.md) | `0x0000000000000000000000000000000000000000000000000000000000000000` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-03/h26-rewrite/probes-forks/observations.json.gz) · [Build/run](../../../../evidence/2026-12-03/h26-rewrite/probes-forks/manifest.json) |
| [Erigon · 3.8.2 · 8a3f3b2c](../../../clients/erigon_release.md) | `0x0000000000000000000000000000000000000000000000000000000000000000` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-03/h26-rewrite/probes-forks/observations.json.gz) · [Build/run](../../../../evidence/2026-12-03/h26-rewrite/probes-forks/manifest.json) |
| [Erigon · 3.9.0-dev · e91aca7f](../../../clients/erigon_development.md) | `0x0000000000000000000000000000000000000000000000000000000000000000` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-03/h26-rewrite/probes-forks/observations.json.gz) · [Build/run](../../../../evidence/2026-12-03/h26-rewrite/probes-forks/manifest.json) |
| [Geth draft fork · 1.17.11-unstable · edbd5f17](../../../clients/go-ethereum_trace.md) | `0x0000000000000000000000000000000000000000000000000000000000000000` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-03/h26-rewrite/probes-forks/observations.json.gz) · [Build/run](../../../../evidence/2026-12-03/h26-rewrite/probes-forks/manifest.json) |
| [Nethermind · 2.2.2 · be201120](../../../clients/nethermind_release.md) | `0x0000000000000000000000000000000000000000000000000000000000000000` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-03/h26-rewrite/probes-forks/observations.json.gz) · [Build/run](../../../../evidence/2026-12-03/h26-rewrite/probes-forks/manifest.json) |
| [Nethermind · 2.4.0-preview · e2f069a6](../../../clients/nethermind_development.md) | `0x0000000000000000000000000000000000000000000000000000000000000000` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-03/h26-rewrite/probes-forks/observations.json.gz) · [Build/run](../../../../evidence/2026-12-03/h26-rewrite/probes-forks/manifest.json) |
| [Reth · 2.11.0 · b9abbcc1](../../../clients/reth_release.md) | `0x0000000000000000000000000000000000000000000000000000000000000000` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-03/h26-rewrite/probes-forks/observations.json.gz) · [Build/run](../../../../evidence/2026-12-03/h26-rewrite/probes-forks/manifest.json) |
| [Reth · 2.11.0 · 7f5e740c](../../../clients/reth_development.md) | `0x0000000000000000000000000000000000000000000000000000000000000000` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-03/h26-rewrite/probes-forks/observations.json.gz) · [Build/run](../../../../evidence/2026-12-03/h26-rewrite/probes-forks/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "eth_getStorageAt",
  "params": [
    "0x000F3df6D732807Ef1319fB7B8bB8522d0Beac02",
    "0x230",
    "0x37"
  ]
}
```

</details>
