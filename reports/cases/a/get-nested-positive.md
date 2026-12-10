# Get nested positive

`trace_get` · a · [All reports](../../README.md)

**What this checks:** Return the transaction-tree record at [6, 0], or null if absent. Reward and SELFDESTRUCT records carry result null. Assess the declared property.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.10.1 · 7c15a1dd](../../clients/anvil_release.md) | One frame, path `[6, 0]` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/a/manifest.json) |
| [Anvil · 1.10.2-nightly · ebcdcce9](../../clients/anvil_development.md) | One frame, path `[6, 0]` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/a/manifest.json) |
| [Besu · 26.11.3 · 88978bb4](../../clients/besu_release.md) | One frame, path `[6, 0]` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/a/manifest.json) |
| [Besu · 26.12-develop · af034515](../../clients/besu_development.md) | One frame, path `[6, 0]` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/a/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../clients/erigon_release.md) | One frame, path `[6, 0]` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/a/manifest.json) |
| [Erigon · 3.10.0-dev · 6eb5bc7c](../../clients/erigon_development.md) | One frame, path `[6, 0]` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/a/manifest.json) |
| [Geth · 1.17.12-unstable · a136837b](../../clients/go-ethereum_trace.md) | One frame, path `[6, 0]` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/a/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | One frame, path `[6, 0]` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/a/manifest.json) |
| [Nethermind · 2.4.0-preview · 167b641f](../../clients/nethermind_development.md) | One frame, path `[6, 0]` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/a/manifest.json) |
| [Nimbus · 0.4.5 · e2f4acfe](../../clients/nimbus-el_development.md) | transport error | 🚧 Blocked | [Response](../../../evidence/2026-12-10/eval/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/a/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | One frame, path `[6, 0]` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/a/manifest.json) |
| [Reth · 2.12.1 · 94cda3c9](../../clients/reth_development.md) | One frame, path `[6, 0]` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/a/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/a/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "trace_get",
  "params": [
    "0x55d219e322321525fb6d15c388d730e0f6d0ae119e68163ffcea6d3ee50fa738",
    [
      "0x6",
      "0x0"
    ]
  ]
}
```

**Nimbus · 0.4.5 · e2f4acfe** (`Nimbus/v0.4.5-e2f4acfe/linux-amd64/Nim-2.2.14`)

- [H02](../../decisions/H02.md): Assess the declared property. Cannot inspect this property: transport_error.

</details>
