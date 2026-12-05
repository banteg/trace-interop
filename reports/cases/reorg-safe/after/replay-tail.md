# After/replay tail

`trace_replayTransaction` · reorg-safe · [All reports](../../../README.md)

**What this checks:** After the switch the transaction’s block 0x2a is replaced and branch B does not include it: the lookup returns null, never branch A’s traces or an error. Return one complete JSON-RPC response; never wrap an error envelope as a successful result. Assess the declared property.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.11.3 · 88978bb4](../../../clients/besu_release.md) | `null` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-06/coverage/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/reorg-safe/manifest.json) |
| [Besu · 26.12-develop · affbd0b3](../../../clients/besu_development.md) | `null` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-06/coverage/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/reorg-safe/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../../clients/erigon_release.md) | `null` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-06/coverage/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/reorg-safe/manifest.json) |
| [Erigon · 3.10.0-dev · b7164237](../../../clients/erigon_development.md) | `null` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-06/coverage/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/reorg-safe/manifest.json) |
| [Geth · 1.17.12-unstable · 91bc0a94](../../../clients/go-ethereum_trace.md) | `null` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-06/coverage/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/reorg-safe/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../../clients/nethermind_release.md) | Incomplete or malformed JSON | ⚠️ Differs | [Response](../../../../evidence/2026-12-06/coverage/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/reorg-safe/manifest.json) |
| [Nethermind · 2.4.0-preview · 7f868247](../../../clients/nethermind_development.md) | Incomplete or malformed JSON | ⚠️ Differs | [Response](../../../../evidence/2026-12-06/coverage/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/reorg-safe/manifest.json) |
| [Reth · 2.11.0 · b9abbcc1](../../../clients/reth_release.md) | `null` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-06/coverage/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/reorg-safe/manifest.json) |
| [Reth · 2.11.0 · e8dbfd2f](../../../clients/reth_development.md) | `null` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-06/coverage/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-06/coverage/reorg-safe/manifest.json) |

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

**Nethermind · 2.4.0-preview · 7f868247** (`2.4.0-preview+7f868247`)

- [H25](../../../decisions/H25.md): Return one complete JSON-RPC response; never wrap an error envelope as a successful result.
- [H06](../../../decisions/H06.md): Assess the declared property. Cannot inspect this property: malformed_json.

**Nethermind · 2.3.0 · 8b187c8c** (`2.3.0+8b187c8c`)

- [H25](../../../decisions/H25.md): Return one complete JSON-RPC response; never wrap an error envelope as a successful result.
- [H06](../../../decisions/H06.md): Assess the declared property. Cannot inspect this property: malformed_json.

</details>
