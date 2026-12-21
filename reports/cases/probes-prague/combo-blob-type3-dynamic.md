# Combo blob type3 dynamic

`trace_call` · probes-prague · [All reports](../../README.md)

**What this checks:** Unrequested vmTrace is null. Output remains a byte string under every trace selection. Every creation names its creationMethod; a successful one uses address, code and gasUsed. The blob call runs with type 3, which does not change execution, at GASPRICE 3000000000, the word its CREATE2 child deploys.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.10.1 · 7c15a1dd](../../clients/anvil_release.md) | 2 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-21/recapture/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-21/recapture/probes-prague/manifest.json) |
| [Anvil · 1.10.2-nightly · ebcdcce9](../../clients/anvil_development.md) | 2 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-21/recapture/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-21/recapture/probes-prague/manifest.json) |
| [Besu · 26.11.3 · 88978bb4](../../clients/besu_release.md) | 2 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-21/recapture/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-21/recapture/probes-prague/manifest.json) |
| [Besu · 26.12-develop · af034515](../../clients/besu_development.md) | 2 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-21/recapture/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-21/recapture/probes-prague/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../clients/erigon_release.md) | 2 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-21/recapture/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-21/recapture/probes-prague/manifest.json) |
| [Erigon · 3.10.0-dev · 6eb5bc7c](../../clients/erigon_development.md) | 2 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-21/recapture/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-21/recapture/probes-prague/manifest.json) |
| [Geth · 1.17.12-unstable · a136837b](../../clients/go-ethereum_trace.md) | 2 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-21/recapture/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-21/recapture/probes-prague/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | 2 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-21/recapture/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-21/recapture/probes-prague/manifest.json) |
| [Nethermind · 2.4.0-preview · 167b641f](../../clients/nethermind_development.md) | 2 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-21/recapture/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-21/recapture/probes-prague/manifest.json) |
| [Nimbus · 0.4.5 · e2f4acfe](../../clients/nimbus-el_development.md) | 2 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-21/recapture/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-21/recapture/probes-prague/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | 2 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-21/recapture/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-21/recapture/probes-prague/manifest.json) |
| [Reth · 2.12.1 · 94cda3c9](../../clients/reth_development.md) | 2 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-21/recapture/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-21/recapture/probes-prague/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "trace_call",
  "params": [
    {
      "blobVersionedHashes": [
        "0x015a4cab4911426699ed34483de6640cf55a568afc5c5edffdcbd8bcd4452f68"
      ],
      "data": "0x00000000000000000000000000000000000000000000000000000000000000003a60005260206000f3",
      "from": "0x7e5f4552091a69125d5dfcb7b8c2659029395bdf",
      "gas": "0x493e0",
      "maxFeePerBlobGas": "0x1",
      "maxFeePerGas": "0xb2d05e00",
      "maxPriorityFeePerGas": "0xb2d05e00",
      "to": "0x4e59b44847b379578588920ca78fbf26c0b4956c",
      "type": "0x3"
    },
    [
      "trace",
      "stateDiff"
    ],
    "latest"
  ]
}
```

</details>
