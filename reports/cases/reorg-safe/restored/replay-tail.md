# Restored/replay tail

`trace_replayTransaction` · reorg-safe · [All reports](../../../README.md)

**What this checks:** Individual replay includes its transactionHash. Unrequested vmTrace is null. Unrequested stateDiff is null. Output remains a byte string under every trace selection. The transaction is in branch A’s canonical block 0x2a: the lookup returns its traces, the same as before the reorg.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.11.3 · 88978bb4](../../../clients/besu_release.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-06/coverage/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/reorg-safe/manifest.json) |
| [Besu · 26.12-develop · affbd0b3](../../../clients/besu_development.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-06/coverage/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/reorg-safe/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../../clients/erigon_release.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-06/coverage/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/reorg-safe/manifest.json) |
| [Erigon · 3.10.0-dev · b7164237](../../../clients/erigon_development.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-06/coverage/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/reorg-safe/manifest.json) |
| [Geth · 1.17.12-unstable · 91bc0a94](../../../clients/go-ethereum_trace.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-06/coverage/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/reorg-safe/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../../clients/nethermind_release.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-06/coverage/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/reorg-safe/manifest.json) |
| [Nethermind · 2.4.0-preview · 7f868247](../../../clients/nethermind_development.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-06/coverage/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/reorg-safe/manifest.json) |
| [Reth · 2.11.0 · b9abbcc1](../../../clients/reth_release.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-06/coverage/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/reorg-safe/manifest.json) |
| [Reth · 2.11.0 · e8dbfd2f](../../../clients/reth_development.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-06/coverage/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/reorg-safe/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "trace_replayTransaction",
  "params": [
    "0xe4a4bd6a4fad4df86c1222128b9d79a1dd0686cf4a0e1d506731482b7266d483",
    [
      "trace"
    ]
  ]
}
```

</details>
