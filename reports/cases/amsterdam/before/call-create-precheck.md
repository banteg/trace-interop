# Before/call create precheck

`trace_call` · amsterdam · [All reports](../../../README.md)

**What this checks:** Unrequested vmTrace is null. Unrequested stateDiff is null. Output remains a byte string under every trace selection. Every creation names its creationMethod; a successful one uses address, code and gasUsed. Before Amsterdam a CREATE that fails its balance precheck emits a create frame with an error, no result and no children. Failed frames have an error string; an exceptional halt carries result null.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.11.3 · 88978bb4](../../../clients/besu_release.md) | 2 call frames; output `0x` | ⚠️ Differs | [Response](../../../../evidence/2026-12-06/coverage/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/amsterdam/manifest.json) |
| [Besu · 26.12-develop · affbd0b3](../../../clients/besu_development.md) | 2 call frames; output `0x` | ⚠️ Differs | [Response](../../../../evidence/2026-12-06/coverage/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/amsterdam/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../../clients/erigon_release.md) | 2 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-06/coverage/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/amsterdam/manifest.json) |
| [Erigon · 3.10.0-dev · b7164237](../../../clients/erigon_development.md) | 2 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-06/coverage/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/amsterdam/manifest.json) |
| [Geth · 1.17.12-unstable · 91bc0a94](../../../clients/go-ethereum_trace.md) | 2 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-06/coverage/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/amsterdam/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../../clients/nethermind_release.md) | 2 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-06/coverage/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/amsterdam/manifest.json) |
| [Nethermind · 2.4.0-preview · 7f868247](../../../clients/nethermind_development.md) | 2 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-06/coverage/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/amsterdam/manifest.json) |
| [Reth · 2.11.0 · b9abbcc1](../../../clients/reth_release.md) | 2 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-06/coverage/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/amsterdam/manifest.json) |
| [Reth · 2.11.0 · e8dbfd2f](../../../clients/reth_development.md) | 2 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-06/coverage/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/amsterdam/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "trace_call",
  "params": [
    {
      "data": "0x600060006001f000",
      "gas": "0xf4240"
    },
    [
      "trace"
    ],
    "0x38"
  ]
}
```

**Besu · 26.12-develop · affbd0b3** (`besu/v26.12-develop-affbd0b/linux-x86_64/openjdk-java-25`)

- [H09](../../../decisions/H09.md): Before Amsterdam a CREATE that fails its balance precheck emits a create frame with an error, no result and no children. record 1: expected {'error': '*', 'result': None, 'subtraces': 0, 'traceAddress': [0], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0xbd770416a3345f91e4b34576cb804a576fa48eb1', 'gas': '0xdbdfa', 'init': '0x600060006001f000', 'value': '0x0'}, 'result': {'address': '0xbd770416a3345f91e4b34576cb804a576fa48eb1', 'code': '0x', 'gasUsed': '0xffffffffffffc829'}, 'subtraces': 0, 'traceAddress': [0], 'type': 'create'}

**Besu · 26.11.3 · 88978bb4** (`besu/v26.11.3/linux-x86_64/openjdk-java-25`)

- [H09](../../../decisions/H09.md): Before Amsterdam a CREATE that fails its balance precheck emits a create frame with an error, no result and no children. record 1: expected {'error': '*', 'result': None, 'subtraces': 0, 'traceAddress': [0], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0xbd770416a3345f91e4b34576cb804a576fa48eb1', 'gas': '0xdbdfa', 'init': '0x600060006001f000', 'value': '0x0'}, 'result': {'address': '0xbd770416a3345f91e4b34576cb804a576fa48eb1', 'code': '0x', 'gasUsed': '0xffffffffffffc829'}, 'subtraces': 0, 'traceAddress': [0], 'type': 'create'}

</details>
