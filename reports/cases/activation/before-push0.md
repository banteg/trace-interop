# Before push0

`trace_call` · activation · [All reports](../../README.md)

**What this checks:** Unrequested vmTrace is null. Unrequested stateDiff is null. Output remains a byte string under every trace selection. Every creation names its creationMethod; a successful one uses address, code and gasUsed. Failed frames have an error string; an exceptional halt carries result null. PUSH0 is invalid before Shanghai and succeeds at activation.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.11.3 · 88978bb4](../../clients/besu_release.md) | 1 call frames; output `0x` | ⚠️ Differs; ⚠️ result shape differs | [Response](../../../evidence/2026-12-11/supplement/activation/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/activation/manifest.json) |
| [Besu · 26.12-develop · af034515](../../clients/besu_development.md) | 1 call frames; output `0x` | ⚠️ Differs; ⚠️ result shape differs | [Response](../../../evidence/2026-12-11/supplement/activation/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/activation/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../clients/erigon_release.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/activation/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/activation/manifest.json) |
| [Erigon · 3.10.0-dev · 6eb5bc7c](../../clients/erigon_development.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/activation/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/activation/manifest.json) |
| [Geth · 1.17.12-unstable · a136837b](../../clients/go-ethereum_trace.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/activation/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/activation/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/activation/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/activation/manifest.json) |
| [Nethermind · 2.4.0-preview · 167b641f](../../clients/nethermind_development.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/activation/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/activation/manifest.json) |
| [Nimbus · 0.4.5 · e2f4acfe](../../clients/nimbus-el_development.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/activation/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/activation/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/activation/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/activation/manifest.json) |
| [Reth · 2.12.1 · 94cda3c9](../../clients/reth_development.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/activation/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/activation/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "trace_call",
  "params": [
    {
      "data": "0x5f00",
      "gas": "0x7a120"
    },
    [
      "trace"
    ],
    "0x33"
  ]
}
```

**Besu · 26.12-develop · af034515** (`besu/v26.12-develop-af03451/linux-x86_64/openjdk-java-25`)

- [H09](../../decisions/H09.md): Failed frames have an error string; an exceptional halt carries result null. First at traceAddress []: error 'Bad instruction', result omitted.
- Result shape at `trace/0`: {'action': {'creationMethod': 'create', 'from': '0x0000000000000000000000000000000000000000', 'gas': '0x6d204', 'init': '0x5f00', 'value': '0x0'}, 'error': 'Bad instruction', 'subtraces': 0, 'traceAddress': [], 'type': 'create'} is not valid under any of the given schemas

**Besu · 26.11.3 · 88978bb4** (`besu/v26.11.3/linux-x86_64/openjdk-java-25`)

- [H09](../../decisions/H09.md): Failed frames have an error string; an exceptional halt carries result null. First at traceAddress []: error 'Bad instruction', result omitted.
- Result shape at `trace/0`: {'action': {'creationMethod': 'create', 'from': '0x0000000000000000000000000000000000000000', 'gas': '0x6d204', 'init': '0x5f00', 'value': '0x0'}, 'error': 'Bad instruction', 'subtraces': 0, 'traceAddress': [], 'type': 'create'} is not valid under any of the given schemas

</details>
