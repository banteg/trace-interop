# Call identity

`trace_call` · initial · [All reports](../../README.md)

**What this checks:** Unrequested stateDiff is null. Output remains a byte string under every trace selection. The identity precompile call frame preserves its input as return bytes. Every operation names its op and has only the specified members; stack words and storage operands use minimal hex quantities at every depth.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.10.1 · 7c15a1dd](../../clients/anvil_release.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/initial/manifest.json) |
| [Anvil · 1.10.2-nightly · ff1ee578](../../clients/anvil_development.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/initial/manifest.json) |
| [Besu · 26.11.3 · 88978bb4](../../clients/besu_release.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/initial/manifest.json) |
| [Besu · 26.12-develop · affbd0b3](../../clients/besu_development.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/initial/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../clients/erigon_release.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/initial/manifest.json) |
| [Erigon · 3.10.0-dev · b7164237](../../clients/erigon_development.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/initial/manifest.json) |
| [Geth · 1.17.12-unstable · 91bc0a94](../../clients/go-ethereum_trace.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/initial/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/initial/manifest.json) |
| [Nethermind · 2.4.0-preview · 7f868247](../../clients/nethermind_development.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/initial/manifest.json) |
| [Reth · 2.11.0 · b9abbcc1](../../clients/reth_release.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/initial/manifest.json) |
| [Reth · 2.11.0 · e8dbfd2f](../../clients/reth_development.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/initial/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "trace_call",
  "params": [
    {
      "from": "0x7435ed30a8b4aeb0877cef0c6e8cffe834eb865f",
      "to": "0x0000000000000000000000000000000000000004",
      "gas": "0x186a0",
      "gasPrice": "0x77359400",
      "value": "0x0",
      "data": "0x11223344"
    },
    [
      "trace",
      "vmTrace"
    ],
    "0x30"
  ]
}
```

</details>
