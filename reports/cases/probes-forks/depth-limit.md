# Depth limit

`trace_call` · probes-forks · [All reports](../../README.md)

**What this checks:** Unrequested vmTrace is null. Unrequested stateDiff is null. Output remains a byte string under every trace selection. Every creation names its creationMethod; a successful one uses address, code and gasUsed. Explicit zero-fee unsigned execution is accepted; fee environment and accounting are checked separately. Under the deepest executed frame, at depth 1024, the CALL and CREATE that fail the depth precheck each emit a failed frame with no result and no subtraces. A CALL or CREATE that fails the depth precheck has error "Max call depth exceeded". No frame of the recursion reports more gasUsed than the gas it was given. Failed frames have an error string; an exceptional halt carries result null.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.12.1 · fd5c6b04](../../clients/besu_release.md) | 1027 call frames; output `0x` | ⚠️ Differs | [Response](../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |
| [Besu · 26.12-develop · 7c0b3058](../../clients/besu_development.md) | 1027 call frames; output `0x` | ⚠️ Differs | [Response](../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |
| [Erigon · 3.9.0 · f18cfaa3](../../clients/erigon_release.md) | 1028 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |
| [Erigon · 3.10.0-dev · 06e6448f](../../clients/erigon_development.md) | 1028 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |
| [Geth · 1.17.12-stable · d3ba1c85](../../clients/go-ethereum_release.md) | 1028 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |
| [Geth · 1.17.13-unstable · 9c1288ed](../../clients/go-ethereum_trace.md) | 1028 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | 1028 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |
| [Nethermind · 2.4.0-preview · e891d126](../../clients/nethermind_development.md) | 1028 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |
| [Nimbus · 0.4.5 · 0ccd0218](../../clients/nimbus-el_development.md) | 1026 call frames; output `0x` | ⚠️ Differs | [Response](../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | 1028 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |
| [Reth · 2.12.1 · 9932dde7](../../clients/reth_development.md) | 1028 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "trace_call",
  "params": [
    {
      "data": "0x60296022600039602960006000f060006000600060006000856102005a03f1505000601e80600b6000396000f360006000600060006000306102005a03f1601c57600060006000f0505b00",
      "from": "0x7435ed30a8b4aeb0877cef0c6e8cffe834eb865f",
      "gas": "0x200000",
      "gasPrice": "0x0"
    },
    [
      "trace"
    ],
    "0x3"
  ]
}
```

**Besu · 26.12-develop · 7c0b3058** (`besu/v26.12-develop-7c0b305/linux-x86_64/openjdk-java-25`)

- [H29](../../decisions/H29.md): Under the deepest executed frame, at depth 1024, the CALL and CREATE that fail the depth precheck each emit a failed frame with no result and no subtraces. Deepest executed frame at depth 1025 with subtraces 0; attempts beyond it (type, error, result, subtraces): [].
- [H09](../../decisions/H09.md): A CALL or CREATE that fails the depth precheck has error "Max call depth exceeded". No failed attempts ['call', 'create'] under the deepest executed frame at depth 1025.
- [H09](../../decisions/H09.md): No frame of the recursion reports more gasUsed than the gas it was given. 2 of 1027 frames; first at depth 1: gasUsed 18446744073709526259 of 1977046 gas.

**Besu · 26.12.1 · fd5c6b04** (`besu/v26.12.1/linux-x86_64/openjdk-java-25`)

- [H29](../../decisions/H29.md): Under the deepest executed frame, at depth 1024, the CALL and CREATE that fail the depth precheck each emit a failed frame with no result and no subtraces. Deepest executed frame at depth 1025 with subtraces 0; attempts beyond it (type, error, result, subtraces): [].
- [H09](../../decisions/H09.md): A CALL or CREATE that fails the depth precheck has error "Max call depth exceeded". No failed attempts ['call', 'create'] under the deepest executed frame at depth 1025.
- [H09](../../decisions/H09.md): No frame of the recursion reports more gasUsed than the gas it was given. 2 of 1027 frames; first at depth 1: gasUsed 18446744073709526259 of 1977046 gas.

**Nimbus · 0.4.5 · 0ccd0218** (`Nimbus/v0.4.5-0ccd0218/linux-amd64/Nim-2.4.4`)

- [H29](../../decisions/H29.md): Under the deepest executed frame, at depth 1024, the CALL and CREATE that fail the depth precheck each emit a failed frame with no result and no subtraces. Deepest executed frame at depth 1024 with subtraces 0; attempts beyond it (type, error, result, subtraces): [].
- [H09](../../decisions/H09.md): A CALL or CREATE that fails the depth precheck has error "Max call depth exceeded". No failed attempts ['call', 'create'] under the deepest executed frame at depth 1024.

</details>
