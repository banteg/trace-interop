# Restored/get tail

`trace_get` · reorg-safe · [All reports](../../../README.md)

**What this checks:** Return the transaction-tree record at [], or null if absent. The transaction is in branch A’s canonical block 0x2a: the lookup returns its traces, the same as before the reorg. Compare the requested path with the transaction tree.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.12.1 · fd5c6b04](../../../clients/besu_release.md) | One frame, path `[]` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reorg-safe/manifest.json) |
| [Besu · 26.12-develop · 7c0b3058](../../../clients/besu_development.md) | One frame, path `[]` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reorg-safe/manifest.json) |
| [Erigon · 3.9.0 · f18cfaa3](../../../clients/erigon_release.md) | One frame, path `[]` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reorg-safe/manifest.json) |
| [Erigon · 3.10.0-dev · 06e6448f](../../../clients/erigon_development.md) | One frame, path `[]` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reorg-safe/manifest.json) |
| [Geth · 1.17.12-stable · d3ba1c85](../../../clients/go-ethereum_release.md) | One frame, path `[]` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reorg-safe/manifest.json) |
| [Geth · 1.17.13-unstable · 9c1288ed](../../../clients/go-ethereum_trace.md) | One frame, path `[]` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reorg-safe/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../../clients/nethermind_release.md) | One frame, path `[]` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reorg-safe/manifest.json) |
| [Nethermind · 2.4.0-preview · e891d126](../../../clients/nethermind_development.md) | One frame, path `[]` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reorg-safe/manifest.json) |
| [Nimbus · 0.4.5 · 0ccd0218](../../../clients/nimbus-el_development.md) | `null` | ⚠️ Differs | [Response](../../../../evidence/2026-12-23/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reorg-safe/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../../clients/reth_release.md) | One frame, path `[]` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reorg-safe/manifest.json) |
| [Reth · 2.12.1 · 9932dde7](../../../clients/reth_development.md) | One frame, path `[]` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reorg-safe/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "trace_get",
  "params": [
    "0xe4a4bd6a4fad4df86c1222128b9d79a1dd0686cf4a0e1d506731482b7266d483",
    []
  ]
}
```

**Nimbus · 0.4.5 · 0ccd0218** (`Nimbus/v0.4.5-0ccd0218/linux-amd64/Nim-2.4.4`)

- [H02](../../../decisions/H02.md): Compare the requested path with the transaction tree. Reference frames contradict the fixture: restored/transaction-tail: not a list of records with actions: None
- [H06](../../../decisions/H06.md): The transaction is in branch A’s canonical block 0x2a: the lookup returns its traces, the same as before the reorg. Reference {'action': {'callType': 'call', 'from': '0x7435ed30a8b4aeb0877cef0c6e8cffe834eb865f', 'gas': '0x0', 'input': '0x', 'to': '0x1f5bde34b4afc686; got None

</details>
