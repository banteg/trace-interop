# System beacon 56 8751

`eth_getStorageAt` · fork-followup · [All reports](../../README.md)

**What this checks:** Historical beacon-root storage excludes the following block system update.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.12.1 · fd5c6b04](../../clients/besu_release.md) | `0x83472eda6eb475906aeeb7f09e757ba9f6663b9f6a5bf8611d6306f677f67ebd` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/fork-followup/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/fork-followup/manifest.json) |
| [Besu · 26.12-develop · 7c0b3058](../../clients/besu_development.md) | `0x83472eda6eb475906aeeb7f09e757ba9f6663b9f6a5bf8611d6306f677f67ebd` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/fork-followup/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/fork-followup/manifest.json) |
| [Erigon · 3.9.0 · f18cfaa3](../../clients/erigon_release.md) | `0x83472eda6eb475906aeeb7f09e757ba9f6663b9f6a5bf8611d6306f677f67ebd` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/fork-followup/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/fork-followup/manifest.json) |
| [Erigon · 3.10.0-dev · 06e6448f](../../clients/erigon_development.md) | `0x83472eda6eb475906aeeb7f09e757ba9f6663b9f6a5bf8611d6306f677f67ebd` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/fork-followup/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/fork-followup/manifest.json) |
| [Geth · 1.17.12-stable · d3ba1c85](../../clients/go-ethereum_release.md) | `0x83472eda6eb475906aeeb7f09e757ba9f6663b9f6a5bf8611d6306f677f67ebd` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/fork-followup/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/fork-followup/manifest.json) |
| [Geth · 1.17.13-unstable · 9c1288ed](../../clients/go-ethereum_trace.md) | `0x83472eda6eb475906aeeb7f09e757ba9f6663b9f6a5bf8611d6306f677f67ebd` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/fork-followup/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/fork-followup/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | `0x83472eda6eb475906aeeb7f09e757ba9f6663b9f6a5bf8611d6306f677f67ebd` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/fork-followup/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/fork-followup/manifest.json) |
| [Nethermind · 2.4.0-preview · e891d126](../../clients/nethermind_development.md) | `0x83472eda6eb475906aeeb7f09e757ba9f6663b9f6a5bf8611d6306f677f67ebd` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/fork-followup/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/fork-followup/manifest.json) |
| [Nimbus · 0.4.5 · 0ccd0218](../../clients/nimbus-el_development.md) | `0x83472eda6eb475906aeeb7f09e757ba9f6663b9f6a5bf8611d6306f677f67ebd` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/fork-followup/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/fork-followup/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | `0x83472eda6eb475906aeeb7f09e757ba9f6663b9f6a5bf8611d6306f677f67ebd` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/fork-followup/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/fork-followup/manifest.json) |
| [Reth · 2.12.1 · 9932dde7](../../clients/reth_development.md) | `0x83472eda6eb475906aeeb7f09e757ba9f6663b9f6a5bf8611d6306f677f67ebd` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/fork-followup/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/fork-followup/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "eth_getStorageAt",
  "params": [
    "0x000F3df6D732807Ef1319fB7B8bB8522d0Beac02",
    "0x222f",
    "0x38"
  ]
}
```

</details>
