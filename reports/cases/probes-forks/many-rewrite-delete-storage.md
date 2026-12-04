# Many rewrite delete storage

`trace_callMany` · probes-forks · [All reports](../../README.md)

**What this checks:** Return one execution envelope per input call, in order. Reward and SELFDESTRUCT records carry result null. A deleted account reports storage {}; account deletion wipes every slot. Before Cancun the final item deletes the account created by an earlier item. Account deletion wipes all storage, so the deleted account reports storage {}, although the preceding item wrote slot zero to 42 and the deleting call rewrote it to 7.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.11.2 · 09b9e94d](../../clients/besu_release.md) | 3 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-03/h26-rewrite/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-03/h26-rewrite/probes-forks/manifest.json) |
| [Besu · 26.11-develop · f58f40e2](../../clients/besu_development.md) | 3 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-03/h26-rewrite/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-03/h26-rewrite/probes-forks/manifest.json) |
| [Erigon · 3.8.2 · 8a3f3b2c](../../clients/erigon_release.md) | 3 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-03/h26-rewrite/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-03/h26-rewrite/probes-forks/manifest.json) |
| [Erigon · 3.9.0-dev · e91aca7f](../../clients/erigon_development.md) | 3 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-03/h26-rewrite/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-03/h26-rewrite/probes-forks/manifest.json) |
| [Geth draft fork · 1.17.11-unstable · edbd5f17](../../clients/go-ethereum_trace.md) | 3 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-03/h26-rewrite/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-03/h26-rewrite/probes-forks/manifest.json) |
| [Nethermind · 2.2.2 · be201120](../../clients/nethermind_release.md) | 3 records | ⚠️ Differs; ⚠️ result shape differs | [Response](../../../evidence/2026-12-03/h26-rewrite/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-03/h26-rewrite/probes-forks/manifest.json) |
| [Nethermind · 2.4.0-preview · e2f069a6](../../clients/nethermind_development.md) | 3 records | ⚠️ Differs; ⚠️ result shape differs | [Response](../../../evidence/2026-12-03/h26-rewrite/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-03/h26-rewrite/probes-forks/manifest.json) |
| [Reth · 2.11.0 · b9abbcc1](../../clients/reth_release.md) | 3 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-03/h26-rewrite/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-03/h26-rewrite/probes-forks/manifest.json) |
| [Reth · 2.11.0 · 7f5e740c](../../clients/reth_development.md) | 3 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-03/h26-rewrite/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-03/h26-rewrite/probes-forks/manifest.json) |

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

**Nethermind · 2.4.0-preview · e2f069a6** (`2.4.0-preview+e2f069a6`)

- [H26](../../decisions/H26.md): A deleted account reports storage {}; account deletion wipes every slot. 0x8a700907005c5c3b442322abfb6bec88772ebd11
- [H26](../../decisions/H26.md): Account deletion wipes all storage, so the deleted account reports storage {}, although the preceding item wrote slot zero to 42 and the deleting call rewrote it to 7. Expected storage {}; got {'0x0000000000000000000000000000000000000000000000000000000000000000': {'*': {'from': '0x000000000000000000000000000000000000000000000000000000000000002a', 'to': '0x0000000000000000000000000000000000000000000000000000000000000000'}}}
- Result shape at `2/stateDiff`: {'0x0000000000000000000000000000000000000000': {'balance': {'*': {'from': '0xc4f20bc67684defe6', 'to': '0xc4f20f2a11963694b'}}, 'code': '=', 'nonce': '=', 'storage': {}}, '0x0c2c51a0990aee1d73c1228de158688341557508': {'balance': {'*': {'from': '0xc097ce7bc90715b34ae81e1db41400', 'to': '0xc097ce7bc90

**Nethermind · 2.2.2 · be201120** (`2.2.2+be201120`)

- [H26](../../decisions/H26.md): A deleted account reports storage {}; account deletion wipes every slot. 0x8a700907005c5c3b442322abfb6bec88772ebd11
- [H26](../../decisions/H26.md): Account deletion wipes all storage, so the deleted account reports storage {}, although the preceding item wrote slot zero to 42 and the deleting call rewrote it to 7. Expected storage {}; got {'0x0000000000000000000000000000000000000000000000000000000000000000': {'*': {'from': '0x000000000000000000000000000000000000000000000000000000000000002a', 'to': '0x0000000000000000000000000000000000000000000000000000000000000000'}}}
- Result shape at `2/stateDiff`: {'0x0000000000000000000000000000000000000000': {'balance': {'*': {'from': '0xc4f20bc67684defe6', 'to': '0xc4f20f2a11963694b'}}, 'code': '=', 'nonce': '=', 'storage': {}}, '0x0c2c51a0990aee1d73c1228de158688341557508': {'balance': {'*': {'from': '0xc097ce7bc90715b34ae81e1db41400', 'to': '0xc097ce7bc90

</details>
