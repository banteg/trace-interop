# Before/call create precheck

`trace_call` · amsterdam · [All reports](../../../README.md)

**What this checks:** Unrequested vmTrace is null. Unrequested stateDiff is null. Output remains a byte string under every trace selection. Every creation names its creationMethod; a successful one uses address, code and gasUsed. Before activation the failed attempt occupies the first child position. Before Amsterdam a CREATE that fails its balance precheck emits a create frame with an error, no result and no children. Failed frames have an error string; an exceptional halt carries result null.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.12.1 · fd5c6b04](../../../clients/besu_release.md) | 2 call frames; output `0x` | ⚠️ Differs | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |
| [Besu · 26.12-develop · 7c0b3058](../../../clients/besu_development.md) | 2 call frames; output `0x` | ⚠️ Differs | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |
| [Erigon · 3.9.0 · f18cfaa3](../../../clients/erigon_release.md) | 2 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |
| [Erigon · 3.10.0-dev · 06e6448f](../../../clients/erigon_development.md) | 2 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |
| [Geth · 1.17.12-stable · d3ba1c85](../../../clients/go-ethereum_release.md) | 2 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |
| [Geth · 1.17.13-unstable · 9c1288ed](../../../clients/go-ethereum_trace.md) | 2 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../../clients/nethermind_release.md) | 2 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |
| [Nethermind · 2.4.0-preview · e891d126](../../../clients/nethermind_development.md) | 2 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |
| [Nimbus · 0.4.5 · 0ccd0218](../../../clients/nimbus-el_development.md) | 1 call frames; output `0x` | ⚠️ Differs | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../../clients/reth_release.md) | 2 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |
| [Reth · 2.12.1 · 9932dde7](../../../clients/reth_development.md) | 2 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |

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

**Besu · 26.12-develop · 7c0b3058** (`besu/v26.12-develop-7c0b305/linux-x86_64/openjdk-java-25`)

- [H09](../../../decisions/H09.md): Before Amsterdam a CREATE that fails its balance precheck emits a create frame with an error, no result and no children. record 1: expected {'error': '*', 'result': None, 'subtraces': 0, 'traceAddress': [0], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0xbd770416a3345f91e4b34576cb804a576fa48eb1', 'gas': '0xdbdfa', 'init': '0x600060006001f000', 'value': '0x0'}, 'result': {'address': '0xbd770416a3345f91e4b34576cb804a576fa48eb1', 'code': '0x', 'gasUsed': '0xffffffffffffc829'}, 'subtraces': 0, 'traceAddress': [0], 'type': 'create'}

**Besu · 26.12.1 · fd5c6b04** (`besu/v26.12.1/linux-x86_64/openjdk-java-25`)

- [H09](../../../decisions/H09.md): Before Amsterdam a CREATE that fails its balance precheck emits a create frame with an error, no result and no children. record 1: expected {'error': '*', 'result': None, 'subtraces': 0, 'traceAddress': [0], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0xbd770416a3345f91e4b34576cb804a576fa48eb1', 'gas': '0xdbdfa', 'init': '0x600060006001f000', 'value': '0x0'}, 'result': {'address': '0xbd770416a3345f91e4b34576cb804a576fa48eb1', 'code': '0x', 'gasUsed': '0xffffffffffffc829'}, 'subtraces': 0, 'traceAddress': [0], 'type': 'create'}

**Nimbus · 0.4.5 · 0ccd0218** (`Nimbus/v0.4.5-0ccd0218/linux-amd64/Nim-2.4.4`)

- [H29](../../../decisions/H29.md): Before activation the failed attempt occupies the first child position. record 0: expected {'error': None, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x0000000000000000000000000000000000000000', 'gas': '0xe72da', 'init': '0x600060006001f000', 'value': '0x0'}, 'result': {'address': '0xbd770416a3345f91e4b34576cb804a576fa48eb1', 'code': '0x', 'gasUsed': '0x7d09'}, 'subtraces': 0, 'traceAddress': [], 'type': 'create'}
- [H09](../../../decisions/H09.md): Before Amsterdam a CREATE that fails its balance precheck emits a create frame with an error, no result and no children. record 0: expected {'subtraces': 1, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x0000000000000000000000000000000000000000', 'gas': '0xe72da', 'init': '0x600060006001f000', 'value': '0x0'}, 'result': {'address': '0xbd770416a3345f91e4b34576cb804a576fa48eb1', 'code': '0x', 'gasUsed': '0x7d09'}, 'subtraces': 0, 'traceAddress': [], 'type': 'create'}

</details>
