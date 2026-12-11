# Builtin halt

`trace_call` · transition · [All reports](../../README.md)

**What this checks:** Unrequested stateDiff is null. Output remains a byte string under every trace selection. Every operation names its op and has only the specified members; stack words and storage operands use minimal hex quantities at every depth. Failed frames have an error string; an exceptional halt carries result null. A failed BLS precompile reports the draft failure label and no success result.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.10.1 · 7c15a1dd](../../clients/anvil_release.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/transition/manifest.json) |
| [Anvil · 1.10.2-nightly · ebcdcce9](../../clients/anvil_development.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/transition/manifest.json) |
| [Besu · 26.11.3 · 88978bb4](../../clients/besu_release.md) | 1 call frames; nonempty output | ⚠️ Differs | [Response](../../../evidence/2026-12-11/supplement/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/transition/manifest.json) |
| [Besu · 26.12-develop · af034515](../../clients/besu_development.md) | 1 call frames; output `0x` | ⚠️ Differs; ⚠️ result shape differs | [Response](../../../evidence/2026-12-11/supplement/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/transition/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../clients/erigon_release.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/transition/manifest.json) |
| [Erigon · 3.10.0-dev · 6eb5bc7c](../../clients/erigon_development.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/transition/manifest.json) |
| [Geth · 1.17.12-unstable · a136837b](../../clients/go-ethereum_trace.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/transition/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | 1 call frames; output `0x` | ⚠️ Differs | [Response](../../../evidence/2026-12-11/supplement/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/transition/manifest.json) |
| [Nethermind · 2.4.0-preview · 167b641f](../../clients/nethermind_development.md) | 1 call frames; output `0x` | ⚠️ Differs | [Response](../../../evidence/2026-12-11/supplement/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/transition/manifest.json) |
| [Nimbus · 0.4.5 · e2f4acfe](../../clients/nimbus-el_development.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/transition/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/transition/manifest.json) |
| [Reth · 2.12.1 · 94cda3c9](../../clients/reth_development.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/transition/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "trace_call",
  "params": [
    {
      "data": "0x01",
      "gas": "0x7a120",
      "to": "0x000000000000000000000000000000000000000b"
    },
    [
      "trace",
      "vmTrace"
    ],
    "latest"
  ]
}
```

**Besu · 26.12-develop · af034515** (`besu/v26.12-develop-af03451/linux-x86_64/openjdk-java-25`)

- [H09](../../decisions/H09.md): A failed BLS precompile reports the draft failure label and no success result. record 0: expected {'error': 'Built-in failed', 'result': None, 'traceAddress': [], 'type': 'call'}, got {'action': {'callType': 'call', 'from': '0x0000000000000000000000000000000000000000', 'gas': '0x74f08', 'input': '0x01', 'to': '0x000000000000000000000000000000000000000b', 'value': '0x0'}, 'error': 'Precompile error', 'subtraces': 0, 'traceAddress': [], 'type': 'call'}
- Result shape at `trace/0`: {'action': {'callType': 'call', 'from': '0x0000000000000000000000000000000000000000', 'gas': '0x74f08', 'input': '0x01', 'to': '0x000000000000000000000000000000000000000b', 'value': '0x0'}, 'error': 'Precompile error', 'subtraces': 0, 'traceAddress': [], 'type': 'call'} is not valid under any of the

**Besu · 26.11.3 · 88978bb4** (`besu/v26.11.3/linux-x86_64/openjdk-java-25`)

- [H09](../../decisions/H09.md): A failed BLS precompile reports the draft failure label and no success result. record 0: expected {'error': 'Built-in failed', 'result': None, 'traceAddress': [], 'type': 'call'}, got {'action': {'callType': 'call', 'from': '0x0000000000000000000000000000000000000000', 'gas': '0x74f08', 'input': '0x01', 'to': '0x000000000000000000000000000000000000000b', 'value': '0x0'}, 'result': {'gasUsed': '0x177', 'output': '0x'}, 'revertReason': '0x696e76616c696420696e70757420706172616d65746572732c20696e76616c696420696e707574206c656e67746820666f72204731206164646974696f6e', 'subtraces': 0, 'traceAddress': [], 'type': 'call'}

**Nethermind · 2.4.0-preview · 167b641f** (`2.4.0-preview+167b641f`)

- [H09](../../decisions/H09.md): A failed BLS precompile reports the draft failure label and no success result. record 0: expected {'error': 'Built-in failed', 'result': None, 'traceAddress': [], 'type': 'call'}, got {'action': {'callType': 'call', 'from': '0x0000000000000000000000000000000000000000', 'gas': '0x74f08', 'input': '0x01', 'to': '0x000000000000000000000000000000000000000b', 'value': '0x0'}, 'error': 'Out of gas', 'result': None, 'subtraces': 0, 'traceAddress': [], 'type': 'call'}

**Nethermind · 2.3.0 · 8b187c8c** (`2.3.0+8b187c8c`)

- [H09](../../decisions/H09.md): A failed BLS precompile reports the draft failure label and no success result. record 0: expected {'error': 'Built-in failed', 'result': None, 'traceAddress': [], 'type': 'call'}, got {'action': {'callType': 'call', 'from': '0x0000000000000000000000000000000000000000', 'gas': '0x74f08', 'input': '0x01', 'to': '0x000000000000000000000000000000000000000b', 'value': '0x0'}, 'error': 'Out of gas', 'result': None, 'subtraces': 0, 'traceAddress': [], 'type': 'call'}

</details>
