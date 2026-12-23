# Old transaction

`trace_transaction` · pruned · [All reports](../../README.md)

**What this checks:** Unavailable historical state returns an error (4444, pruned history, recommended), never a result or null. Retain supporting reference evidence.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.12.1 · fd5c6b04](../../clients/besu_release.md) | `[]` | ⚠️ Differs | [Response](../../../evidence/2026-12-23/eval/pruned/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/pruned/manifest.json) |
| [Besu · 26.12-develop · 7c0b3058](../../clients/besu_development.md) | `[]` | ⚠️ Differs | [Response](../../../evidence/2026-12-23/eval/pruned/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/pruned/manifest.json) |
| [Erigon · 3.9.0 · f18cfaa3](../../clients/erigon_release.md) | RPC error `4444` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/pruned/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/pruned/manifest.json) |
| [Erigon · 3.10.0-dev · 06e6448f](../../clients/erigon_development.md) | RPC error `4444` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/pruned/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/pruned/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | RPC error `-32002` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/pruned/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/pruned/manifest.json) |
| [Nethermind · 2.4.0-preview · e891d126](../../clients/nethermind_development.md) | RPC error `-32002` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/pruned/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/pruned/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | RPC error `4444` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/pruned/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/pruned/manifest.json) |
| [Reth · 2.12.1 · 9932dde7](../../clients/reth_development.md) | RPC error `4444` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/pruned/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/pruned/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "trace_transaction",
  "params": [
    "0x55d219e322321525fb6d15c388d730e0f6d0ae119e68163ffcea6d3ee50fa738"
  ]
}
```

**Besu · 26.12-develop · 7c0b3058** (`besu/v26.12-develop-7c0b305/linux-x86_64/openjdk-java-25`)

- [H06](../../decisions/H06.md): Unavailable historical state returns an error (4444, pruned history, recommended), never a result or null.
- [H06](../../decisions/H06.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

**Besu · 26.12.1 · fd5c6b04** (`besu/v26.12.1/linux-x86_64/openjdk-java-25`)

- [H06](../../decisions/H06.md): Unavailable historical state returns an error (4444, pruned history, recommended), never a result or null.
- [H06](../../decisions/H06.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

**Erigon · 3.10.0-dev · 06e6448f** (`3.10.0-dev-06e6448f`)

- [H06](../../decisions/H06.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

**Erigon · 3.9.0 · f18cfaa3** (`3.9.0-f18cfaa3`)

- [H06](../../decisions/H06.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

**Nethermind · 2.4.0-preview · e891d126** (`2.4.0-preview+e891d126`)

- [H06](../../decisions/H06.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

**Nethermind · 2.3.0 · 8b187c8c** (`2.3.0+8b187c8c`)

- [H06](../../decisions/H06.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

**Reth · 2.12.1 · 9932dde7** (`Reth Version: 2.12.1+9932dde7`)

- [H06](../../decisions/H06.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

**Reth · 2.12.1 · 749867fe** (`Reth Version: 2.12.1+749867fe`)

- [H06](../../decisions/H06.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

</details>
