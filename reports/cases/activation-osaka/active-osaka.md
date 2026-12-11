# Active osaka

`trace_call` · activation-osaka · [All reports](../../README.md)

**What this checks:** Unrequested vmTrace is null. Unrequested stateDiff is null. Output remains a byte string under every trace selection. Every creation names its creationMethod; a successful one uses address, code and gasUsed. Only an active precompile suppresses a nested zero-value call. The following ordinary call has the next visible sibling index.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.11.3 · 88978bb4](../../clients/besu_release.md) | 2 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/activation-osaka/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/activation-osaka/manifest.json) |
| [Besu · 26.12-develop · af034515](../../clients/besu_development.md) | 2 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/activation-osaka/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/activation-osaka/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../clients/erigon_release.md) | 2 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/activation-osaka/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/activation-osaka/manifest.json) |
| [Erigon · 3.10.0-dev · 6eb5bc7c](../../clients/erigon_development.md) | 2 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/activation-osaka/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/activation-osaka/manifest.json) |
| [Geth · 1.17.12-unstable · a136837b](../../clients/go-ethereum_trace.md) | 2 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/activation-osaka/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/activation-osaka/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | 2 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/activation-osaka/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/activation-osaka/manifest.json) |
| [Nethermind · 2.4.0-preview · 167b641f](../../clients/nethermind_development.md) | 2 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/activation-osaka/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/activation-osaka/manifest.json) |
| [Nimbus · 0.4.5 · e2f4acfe](../../clients/nimbus-el_development.md) | 2 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/activation-osaka/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/activation-osaka/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | 2 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/activation-osaka/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/activation-osaka/manifest.json) |
| [Reth · 2.12.1 · 94cda3c9](../../clients/reth_development.md) | 2 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/activation-osaka/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/activation-osaka/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "trace_call",
  "params": [
    {
      "data": "0x60006000600060006000610100620186a0f1506000600060006000600061feed620186a0f15000",
      "gas": "0x7a120"
    },
    [
      "trace"
    ],
    "0x30"
  ]
}
```

</details>
