# Static write

`trace_call` · transition · [All reports](../../README.md)

**What this checks:** Unrequested stateDiff is null. Output remains a byte string under every trace selection. Every creation names its creationMethod; a successful one uses address, code and gasUsed. Every operation names its op and has only the specified members; stack words and storage operands use minimal hex quantities at every depth. Failed frames have an error string; an exceptional halt carries result null. SSTORE in a static frame halts that child and leaves the caller successful.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.11.0 · a8548715](../../clients/anvil_release.md) | 2 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/transition/manifest.json) |
| [Anvil · 1.11.0-nightly · e0d6316a](../../clients/anvil_development.md) | 2 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/transition/manifest.json) |
| [Besu · 26.12.1 · fd5c6b04](../../clients/besu_release.md) | 2 call frames; output `0x` | ⚠️ Differs; ⚠️ result shape differs | [Response](../../../evidence/2026-12-23/eval/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/transition/manifest.json) |
| [Besu · 26.12-develop · 7c0b3058](../../clients/besu_development.md) | 2 call frames; output `0x` | ⚠️ Differs; ⚠️ result shape differs | [Response](../../../evidence/2026-12-23/eval/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/transition/manifest.json) |
| [Erigon · 3.9.0 · f18cfaa3](../../clients/erigon_release.md) | 2 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/transition/manifest.json) |
| [Erigon · 3.10.0-dev · 06e6448f](../../clients/erigon_development.md) | 2 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/transition/manifest.json) |
| [Geth · 1.17.12-stable · d3ba1c85](../../clients/go-ethereum_release.md) | 2 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/transition/manifest.json) |
| [Geth · 1.17.13-unstable · 9c1288ed](../../clients/go-ethereum_trace.md) | 2 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/transition/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | 2 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/transition/manifest.json) |
| [Nethermind · 2.4.0-preview · e891d126](../../clients/nethermind_development.md) | 2 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/transition/manifest.json) |
| [Nimbus · 0.4.5 · 0ccd0218](../../clients/nimbus-el_development.md) | 2 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/transition/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | 2 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/transition/manifest.json) |
| [Reth · 2.12.1 · 9932dde7](../../clients/reth_development.md) | 2 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/transition/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "trace_call",
  "params": [
    {
      "data": "0x6000600060006000611101620186a0fa5000",
      "gas": "0x7a120"
    },
    [
      "trace",
      "vmTrace"
    ],
    "latest"
  ]
}
```

**Besu · 26.12-develop · 7c0b3058** (`besu/v26.12-develop-7c0b305/linux-x86_64/openjdk-java-25`)

- [H21](../../decisions/H21.md): Every operation names its op and has only the specified members; stack words and storage operands use minimal hex quantities at every depth. First at root pc 0: members ['cost', 'ex', 'pc', 'sub'] (12 in total).
- [H09](../../decisions/H09.md): SSTORE in a static frame halts that child and leaves the caller successful. record 1: expected {'error': 'Mutable Call In Static Context', 'result': None, 'traceAddress': [0], 'type': 'call'}, got {'action': {'callType': 'staticcall', 'from': '0xbd770416a3345f91e4b34576cb804a576fa48eb1', 'gas': '0x186a0', 'input': '0x', 'to': '0x0000000000000000000000000000000000001101', 'value': '0x0'}, 'error': 'Illegal state change', 'subtraces': 0, 'traceAddress': [0], 'type': 'call'}
- Result shape at `trace/1`: {'action': {'callType': 'staticcall', 'from': '0xbd770416a3345f91e4b34576cb804a576fa48eb1', 'gas': '0x186a0', 'input': '0x', 'to': '0x0000000000000000000000000000000000001101', 'value': '0x0'}, 'error': 'Illegal state change', 'subtraces': 0, 'traceAddress': [0], 'type': 'call'} is not valid under a
- Result shape at `vmTrace`: {'code': '0x6000600060006000611101620186a0fa5000', 'ops': [{'cost': 3, 'ex': {'mem': None, 'push': ['0x0'], 'store': None, 'used': 446767}, 'pc': 0, 'sub': None}, {'cost': 3, 'ex': {'mem': None, 'push': ['0x0'], 'store': None, 'used': 446764}, 'pc': 2, 'sub': None}, {'cost': 3, 'ex': {'mem': None, '

**Besu · 26.12.1 · fd5c6b04** (`besu/v26.12.1/linux-x86_64/openjdk-java-25`)

- [H21](../../decisions/H21.md): Every operation names its op and has only the specified members; stack words and storage operands use minimal hex quantities at every depth. First at root pc 0: members ['cost', 'ex', 'pc', 'sub'] (12 in total).
- [H09](../../decisions/H09.md): SSTORE in a static frame halts that child and leaves the caller successful. record 1: expected {'error': 'Mutable Call In Static Context', 'result': None, 'traceAddress': [0], 'type': 'call'}, got {'action': {'callType': 'staticcall', 'from': '0xbd770416a3345f91e4b34576cb804a576fa48eb1', 'gas': '0x186a0', 'input': '0x', 'to': '0x0000000000000000000000000000000000001101', 'value': '0x0'}, 'error': 'Illegal state change', 'subtraces': 0, 'traceAddress': [0], 'type': 'call'}
- Result shape at `trace/1`: {'action': {'callType': 'staticcall', 'from': '0xbd770416a3345f91e4b34576cb804a576fa48eb1', 'gas': '0x186a0', 'input': '0x', 'to': '0x0000000000000000000000000000000000001101', 'value': '0x0'}, 'error': 'Illegal state change', 'subtraces': 0, 'traceAddress': [0], 'type': 'call'} is not valid under a
- Result shape at `vmTrace`: {'code': '0x6000600060006000611101620186a0fa5000', 'ops': [{'cost': 3, 'ex': {'mem': None, 'push': ['0x0'], 'store': None, 'used': 446767}, 'pc': 0, 'sub': None}, {'cost': 3, 'ex': {'mem': None, 'push': ['0x0'], 'store': None, 'used': 446764}, 'pc': 2, 'sub': None}, {'cost': 3, 'ex': {'mem': None, '

</details>
