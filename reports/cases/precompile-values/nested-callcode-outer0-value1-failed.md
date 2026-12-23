# Nested callcode outer0 value1 failed

`trace_callMany` · precompile-values · [All reports](../../README.md)

**What this checks:** Omit nested zero-value precompiles; retain nonzero transferred/inherited value and number the emitted tree. The retained child identifies the fixture precompile call-site, opcode, input, value and execution outcome. A handled precompile failure must not mark the successful parent as failed. The constructor returns the precompile call success bit; a funded successful call must return one. The preceding simulated transfer funds the actual zero-value creation address with one wei. Return one execution envelope per input call, in order. Failed frames have an error string; an exceptional halt carries result null.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.11.0 · a8548715](../../clients/anvil_release.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/precompile-values/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/precompile-values/manifest.json) |
| [Anvil · 1.11.0-nightly · e0d6316a](../../clients/anvil_development.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/precompile-values/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/precompile-values/manifest.json) |
| [Besu · 26.12.1 · fd5c6b04](../../clients/besu_release.md) | 2 records | ✅ Checked cases agree; ⚠️ result shape differs | [Response](../../../evidence/2026-12-23/eval/precompile-values/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/precompile-values/manifest.json) |
| [Besu · 26.12-develop · 7c0b3058](../../clients/besu_development.md) | 2 records | ✅ Checked cases agree; ⚠️ result shape differs | [Response](../../../evidence/2026-12-23/eval/precompile-values/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/precompile-values/manifest.json) |
| [Erigon · 3.9.0 · f18cfaa3](../../clients/erigon_release.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/precompile-values/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/precompile-values/manifest.json) |
| [Erigon · 3.10.0-dev · 06e6448f](../../clients/erigon_development.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/precompile-values/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/precompile-values/manifest.json) |
| [Geth · 1.17.12-stable · d3ba1c85](../../clients/go-ethereum_release.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/precompile-values/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/precompile-values/manifest.json) |
| [Geth · 1.17.13-unstable · 9c1288ed](../../clients/go-ethereum_trace.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/precompile-values/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/precompile-values/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/precompile-values/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/precompile-values/manifest.json) |
| [Nethermind · 2.4.0-preview · e891d126](../../clients/nethermind_development.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/precompile-values/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/precompile-values/manifest.json) |
| [Nimbus · 0.4.5 · 0ccd0218](../../clients/nimbus-el_development.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/precompile-values/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/precompile-values/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/precompile-values/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/precompile-values/manifest.json) |
| [Reth · 2.12.1 · 9932dde7](../../clients/reth_development.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/precompile-values/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/precompile-values/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "trace_callMany",
  "params": [
    [
      [
        {
          "from": "0x7435ed30a8b4aeb0877cef0c6e8cffe834eb865f",
          "to": "0x93216e4a663e3a680a0fe006285935f47caa5738",
          "value": "0x1",
          "gas": "0x5208",
          "gasPrice": "0x3b9aca00",
          "nonce": "0x85"
        },
        [
          "trace",
          "stateDiff"
        ]
      ],
      [
        {
          "from": "0x7435ed30a8b4aeb0877cef0c6e8cffe834eb865f",
          "gas": "0x100000",
          "gasPrice": "0x3b9aca00",
          "value": "0x0",
          "data": "0x602a600052604060006080600060016006620186a0f260005260206000f3",
          "nonce": "0x86"
        },
        [
          "trace",
          "stateDiff",
          "vmTrace"
        ]
      ]
    ],
    "latest"
  ]
}
```

**Besu · 26.12-develop · 7c0b3058** (`besu/v26.12-develop-7c0b305/linux-x86_64/openjdk-java-25`)

- Result shape at `1/trace/1`: {'action': {'callType': 'callcode', 'from': '0x93216e4a663e3a680a0fe006285935f47caa5738', 'gas': '0x18f9c', 'input': '0x000000000000000000000000000000000000000000000000000000000000002a00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000
- Result shape at `1/vmTrace`: {'code': '0x602a600052604060006080600060016006620186a0f260005260206000f3', 'ops': [{'cost': 3, 'ex': {'mem': None, 'push': ['0x2a'], 'store': None, 'used': 995151}, 'pc': 0, 'sub': None}, {'cost': 3, 'ex': {'mem': None, 'push': ['0x0'], 'store': None, 'used': 995148}, 'pc': 2, 'sub': None}, {'cost':

**Besu · 26.12.1 · fd5c6b04** (`besu/v26.12.1/linux-x86_64/openjdk-java-25`)

- Result shape at `1/trace/1`: {'action': {'callType': 'callcode', 'from': '0x93216e4a663e3a680a0fe006285935f47caa5738', 'gas': '0x18f9c', 'input': '0x000000000000000000000000000000000000000000000000000000000000002a00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000
- Result shape at `1/vmTrace`: {'code': '0x602a600052604060006080600060016006620186a0f260005260206000f3', 'ops': [{'cost': 3, 'ex': {'mem': None, 'push': ['0x2a'], 'store': None, 'used': 995151}, 'pc': 0, 'sub': None}, {'cost': 3, 'ex': {'mem': None, 'push': ['0x0'], 'store': None, 'used': 995148}, 'pc': 2, 'sub': None}, {'cost':

</details>
