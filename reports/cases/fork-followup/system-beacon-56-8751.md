# System beacon 56 8751

`eth_getStorageAt` · fork-followup · [All reports](../../README.md)

**What this checks:** Historical beacon-root storage excludes the following block system update.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.11.3 · 88978bb4](../../clients/besu_release.md) | `0x83472eda6eb475906aeeb7f09e757ba9f6663b9f6a5bf8611d6306f677f67ebd` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/fork-followup/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/fork-followup/manifest.json) |
| [Besu · 26.12-develop · af034515](../../clients/besu_development.md) | `0x83472eda6eb475906aeeb7f09e757ba9f6663b9f6a5bf8611d6306f677f67ebd` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/fork-followup/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/fork-followup/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../clients/erigon_release.md) | `0x83472eda6eb475906aeeb7f09e757ba9f6663b9f6a5bf8611d6306f677f67ebd` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/fork-followup/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/fork-followup/manifest.json) |
| [Erigon · 3.10.0-dev · 6eb5bc7c](../../clients/erigon_development.md) | `0x83472eda6eb475906aeeb7f09e757ba9f6663b9f6a5bf8611d6306f677f67ebd` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/fork-followup/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/fork-followup/manifest.json) |
| [Geth · 1.17.12-unstable · a136837b](../../clients/go-ethereum_trace.md) | `0x83472eda6eb475906aeeb7f09e757ba9f6663b9f6a5bf8611d6306f677f67ebd` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/fork-followup/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/fork-followup/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | `0x83472eda6eb475906aeeb7f09e757ba9f6663b9f6a5bf8611d6306f677f67ebd` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/fork-followup/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/fork-followup/manifest.json) |
| [Nethermind · 2.4.0-preview · 167b641f](../../clients/nethermind_development.md) | `0x83472eda6eb475906aeeb7f09e757ba9f6663b9f6a5bf8611d6306f677f67ebd` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/fork-followup/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/fork-followup/manifest.json) |
| [Nimbus · 0.4.5 · e2f4acfe](../../clients/nimbus-el_development.md) | `0x83472eda6eb475906aeeb7f09e757ba9f6663b9f6a5bf8611d6306f677f67ebd` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/fork-followup/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/fork-followup/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | `0x83472eda6eb475906aeeb7f09e757ba9f6663b9f6a5bf8611d6306f677f67ebd` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/fork-followup/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/fork-followup/manifest.json) |
| [Reth · 2.12.1 · 94cda3c9](../../clients/reth_development.md) | `0x83472eda6eb475906aeeb7f09e757ba9f6663b9f6a5bf8611d6306f677f67ebd` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/fork-followup/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/fork-followup/manifest.json) |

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
