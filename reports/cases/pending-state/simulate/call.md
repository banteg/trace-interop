# Simulate/call

`trace_call` · pending-state · [All reports](../../../README.md)

**What this checks:** Accept pending only with a real pending environment, the block after the head; otherwise reject it (-32602 recommended), never evaluating latest instead. A pending simulation executes at head + 1 on the post-state of the pooled transfer, or rejects pending when it is unavailable. Unrequested vmTrace is null. Unrequested stateDiff is null. Output remains a byte string under every trace selection. Every creation names its creationMethod; a successful one uses address, code and gasUsed.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.12.1 · fd5c6b04](../../../clients/besu_release.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/pending-state/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/pending-state/manifest.json) |
| [Besu · 26.12-develop · 7c0b3058](../../../clients/besu_development.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/pending-state/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/pending-state/manifest.json) |
| [Erigon · 3.9.0 · f18cfaa3](../../../clients/erigon_release.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/pending-state/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/pending-state/manifest.json) |
| [Erigon · 3.10.0-dev · 06e6448f](../../../clients/erigon_development.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/pending-state/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/pending-state/manifest.json) |
| [Geth · 1.17.12-stable · d3ba1c85](../../../clients/go-ethereum_release.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/pending-state/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/pending-state/manifest.json) |
| [Geth · 1.17.13-unstable · 9c1288ed](../../../clients/go-ethereum_trace.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/pending-state/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/pending-state/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../../clients/nethermind_release.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/pending-state/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/pending-state/manifest.json) |
| [Nethermind · 2.4.0-preview · e891d126](../../../clients/nethermind_development.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/pending-state/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/pending-state/manifest.json) |
| [Nimbus · 0.4.5 · 0ccd0218](../../../clients/nimbus-el_development.md) | 1 call frames; nonempty output | ⚠️ Differs | [Response](../../../../evidence/2026-12-23/eval/pending-state/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/pending-state/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../../clients/reth_release.md) | 1 call frames; nonempty output | ⚠️ Differs | [Response](../../../../evidence/2026-12-23/eval/pending-state/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/pending-state/manifest.json) |
| [Reth · 2.12.1 · 9932dde7](../../../clients/reth_development.md) | 1 call frames; nonempty output | ⚠️ Differs | [Response](../../../../evidence/2026-12-23/eval/pending-state/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/pending-state/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "trace_call",
  "params": [
    {
      "data": "0x436000527300000000000000000000000000000000000009313160205260406000f3",
      "from": "0x7435ed30a8b4aeb0877cef0c6e8cffe834eb865f",
      "gas": "0x927c0",
      "gasPrice": "0x77359400"
    },
    [
      "trace"
    ],
    "pending"
  ]
}
```

**Nimbus · 0.4.5 · 0ccd0218** (`Nimbus/v0.4.5-0ccd0218/linux-amd64/Nim-2.4.4`)

- [H32](../../../decisions/H32.md): A pending simulation executes at head + 1 on the post-state of the pooled transfer, or rejects pending when it is unavailable. Expected NUMBER 49 and balance 1 wei. Observed 0x00000000000000000000000000000000000000000000000000000000000000300000000000000000000000000000000000000000000000000000000000000000.

**Reth · 2.12.1 · 9932dde7** (`Reth Version: 2.12.1+9932dde7`)

- [H32](../../../decisions/H32.md): A pending simulation executes at head + 1 on the post-state of the pooled transfer, or rejects pending when it is unavailable. NUMBER 49 but balance zero. Both pending headers contain the transfer.

**Reth · 2.12.1 · 749867fe** (`Reth Version: 2.12.1+749867fe`)

- [H32](../../../decisions/H32.md): A pending simulation executes at head + 1 on the post-state of the pooled transfer, or rejects pending when it is unavailable. NUMBER 49 but balance zero. Both pending headers contain the transfer.

</details>
