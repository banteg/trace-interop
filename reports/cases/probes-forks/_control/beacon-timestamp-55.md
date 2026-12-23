# _control/beacon timestamp 55

`eth_getStorageAt` · probes-forks · [All reports](../../../README.md)

**What this checks:** State at block 55 predates block 56's beacon-root write: the timestamp slot reads zero.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.12.1 · fd5c6b04](../../../clients/besu_release.md) | `0x0000000000000000000000000000000000000000000000000000000000000000` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |
| [Besu · 26.12-develop · 7c0b3058](../../../clients/besu_development.md) | `0x0000000000000000000000000000000000000000000000000000000000000000` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |
| [Erigon · 3.9.0 · f18cfaa3](../../../clients/erigon_release.md) | `0x0000000000000000000000000000000000000000000000000000000000000000` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |
| [Erigon · 3.10.0-dev · 06e6448f](../../../clients/erigon_development.md) | `0x0000000000000000000000000000000000000000000000000000000000000000` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |
| [Geth · 1.17.12-stable · d3ba1c85](../../../clients/go-ethereum_release.md) | `0x0000000000000000000000000000000000000000000000000000000000000000` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |
| [Geth · 1.17.13-unstable · 9c1288ed](../../../clients/go-ethereum_trace.md) | `0x0000000000000000000000000000000000000000000000000000000000000000` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../../clients/nethermind_release.md) | `0x0000000000000000000000000000000000000000000000000000000000000000` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |
| [Nethermind · 2.4.0-preview · e891d126](../../../clients/nethermind_development.md) | `0x0000000000000000000000000000000000000000000000000000000000000000` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |
| [Nimbus · 0.4.5 · 0ccd0218](../../../clients/nimbus-el_development.md) | `0x0000000000000000000000000000000000000000000000000000000000000000` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../../clients/reth_release.md) | `0x0000000000000000000000000000000000000000000000000000000000000000` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |
| [Reth · 2.12.1 · 9932dde7](../../../clients/reth_development.md) | `0x0000000000000000000000000000000000000000000000000000000000000000` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |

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
