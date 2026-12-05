# Replay revert trace

`trace_replayTransaction` · initial · [All reports](../../README.md)

**What this checks:** Individual replay includes its transactionHash. Unrequested vmTrace is null. Unrequested stateDiff is null. Output remains a byte string under every trace selection. Failed frames have an error string; an exceptional halt carries result null. A REVERT frame keeps result {gasUsed, output}; a reverted CREATE has no address or code. The fixture REVERT frame preserves its exact return bytes and opcode gas, regardless of error wording. The method responds without Method not found (-32601).

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.10.1 · 7c15a1dd](../../clients/anvil_release.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/initial/manifest.json) |
| [Anvil · 1.10.2-nightly · ff1ee578](../../clients/anvil_development.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/initial/manifest.json) |
| [Besu · 26.11.3 · 88978bb4](../../clients/besu_release.md) | 1 call frames; output `0x` | ⚠️ Differs; ⚠️ result shape differs | [Response](../../../evidence/2026-12-05/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/initial/manifest.json) |
| [Besu · 26.12-develop · affbd0b3](../../clients/besu_development.md) | 1 call frames; output `0x` | ⚠️ Differs; ⚠️ result shape differs | [Response](../../../evidence/2026-12-05/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/initial/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../clients/erigon_release.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/initial/manifest.json) |
| [Erigon · 3.10.0-dev · b7164237](../../clients/erigon_development.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/initial/manifest.json) |
| [Geth · 1.17.12-unstable · 91bc0a94](../../clients/go-ethereum_trace.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/initial/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/initial/manifest.json) |
| [Nethermind · 2.4.0-preview · 7f868247](../../clients/nethermind_development.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/initial/manifest.json) |
| [Reth · 2.11.0 · b9abbcc1](../../clients/reth_release.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/initial/manifest.json) |
| [Reth · 2.11.0 · e8dbfd2f](../../clients/reth_development.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/initial/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "trace_replayTransaction",
  "params": [
    "0x827f578f78815feb24e5d992addb5d6d184958aad72d02c213271f4b4ac780ae",
    [
      "trace"
    ]
  ]
}
```

**Besu · 26.12-develop · affbd0b3** (`besu/v26.12-develop-affbd0b/linux-x86_64/openjdk-java-25`)

- [H09](../../decisions/H09.md): A REVERT frame keeps result {gasUsed, output}; a reverted CREATE has no address or code. First at traceAddress []: error 'Reverted', result null.
- [H09](../../decisions/H09.md): The fixture REVERT frame preserves its exact return bytes and opcode gas, regardless of error wording. Expected output 0x08c379a00000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000a75736572206572726f72, gasUsed 0x889; derived from frozen bytecode.
- Result shape at `/`: {'output': '0x', 'revertReason': '0x08c379a00000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000a75736572206572726f72', 'stateDiff': None, 'trace': [{'action': {'callType': 'call', 'from': '0x7435ed30a8b4aeb0877cef0c6e8cffe83

**Besu · 26.11.3 · 88978bb4** (`besu/v26.11.3/linux-x86_64/openjdk-java-25`)

- [H09](../../decisions/H09.md): A REVERT frame keeps result {gasUsed, output}; a reverted CREATE has no address or code. First at traceAddress []: error 'Reverted', result null.
- [H09](../../decisions/H09.md): The fixture REVERT frame preserves its exact return bytes and opcode gas, regardless of error wording. Expected output 0x08c379a00000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000a75736572206572726f72, gasUsed 0x889; derived from frozen bytecode.
- Result shape at `/`: {'output': '0x', 'revertReason': '0x08c379a00000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000a75736572206572726f72', 'stateDiff': None, 'trace': [{'action': {'callType': 'call', 'from': '0x7435ed30a8b4aeb0877cef0c6e8cffe83

</details>
