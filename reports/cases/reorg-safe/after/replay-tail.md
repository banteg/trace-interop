# After/replay tail

`trace_replayTransaction` · reorg-safe · [All reports](../../../README.md)

**What this checks:** After the switch the transaction’s block 0x2a is replaced and branch B does not include it: the lookup returns null, never branch A’s traces or an error. Return one complete JSON-RPC response; never wrap an error envelope as a successful result. Assess the declared property.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.12.1 · fd5c6b04](../../../clients/besu_release.md) | `null` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reorg-safe/manifest.json) |
| [Besu · 26.12-develop · 7c0b3058](../../../clients/besu_development.md) | `null` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reorg-safe/manifest.json) |
| [Erigon · 3.9.0 · f18cfaa3](../../../clients/erigon_release.md) | `null` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reorg-safe/manifest.json) |
| [Erigon · 3.10.0-dev · 06e6448f](../../../clients/erigon_development.md) | `null` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reorg-safe/manifest.json) |
| [Geth · 1.17.12-stable · d3ba1c85](../../../clients/go-ethereum_release.md) | `null` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reorg-safe/manifest.json) |
| [Geth · 1.17.13-unstable · 9c1288ed](../../../clients/go-ethereum_trace.md) | `null` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reorg-safe/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../../clients/nethermind_release.md) | Incomplete or malformed JSON | ⚠️ Differs | [Response](../../../../evidence/2026-12-23/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reorg-safe/manifest.json) |
| [Nethermind · 2.4.0-preview · e891d126](../../../clients/nethermind_development.md) | `null` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reorg-safe/manifest.json) |
| [Nimbus · 0.4.5 · 0ccd0218](../../../clients/nimbus-el_development.md) | `null` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reorg-safe/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../../clients/reth_release.md) | `null` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reorg-safe/manifest.json) |
| [Reth · 2.12.1 · 9932dde7](../../../clients/reth_development.md) | `null` | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/reorg-safe/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reorg-safe/manifest.json) |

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

**Nethermind · 2.3.0 · 8b187c8c** (`2.3.0+8b187c8c`)

- [H25](../../../decisions/H25.md): Return one complete JSON-RPC response; never wrap an error envelope as a successful result.
- [H06](../../../decisions/H06.md): Assess the declared property. Cannot inspect this property: malformed_json.

</details>
