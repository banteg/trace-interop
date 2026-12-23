# Blob fee none statediff

`trace_call` · probes-prague · [All reports](../../README.md)

**What this checks:** Unrequested trace is an empty array. Unrequested vmTrace is null. Output remains a byte string under every trace selection. Unsigned execution accepts the supplied nonzero fee and returns one envelope per call; exact environment values are checked by coverage/model-environment.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.11.0 · a8548715](../../clients/anvil_release.md) | 0 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-prague/manifest.json) |
| [Anvil · 1.11.0-nightly · e0d6316a](../../clients/anvil_development.md) | 0 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-prague/manifest.json) |
| [Besu · 26.12.1 · fd5c6b04](../../clients/besu_release.md) | 0 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-prague/manifest.json) |
| [Besu · 26.12-develop · 7c0b3058](../../clients/besu_development.md) | 0 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-prague/manifest.json) |
| [Erigon · 3.9.0 · f18cfaa3](../../clients/erigon_release.md) | 0 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-prague/manifest.json) |
| [Erigon · 3.10.0-dev · 06e6448f](../../clients/erigon_development.md) | 0 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-prague/manifest.json) |
| [Geth · 1.17.12-stable · d3ba1c85](../../clients/go-ethereum_release.md) | 0 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-prague/manifest.json) |
| [Geth · 1.17.13-unstable · 9c1288ed](../../clients/go-ethereum_trace.md) | 0 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-prague/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | 0 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-prague/manifest.json) |
| [Nethermind · 2.4.0-preview · e891d126](../../clients/nethermind_development.md) | 0 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-prague/manifest.json) |
| [Nimbus · 0.4.5 · 0ccd0218](../../clients/nimbus-el_development.md) | 0 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-prague/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | 0 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-prague/manifest.json) |
| [Reth · 2.12.1 · 9932dde7](../../clients/reth_development.md) | 0 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-prague/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "trace_call",
  "params": [
    {
      "data": "0x00000000000000000000000000000000000000000000000000000000000000004a60005260206000f3",
      "from": "0x7e5f4552091a69125d5dfcb7b8c2659029395bdf",
      "gas": "0x493e0",
      "maxFeePerGas": "0x77359400",
      "maxPriorityFeePerGas": "0x77359400",
      "to": "0x4e59b44847b379578588920ca78fbf26c0b4956c"
    },
    [
      "stateDiff"
    ],
    "latest"
  ]
}
```

</details>
