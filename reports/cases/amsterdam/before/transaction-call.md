# Before/transaction call

`trace_transaction` · amsterdam · [All reports](../../../README.md)

**What this checks:** A mined call’s root frame enters with the transaction gas less the intrinsic gas and carries no state gas member before Amsterdam. Trace roots preserve the frozen transaction inventory and recovered senders in canonical order.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.11.3 · 88978bb4](../../../clients/besu_release.md) | 1 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-06/coverage/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/amsterdam/manifest.json) |
| [Besu · 26.12-develop · affbd0b3](../../../clients/besu_development.md) | 1 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-06/coverage/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/amsterdam/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../../clients/erigon_release.md) | 1 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-06/coverage/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/amsterdam/manifest.json) |
| [Erigon · 3.10.0-dev · b7164237](../../../clients/erigon_development.md) | 1 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-06/coverage/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/amsterdam/manifest.json) |
| [Geth · 1.17.12-unstable · 91bc0a94](../../../clients/go-ethereum_trace.md) | 1 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-06/coverage/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/amsterdam/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../../clients/nethermind_release.md) | 1 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-06/coverage/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/amsterdam/manifest.json) |
| [Nethermind · 2.4.0-preview · 7f868247](../../../clients/nethermind_development.md) | 1 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-06/coverage/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/amsterdam/manifest.json) |
| [Reth · 2.11.0 · b9abbcc1](../../../clients/reth_release.md) | 1 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-06/coverage/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/amsterdam/manifest.json) |
| [Reth · 2.11.0 · e8dbfd2f](../../../clients/reth_development.md) | 1 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-06/coverage/amsterdam/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/amsterdam/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "trace_transaction",
  "params": [
    "0x2320eb9ed3dc5872492db36c665dd85903df5672389b3c870236b6b4b0f43e5d"
  ]
}
```

</details>
