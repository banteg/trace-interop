# Fork/call create precheck

`trace_call` · amsterdam · [All reports](../../../README.md)

**What this checks:** Unrequested vmTrace is null. Unrequested stateDiff is null. Output remains a byte string under every trace selection. Every creation names its creationMethod; a successful one uses address, code and gasUsed. The failed precheck creates no child and does not fail its parent after activation. From Amsterdam a CREATE that fails its balance precheck opens no frame: the trace is the root alone.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.12.1 · fd5c6b04](../../../clients/besu_release.md) | 2 call frames; output `0x` | ⚠️ Differs | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |
| [Besu · 26.12-develop · 7c0b3058](../../../clients/besu_development.md) | 2 call frames; output `0x` | ⚠️ Differs | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |
| [Erigon · 3.9.0 · f18cfaa3](../../../clients/erigon_release.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |
| [Erigon · 3.10.0-dev · 06e6448f](../../../clients/erigon_development.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |
| [Geth · 1.17.12-stable · d3ba1c85](../../../clients/go-ethereum_release.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |
| [Geth · 1.17.13-unstable · 9c1288ed](../../../clients/go-ethereum_trace.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../../clients/nethermind_release.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |
| [Nethermind · 2.4.0-preview · e891d126](../../../clients/nethermind_development.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |
| [Nimbus · 0.4.5 · 0ccd0218](../../../clients/nimbus-el_development.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../../clients/reth_release.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |
| [Reth · 2.12.1 · 9932dde7](../../../clients/reth_development.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/amsterdam/manifest.json) |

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
    "0x3c"
  ]
}
```

**Besu · 26.12-develop · 7c0b3058** (`besu/v26.12-develop-7c0b305/linux-x86_64/openjdk-java-25`)

- [H29](../../../decisions/H29.md): The failed precheck creates no child and does not fail its parent after activation. record 0: expected {'error': None, 'subtraces': 0, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x0000000000000000000000000000000000000000', 'gas': '0xc16f2', 'init': '0x600060006001f000', 'value': '0x0'}, 'result': {'address': '0xbd770416a3345f91e4b34576cb804a576fa48eb1', 'code': '0x', 'gasUsed': '0x2ee9'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}
- [H09](../../../decisions/H09.md): From Amsterdam a CREATE that fails its balance precheck opens no frame: the trace is the root alone. record 0: expected {'subtraces': 0, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x0000000000000000000000000000000000000000', 'gas': '0xc16f2', 'init': '0x600060006001f000', 'value': '0x0'}, 'result': {'address': '0xbd770416a3345f91e4b34576cb804a576fa48eb1', 'code': '0x', 'gasUsed': '0x2ee9'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}

**Besu · 26.12.1 · fd5c6b04** (`besu/v26.12.1/linux-x86_64/openjdk-java-25`)

- [H29](../../../decisions/H29.md): The failed precheck creates no child and does not fail its parent after activation. record 0: expected {'error': None, 'subtraces': 0, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x0000000000000000000000000000000000000000', 'gas': '0xc16f2', 'init': '0x600060006001f000', 'value': '0x0'}, 'result': {'address': '0xbd770416a3345f91e4b34576cb804a576fa48eb1', 'code': '0x', 'gasUsed': '0x2ee9'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}
- [H09](../../../decisions/H09.md): From Amsterdam a CREATE that fails its balance precheck opens no frame: the trace is the root alone. record 0: expected {'subtraces': 0, 'traceAddress': [], 'type': 'create'}, got {'action': {'creationMethod': 'create', 'from': '0x0000000000000000000000000000000000000000', 'gas': '0xc16f2', 'init': '0x600060006001f000', 'value': '0x0'}, 'result': {'address': '0xbd770416a3345f91e4b34576cb804a576fa48eb1', 'code': '0x', 'gasUsed': '0x2ee9'}, 'subtraces': 1, 'traceAddress': [], 'type': 'create'}

</details>
