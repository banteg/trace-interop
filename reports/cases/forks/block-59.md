# Block 59

`trace_block` · forks · [All reports](../../README.md)

**What this checks:** A PoS block has no synthetic PoW reward records. Reward and SELFDESTRUCT records carry result null. Reward records carry null transactionHash and transactionPosition. Trace roots preserve the frozen transaction inventory and recovered senders in canonical order.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.11.3 · 88978bb4](../../clients/besu_release.md) | 3 records | ⚠️ Differs | [Response](../../../evidence/2026-12-10/eval/forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/forks/manifest.json) |
| [Besu · 26.12-develop · af034515](../../clients/besu_development.md) | 3 records | ⚠️ Differs | [Response](../../../evidence/2026-12-10/eval/forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/forks/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../clients/erigon_release.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/forks/manifest.json) |
| [Erigon · 3.10.0-dev · 6eb5bc7c](../../clients/erigon_development.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/forks/manifest.json) |
| [Geth · 1.17.12-unstable · a136837b](../../clients/go-ethereum_trace.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/forks/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/forks/manifest.json) |
| [Nethermind · 2.4.0-preview · 167b641f](../../clients/nethermind_development.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/forks/manifest.json) |
| [Nimbus · 0.4.5 · e2f4acfe](../../clients/nimbus-el_development.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/forks/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/forks/manifest.json) |
| [Reth · 2.12.1 · 94cda3c9](../../clients/reth_development.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/forks/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "trace_block",
  "params": [
    "0x3b"
  ]
}
```

**Besu · 26.12-develop · af034515** (`besu/v26.12-develop-af03451/linux-x86_64/openjdk-java-25`)

- [H05](../../decisions/H05.md): A PoS block has no synthetic PoW reward records. 1 reward records.

**Besu · 26.11.3 · 88978bb4** (`besu/v26.11.3/linux-x86_64/openjdk-java-25`)

- [H05](../../decisions/H05.md): A PoS block has no synthetic PoW reward records. 1 reward records.

</details>
