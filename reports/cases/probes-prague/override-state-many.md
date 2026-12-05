# Override state many

`trace_callMany` · probes-prague · [All reports](../../README.md)

**What this checks:** A trace_callMany state override map applies once before the first item, so the overridden code returns word 42 in both items, or the request is rejected (-32602 recommended); it is never ignored. Return one execution envelope per input call, in order.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.10.1 · 7c15a1dd](../../clients/anvil_release.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/probes-prague/manifest.json) |
| [Anvil · 1.10.2-nightly · ff1ee578](../../clients/anvil_development.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/probes-prague/manifest.json) |
| [Besu · 26.11.3 · 88978bb4](../../clients/besu_release.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/probes-prague/manifest.json) |
| [Besu · 26.12-develop · affbd0b3](../../clients/besu_development.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/probes-prague/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../clients/erigon_release.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/probes-prague/manifest.json) |
| [Erigon · 3.10.0-dev · b7164237](../../clients/erigon_development.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/probes-prague/manifest.json) |
| [Geth · 1.17.12-unstable · 91bc0a94](../../clients/go-ethereum_trace.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/probes-prague/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/probes-prague/manifest.json) |
| [Nethermind · 2.4.0-preview · 7f868247](../../clients/nethermind_development.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/probes-prague/manifest.json) |
| [Reth · 2.11.0 · b9abbcc1](../../clients/reth_release.md) | 2 records | ⚠️ Differs | [Response](../../../evidence/2026-12-05/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/probes-prague/manifest.json) |
| [Reth · 2.11.0 · e8dbfd2f](../../clients/reth_development.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/probes-prague/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "trace_callMany",
  "params": [
    [
      [
        {
          "from": "0x7e5f4552091a69125d5dfcb7b8c2659029395bdf",
          "gas": "0x493e0",
          "gasPrice": "0x77359400",
          "to": "0x000000000000000000000000000000000000c0de"
        },
        [
          "trace"
        ]
      ],
      [
        {
          "from": "0x7e5f4552091a69125d5dfcb7b8c2659029395bdf",
          "gas": "0x493e0",
          "gasPrice": "0x77359400",
          "to": "0x000000000000000000000000000000000000c0de"
        },
        [
          "trace"
        ]
      ]
    ],
    "latest",
    {
      "0x000000000000000000000000000000000000c0de": {
        "code": "0x602a60005260206000f3"
      }
    }
  ]
}
```

**Reth · 2.11.0 · b9abbcc1** (`Reth Version: 2.11.0+b9abbcc1`)

- [H15](../../decisions/H15.md): A trace_callMany state override map applies once before the first item, so the overridden code returns word 42 in both items, or the request is rejected (-32602 recommended); it is never ignored. Expected ['0x000000000000000000000000000000000000000000000000000000000000002a', '0x000000000000000000000000000000000000000000000000000000000000002a']; got ['0x', '0x']

</details>
