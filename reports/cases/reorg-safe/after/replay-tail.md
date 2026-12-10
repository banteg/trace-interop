# After/replay tail

`trace_replayTransaction` · reorg-safe · [All reports](../../../README.md)

**What this checks:** After the switch the transaction’s block 0x2a is replaced and branch B does not include it: the lookup returns null, never branch A’s traces or an error. Return one complete JSON-RPC response; never wrap an error envelope as a successful result. Assess the declared property. Assess this declared topic case.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.11.3 · 88978bb4](../../../clients/besu_release.md) | `null` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-10/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/reorg-safe/manifest.json) |
| [Besu · 26.12-develop · af034515](../../../clients/besu_development.md) | `null` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-10/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/reorg-safe/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../../clients/erigon_release.md) | `null` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-10/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/reorg-safe/manifest.json) |
| [Erigon · 3.10.0-dev · 6eb5bc7c](../../../clients/erigon_development.md) | `null` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-10/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/reorg-safe/manifest.json) |
| [Geth · 1.17.12-unstable · a136837b](../../../clients/go-ethereum_trace.md) | `null` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-10/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/reorg-safe/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../../clients/nethermind_release.md) | Incomplete or malformed JSON | ⚠️ Differs | [Response](../../../../evidence/2026-12-10/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/reorg-safe/manifest.json) |
| [Nethermind · 2.4.0-preview · 167b641f](../../../clients/nethermind_development.md) | Incomplete or malformed JSON | ⚠️ Differs | [Response](../../../../evidence/2026-12-10/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/reorg-safe/manifest.json) |
| [Nimbus · 0.4.5 · e2f4acfe](../../../clients/nimbus-el_development.md) | Setup incomplete; not assessed | ⚪ Not assessed | [Response](../../../../evidence/2026-12-10/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/reorg-safe/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../../clients/reth_release.md) | `null` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-10/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/reorg-safe/manifest.json) |
| [Reth · 2.12.1 · 94cda3c9](../../../clients/reth_development.md) | `null` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-10/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-10/eval/reorg-safe/manifest.json) |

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

**Nethermind · 2.4.0-preview · 167b641f** (`2.4.0-preview+167b641f`)

- [H25](../../../decisions/H25.md): Return one complete JSON-RPC response; never wrap an error envelope as a successful result.
- [H06](../../../decisions/H06.md): Assess the declared property. Cannot inspect this property: malformed_json.

**Nethermind · 2.3.0 · 8b187c8c** (`2.3.0+8b187c8c`)

- [H25](../../../decisions/H25.md): Return one complete JSON-RPC response; never wrap an error envelope as a successful result.
- [H06](../../../decisions/H06.md): Assess the declared property. Cannot inspect this property: malformed_json.

**Nimbus · 0.4.5 · e2f4acfe** (`Nimbus/v0.4.5-e2f4acfe/linux-amd64/Nim-2.2.14`)

- [H06](../../../decisions/H06.md): Assess this declared topic case. Scenario setup stopped: canonical RPC head did not become 0xf0b1510b2a9c8d4c4bd1ff2c578ddbffc04741aa06b3cc8680a343741ef15e84

</details>
