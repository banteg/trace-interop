# Many rewrite delete storage

`trace_callMany` · probes-forks · [All reports](../../README.md)

**What this checks:** Return one execution envelope per input call, in order. Reward and SELFDESTRUCT records carry result null. A deleted account reports storage {}; account deletion wipes every slot. Before Cancun the final item deletes the account created by an earlier item. Account deletion wipes all storage, so the deleted account reports storage {}, although the preceding item wrote slot zero to 42 and the deleting call rewrote it to 7.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.11.3 · 88978bb4](../../clients/besu_release.md) | 3 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/probes-forks/manifest.json) |
| [Besu · 26.12-develop · af034515](../../clients/besu_development.md) | 3 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/probes-forks/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../clients/erigon_release.md) | 3 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/probes-forks/manifest.json) |
| [Erigon · 3.10.0-dev · 6eb5bc7c](../../clients/erigon_development.md) | 3 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/probes-forks/manifest.json) |
| [Geth · 1.17.12-unstable · a136837b](../../clients/go-ethereum_trace.md) | 3 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/probes-forks/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | 3 records | ⚠️ Differs; ⚠️ result shape differs | [Response](../../../evidence/2026-12-10/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/probes-forks/manifest.json) |
| [Nethermind · 2.4.0-preview · 167b641f](../../clients/nethermind_development.md) | 3 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/probes-forks/manifest.json) |
| [Nimbus · 0.4.5 · e2f4acfe](../../clients/nimbus-el_development.md) | 3 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/probes-forks/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | 3 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/probes-forks/manifest.json) |
| [Reth · 2.12.1 · 94cda3c9](../../clients/reth_development.md) | 3 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/probes-forks/manifest.json) |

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
          "data": "0x601480600b6000396000f33615600d5760076000556000ff5b602a60005500",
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

**Nethermind · 2.3.0 · 8b187c8c** (`2.3.0+8b187c8c`)

- [H26](../../decisions/H26.md): A deleted account reports storage {}; account deletion wipes every slot. 0x8a700907005c5c3b442322abfb6bec88772ebd11
- [H26](../../decisions/H26.md): Account deletion wipes all storage, so the deleted account reports storage {}, although the preceding item wrote slot zero to 42 and the deleting call rewrote it to 7. Expected storage {}; got {'0x0000000000000000000000000000000000000000000000000000000000000000': {'*': {'from': '0x000000000000000000000000000000000000000000000000000000000000002a', 'to': '0x0000000000000000000000000000000000000000000000000000000000000000'}}}
- Result shape at `2/stateDiff`: {'0x0000000000000000000000000000000000000000': {'balance': {'*': {'from': '0xc4f20bc67684defe6', 'to': '0xc4f20f2a11963694b'}}, 'code': '=', 'nonce': '=', 'storage': {}}, '0x0c2c51a0990aee1d73c1228de158688341557508': {'balance': {'*': {'from': '0xc097ce7bc90715b34ae81e1db41400', 'to': '0xc097ce7bc90

</details>
