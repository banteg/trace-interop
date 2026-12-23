# Create ef prefix

`trace_call` · probes-prague · [All reports](../../README.md)

**What this checks:** Unrequested vmTrace is null. Unrequested stateDiff is null. Output remains a byte string under every trace selection. Every creation names its creationMethod; a successful one uses address, code and gasUsed. Failed frames have an error string; an exceptional halt carries result null. The failed creation frame has an error and no result; the caller continues. Code beginning with 0xEF (EIP-3541) fails the creation with "Invalid code", as OpenEthereum reports it. The caller sees CREATE push 0.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.11.0 · a8548715](../../clients/anvil_release.md) | 2 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-prague/manifest.json) |
| [Anvil · 1.11.0-nightly · e0d6316a](../../clients/anvil_development.md) | 2 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-prague/manifest.json) |
| [Besu · 26.12.1 · fd5c6b04](../../clients/besu_release.md) | 2 call frames; nonempty output | ⚠️ Differs; ⚠️ result shape differs | [Response](../../../evidence/2026-12-23/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-prague/manifest.json) |
| [Besu · 26.12-develop · 7c0b3058](../../clients/besu_development.md) | 2 call frames; nonempty output | ⚠️ Differs; ⚠️ result shape differs | [Response](../../../evidence/2026-12-23/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-prague/manifest.json) |
| [Erigon · 3.9.0 · f18cfaa3](../../clients/erigon_release.md) | 2 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-prague/manifest.json) |
| [Erigon · 3.10.0-dev · 06e6448f](../../clients/erigon_development.md) | 2 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-prague/manifest.json) |
| [Geth · 1.17.12-stable · d3ba1c85](../../clients/go-ethereum_release.md) | 2 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-prague/manifest.json) |
| [Geth · 1.17.13-unstable · 9c1288ed](../../clients/go-ethereum_trace.md) | 2 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-prague/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | 2 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-prague/manifest.json) |
| [Nethermind · 2.4.0-preview · e891d126](../../clients/nethermind_development.md) | 2 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-prague/manifest.json) |
| [Nimbus · 0.4.5 · 0ccd0218](../../clients/nimbus-el_development.md) | 2 call frames; nonempty output | ⚠️ Differs | [Response](../../../evidence/2026-12-23/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-prague/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | 2 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-prague/manifest.json) |
| [Reth · 2.12.1 · 9932dde7](../../clients/reth_development.md) | 2 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-prague/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "trace_call",
  "params": [
    {
      "data": "0x6960ef60005360016000f3600052600a60166000f060005260206000f3",
      "from": "0x7e5f4552091a69125d5dfcb7b8c2659029395bdf",
      "gas": "0x4c4b40",
      "gasPrice": "0x77359400"
    },
    [
      "trace"
    ],
    "latest"
  ]
}
```

**Besu · 26.12-develop · 7c0b3058** (`besu/v26.12-develop-7c0b305/linux-x86_64/openjdk-java-25`)

- [H09](../../decisions/H09.md): Code beginning with 0xEF (EIP-3541) fails the creation with "Invalid code", as OpenEthereum reports it. Expected {'error': 'Invalid code'}; got {'action': {'creationMethod': 'create', 'from': '0x00de48310d77a4d56aa400248b0b1613508f5b73', 'gas': '0x49d1a1', 'init': '0x60ef60005360016000f3', 'value': '0x0'}, 'error': 'Code is invalid', 'subtraces': 0, 'traceAddress': [0], 'type': 'create'}
- Result shape at `trace/1`: {'action': {'creationMethod': 'create', 'from': '0x00de48310d77a4d56aa400248b0b1613508f5b73', 'gas': '0x49d1a1', 'init': '0x60ef60005360016000f3', 'value': '0x0'}, 'error': 'Code is invalid', 'subtraces': 0, 'traceAddress': [0], 'type': 'create'} is not valid under any of the given schemas

**Besu · 26.12.1 · fd5c6b04** (`besu/v26.12.1/linux-x86_64/openjdk-java-25`)

- [H09](../../decisions/H09.md): Code beginning with 0xEF (EIP-3541) fails the creation with "Invalid code", as OpenEthereum reports it. Expected {'error': 'Invalid code'}; got {'action': {'creationMethod': 'create', 'from': '0x00de48310d77a4d56aa400248b0b1613508f5b73', 'gas': '0x49d1a1', 'init': '0x60ef60005360016000f3', 'value': '0x0'}, 'error': 'Code is invalid', 'subtraces': 0, 'traceAddress': [0], 'type': 'create'}
- Result shape at `trace/1`: {'action': {'creationMethod': 'create', 'from': '0x00de48310d77a4d56aa400248b0b1613508f5b73', 'gas': '0x49d1a1', 'init': '0x60ef60005360016000f3', 'value': '0x0'}, 'error': 'Code is invalid', 'subtraces': 0, 'traceAddress': [0], 'type': 'create'} is not valid under any of the given schemas

**Nimbus · 0.4.5 · 0ccd0218** (`Nimbus/v0.4.5-0ccd0218/linux-amd64/Nim-2.4.4`)

- [H09](../../decisions/H09.md): Code beginning with 0xEF (EIP-3541) fails the creation with "Invalid code", as OpenEthereum reports it. Expected {'error': 'Invalid code'}; got {'action': {'creationMethod': 'create', 'from': '0x00de48310d77a4d56aa400248b0b1613508f5b73', 'gas': '0x49d1a1', 'init': '0x60ef60005360016000f3', 'value': '0x0'}, 'error': 'Out of gas', 'result': None, 'subtraces': 0, 'traceAddress': [0], 'type': 'create'}

</details>
