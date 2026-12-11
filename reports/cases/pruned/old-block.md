# Old block

`trace_block` · pruned · [All reports](../../README.md)

**What this checks:** Unavailable historical state returns an error (4444, pruned history, recommended), never a result or null. Retain supporting reference evidence. A PoS block has no synthetic PoW reward records.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.11.3 · 88978bb4](../../clients/besu_release.md) | `[]` | ⚠️ Differs | [Response](../../../evidence/2026-12-10/eval/pruned/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/pruned/manifest.json) |
| [Besu · 26.12-develop · af034515](../../clients/besu_development.md) | RPC error `4444` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/pruned/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/pruned/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../clients/erigon_release.md) | RPC error `-32000` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/pruned/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/pruned/manifest.json) |
| [Erigon · 3.10.0-dev · 6eb5bc7c](../../clients/erigon_development.md) | RPC error `4444` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/pruned/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/pruned/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | RPC error `-32002` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/pruned/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/pruned/manifest.json) |
| [Nethermind · 2.4.0-preview · 167b641f](../../clients/nethermind_development.md) | RPC error `-32002` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/pruned/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/pruned/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | RPC error `4444` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/pruned/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/pruned/manifest.json) |
| [Reth · 2.12.1 · 94cda3c9](../../clients/reth_development.md) | RPC error `4444` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/pruned/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/pruned/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "trace_block",
  "params": [
    "0x2"
  ]
}
```

**Besu · 26.12-develop · af034515** (`besu/v26.12-develop-af03451/linux-x86_64/openjdk-java-25`)

- [H06](../../decisions/H06.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

**Besu · 26.11.3 · 88978bb4** (`besu/v26.11.3/linux-x86_64/openjdk-java-25`)

- [H05](../../decisions/H05.md): A PoS block has no synthetic PoW reward records. No frames for 5 of the 5 selected transactions, first 0x827f578f78815feb24e5d992addb5d6d184958aad72d02c213271f4b4ac780ae; the result cannot show that rewards are omitted.
- [H06](../../decisions/H06.md): Unavailable historical state returns an error (4444, pruned history, recommended), never a result or null.
- [H06](../../decisions/H06.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

**Erigon · 3.10.0-dev · 6eb5bc7c** (`3.10.0-dev-6eb5bc7c`)

- [H06](../../decisions/H06.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

**Erigon · 3.8.3 · 0c8ba465** (`3.8.3-0c8ba465`)

- [H06](../../decisions/H06.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

**Nethermind · 2.4.0-preview · 167b641f** (`2.4.0-preview+167b641f`)

- [H06](../../decisions/H06.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

**Nethermind · 2.3.0 · 8b187c8c** (`2.3.0+8b187c8c`)

- [H06](../../decisions/H06.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

**Reth · 2.12.1 · 94cda3c9** (`Reth Version: 2.12.1+94cda3c9`)

- [H06](../../decisions/H06.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

**Reth · 2.12.1 · 749867fe** (`Reth Version: 2.12.1+749867fe`)

- [H06](../../decisions/H06.md): Retain supporting reference evidence. Ledger reference; executable requirements are assessed by the linked topic cases.

</details>
