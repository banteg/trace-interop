# Delegate one hop

`trace_call` · transition · [All reports](../../README.md)

**What this checks:** Unrequested stateDiff is null. Output remains a byte string under every trace selection. Every operation names its op and has only the specified members; stack words and storage operands use minimal hex quantities at every depth. Failed frames have an error string; an exceptional halt carries result null. One EIP-7702 lookup selects the executed code. A precompile target has empty code. An empty target or an immediate invalid instruction executes no operations. The replay/raw root VM is an object with the frozen initcode or resolved one-hop execution code, 0x when no code runs. At every VM depth, every pc lies inside the code, PUSH matches bytecode, each step deducts its cost and a call or creation also receives its child leftover or, entering no frame, includes the gas it forwarded, subtraces appear only on calls and creations, MLOAD mem is its loaded word, call mem is the output window or the copied return data, and RETURN/REVERT report no mem. Root VM bytecode equals the independently frozen execution source.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.11.0 · a8548715](../../clients/anvil_release.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/transition/manifest.json) |
| [Anvil · 1.11.0-nightly · e0d6316a](../../clients/anvil_development.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/transition/manifest.json) |
| [Besu · 26.12.1 · fd5c6b04](../../clients/besu_release.md) | 1 call frames; output `0x` | ⚠️ Differs; ⚠️ result shape differs | [Response](../../../evidence/2026-12-23/eval/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/transition/manifest.json) |
| [Besu · 26.12-develop · 7c0b3058](../../clients/besu_development.md) | 1 call frames; output `0x` | ⚠️ Differs; ⚠️ result shape differs | [Response](../../../evidence/2026-12-23/eval/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/transition/manifest.json) |
| [Erigon · 3.9.0 · f18cfaa3](../../clients/erigon_release.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/transition/manifest.json) |
| [Erigon · 3.10.0-dev · 06e6448f](../../clients/erigon_development.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/transition/manifest.json) |
| [Geth · 1.17.12-stable · d3ba1c85](../../clients/go-ethereum_release.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/transition/manifest.json) |
| [Geth · 1.17.13-unstable · 9c1288ed](../../clients/go-ethereum_trace.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/transition/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/transition/manifest.json) |
| [Nethermind · 2.4.0-preview · e891d126](../../clients/nethermind_development.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/transition/manifest.json) |
| [Nimbus · 0.4.5 · 0ccd0218](../../clients/nimbus-el_development.md) | 1 call frames; output `0x` | ⚠️ Differs | [Response](../../../evidence/2026-12-23/eval/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/transition/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/transition/manifest.json) |
| [Reth · 2.12.1 · 9932dde7](../../clients/reth_development.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/transition/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "trace_call",
  "params": [
    {
      "data": "0xaabb",
      "gas": "0x7a120",
      "to": "0x0000000000000000000000000000000000001103"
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

- [H09](../../decisions/H09.md): Failed frames have an error string; an exceptional halt carries result null. First at traceAddress []: error 'Bad instruction', result omitted.
- Result shape at `trace/0`: {'action': {'callType': 'call', 'from': '0x0000000000000000000000000000000000000000', 'gas': '0x74ef8', 'input': '0xaabb', 'to': '0x0000000000000000000000000000000000001103', 'value': '0x0'}, 'error': 'Bad instruction', 'subtraces': 0, 'traceAddress': [], 'type': 'call'} is not valid under any of th

**Besu · 26.12.1 · fd5c6b04** (`besu/v26.12.1/linux-x86_64/openjdk-java-25`)

- [H09](../../decisions/H09.md): Failed frames have an error string; an exceptional halt carries result null. First at traceAddress []: error 'Bad instruction', result omitted.
- Result shape at `trace/0`: {'action': {'callType': 'call', 'from': '0x0000000000000000000000000000000000000000', 'gas': '0x74ef8', 'input': '0xaabb', 'to': '0x0000000000000000000000000000000000001103', 'value': '0x0'}, 'error': 'Bad instruction', 'subtraces': 0, 'traceAddress': [], 'type': 'call'} is not valid under any of th

**Nimbus · 0.4.5 · 0ccd0218** (`Nimbus/v0.4.5-0ccd0218/linux-amd64/Nim-2.4.4`)

- [H20](../../decisions/H20.md): An empty target or an immediate invalid instruction executes no operations. Observed 1 operations.

</details>
