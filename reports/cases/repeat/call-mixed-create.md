# Call mixed create

`trace_call` · repeat · [All reports](../../README.md)

**What this checks:** Output remains a byte string under every trace selection. Every creation names its creationMethod; a successful one uses address, code and gasUsed. Every operation names its op and has only the specified members; stack words and storage operands use minimal hex quantities at every depth.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.11.0 · a8548715](../../clients/anvil_release.md) | 3 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/repeat/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/repeat/manifest.json) |
| [Anvil · 1.11.0-nightly · e0d6316a](../../clients/anvil_development.md) | 3 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/repeat/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/repeat/manifest.json) |
| [Besu · 26.12.1 · fd5c6b04](../../clients/besu_release.md) | 3 call frames; output `0x` | ⚠️ Differs; ⚠️ result shape differs | [Response](../../../evidence/2026-12-23/eval/repeat/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/repeat/manifest.json) |
| [Besu · 26.12-develop · 7c0b3058](../../clients/besu_development.md) | 3 call frames; output `0x` | ⚠️ Differs; ⚠️ result shape differs | [Response](../../../evidence/2026-12-23/eval/repeat/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/repeat/manifest.json) |
| [Erigon · 3.9.0 · f18cfaa3](../../clients/erigon_release.md) | 3 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/repeat/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/repeat/manifest.json) |
| [Erigon · 3.10.0-dev · 06e6448f](../../clients/erigon_development.md) | 3 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/repeat/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/repeat/manifest.json) |
| [Geth · 1.17.12-stable · d3ba1c85](../../clients/go-ethereum_release.md) | 3 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/repeat/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/repeat/manifest.json) |
| [Geth · 1.17.13-unstable · 9c1288ed](../../clients/go-ethereum_trace.md) | 3 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/repeat/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/repeat/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | 3 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/repeat/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/repeat/manifest.json) |
| [Nethermind · 2.4.0-preview · e891d126](../../clients/nethermind_development.md) | 3 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/repeat/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/repeat/manifest.json) |
| [Nimbus · 0.4.5 · 0ccd0218](../../clients/nimbus-el_development.md) | 3 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/repeat/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/repeat/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | 3 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/repeat/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/repeat/manifest.json) |
| [Reth · 2.12.1 · 9932dde7](../../clients/reth_development.md) | 3 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/repeat/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/repeat/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "trace_call",
  "params": [
    {
      "from": "0x7435ed30a8b4aeb0877cef0c6e8cffe834eb865f",
      "to": "0x0000000000000000000000000000000000001006",
      "gas": "0x927c0",
      "gasPrice": "0x77359400",
      "data": "0x"
    },
    [
      "trace",
      "stateDiff",
      "vmTrace"
    ],
    "0x30"
  ]
}
```

**Besu · 26.12-develop · 7c0b3058** (`besu/v26.12-develop-7c0b305/linux-x86_64/openjdk-java-25`)

- [H21](../../decisions/H21.md): Every operation names its op and has only the specified members; stack words and storage operands use minimal hex quantities at every depth. First at root pc 0: members ['cost', 'ex', 'pc', 'sub'] (30 in total).
- Result shape at `vmTrace`: {'code': '0x601761001b600039601760006000f050607b601760006000f55000600a61000d600039600a6000f3602a60005260206000f3', 'ops': [{'cost': 3, 'ex': {'mem': None, 'push': ['0x17'], 'store': None, 'used': 578997}, 'pc': 0, 'sub': None}, {'cost': 3, 'ex': {'mem': None, 'push': ['0x1b'], 'store': None, 'used':

**Besu · 26.12.1 · fd5c6b04** (`besu/v26.12.1/linux-x86_64/openjdk-java-25`)

- [H21](../../decisions/H21.md): Every operation names its op and has only the specified members; stack words and storage operands use minimal hex quantities at every depth. First at root pc 0: members ['cost', 'ex', 'pc', 'sub'] (30 in total).
- Result shape at `vmTrace`: {'code': '0x601761001b600039601760006000f050607b601760006000f55000600a61000d600039600a6000f3602a60005260206000f3', 'ops': [{'cost': 3, 'ex': {'mem': None, 'push': ['0x17'], 'store': None, 'used': 578997}, 'pc': 0, 'sub': None}, {'cost': 3, 'ex': {'mem': None, 'push': ['0x1b'], 'store': None, 'used':

</details>
