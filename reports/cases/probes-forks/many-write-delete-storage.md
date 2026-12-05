# Many write delete storage

`trace_callMany` · probes-forks · [All reports](../../README.md)

**What this checks:** Return one execution envelope per input call, in order. Reward and SELFDESTRUCT records carry result null. A deleted account reports storage {}; account deletion wipes every slot. Before Cancun the final item deletes the account created by an earlier item. Account deletion wipes all storage, so the deleted account reports storage {}, although the preceding item wrote slot zero to 42.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.11.3 · 88978bb4](../../clients/besu_release.md) | 3 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/probes-forks/manifest.json) |
| [Besu · 26.12-develop · affbd0b3](../../clients/besu_development.md) | 3 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/probes-forks/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../clients/erigon_release.md) | 3 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/probes-forks/manifest.json) |
| [Erigon · 3.10.0-dev · b7164237](../../clients/erigon_development.md) | 3 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/probes-forks/manifest.json) |
| [Geth · 1.17.12-unstable · 91bc0a94](../../clients/go-ethereum_trace.md) | 3 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/probes-forks/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | 3 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/probes-forks/manifest.json) |
| [Nethermind · 2.4.0-preview · 7f868247](../../clients/nethermind_development.md) | 3 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/probes-forks/manifest.json) |
| [Reth · 2.11.0 · b9abbcc1](../../clients/reth_release.md) | 3 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/probes-forks/manifest.json) |
| [Reth · 2.11.0 · e8dbfd2f](../../clients/reth_development.md) | 3 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/probes-forks/manifest.json) |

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
          "data": "0x600f80600b6000396000f336156008576000ff5b602a60005500",
          "from": "0x0c2c51a0990aee1d73c1228de158688341557508",
          "gas": "0x493e0",
          "gasPrice": "0x77359400"
        },
        [
          "trace",
          "stateDiff"
        ]
      ],
      [
        {
          "data": "0x",
          "from": "0x0c2c51a0990aee1d73c1228de158688341557508",
          "gas": "0x493e0",
          "gasPrice": "0x77359400",
          "to": "0x8a700907005c5c3b442322abfb6bec88772ebd11"
        },
        [
          "trace",
          "stateDiff"
        ]
      ],
      [
        {
          "data": "0x01",
          "from": "0x0c2c51a0990aee1d73c1228de158688341557508",
          "gas": "0x493e0",
          "gasPrice": "0x77359400",
          "to": "0x8a700907005c5c3b442322abfb6bec88772ebd11"
        },
        [
          "trace",
          "stateDiff"
        ]
      ]
    ],
    "0x37"
  ]
}
```

</details>
