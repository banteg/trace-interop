# Transaction refund capped

`trace_transaction` · mined-probes · [All reports](../../README.md)

**What this checks:** The storage program is one call frame. Root gasUsed is execution gas before the refund (10009, refund 9600, receipt 24808). Trace roots preserve the frozen transaction inventory and recovered senders in canonical order.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.11.0 · a8548715](../../clients/anvil_release.md) | 1 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/mined-probes/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/mined-probes/manifest.json) |
| [Anvil · 1.11.0-nightly · e0d6316a](../../clients/anvil_development.md) | 1 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/mined-probes/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/mined-probes/manifest.json) |
| [Besu · 26.12.1 · fd5c6b04](../../clients/besu_release.md) | 1 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/mined-probes/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/mined-probes/manifest.json) |
| [Besu · 26.12-develop · 7c0b3058](../../clients/besu_development.md) | 1 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/mined-probes/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/mined-probes/manifest.json) |
| [Erigon · 3.9.0 · f18cfaa3](../../clients/erigon_release.md) | 1 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/mined-probes/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/mined-probes/manifest.json) |
| [Erigon · 3.10.0-dev · 06e6448f](../../clients/erigon_development.md) | 1 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/mined-probes/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/mined-probes/manifest.json) |
| [Geth · 1.17.12-stable · d3ba1c85](../../clients/go-ethereum_release.md) | 1 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/mined-probes/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/mined-probes/manifest.json) |
| [Geth · 1.17.13-unstable · 9c1288ed](../../clients/go-ethereum_trace.md) | 1 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/mined-probes/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/mined-probes/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | 1 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/mined-probes/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/mined-probes/manifest.json) |
| [Nethermind · 2.4.0-preview · e891d126](../../clients/nethermind_development.md) | 1 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/mined-probes/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/mined-probes/manifest.json) |
| [Nimbus · 0.4.5 · 0ccd0218](../../clients/nimbus-el_development.md) | 1 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/mined-probes/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/mined-probes/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | 1 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/mined-probes/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/mined-probes/manifest.json) |
| [Reth · 2.12.1 · 9932dde7](../../clients/reth_development.md) | 1 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/mined-probes/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/mined-probes/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "trace_transaction",
  "params": [
    "0xaab516a3fb838f33cf12da5aaa74a59d6a192d6f74524e0717bcc5a3b2e3b13e"
  ]
}
```

</details>
