# Block 3

`trace_block` · transition · [All reports](../../README.md)

**What this checks:** Execution sees the credit only after block 2, and the sender prepays the next transaction. The declared PoS range contains no synthetic PoW reward records, including withdrawal blocks. Trace roots preserve the frozen transaction inventory and recovered senders in canonical order. Reward and SELFDESTRUCT records carry result null. Reward records carry null transactionHash and transactionPosition.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.10.1 · 7c15a1dd](../../clients/anvil_release.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/transition/manifest.json) |
| [Anvil · 1.10.2-nightly · ebcdcce9](../../clients/anvil_development.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/transition/manifest.json) |
| [Besu · 26.11.3 · 88978bb4](../../clients/besu_release.md) | 3 records | ⚠️ Differs | [Response](../../../evidence/2026-12-11/supplement/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/transition/manifest.json) |
| [Besu · 26.12-develop · af034515](../../clients/besu_development.md) | 3 records | ⚠️ Differs | [Response](../../../evidence/2026-12-11/supplement/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/transition/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../clients/erigon_release.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/transition/manifest.json) |
| [Erigon · 3.10.0-dev · 6eb5bc7c](../../clients/erigon_development.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/transition/manifest.json) |
| [Geth · 1.17.12-unstable · a136837b](../../clients/go-ethereum_trace.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/transition/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/transition/manifest.json) |
| [Nethermind · 2.4.0-preview · 167b641f](../../clients/nethermind_development.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/transition/manifest.json) |
| [Nimbus · 0.4.5 · e2f4acfe](../../clients/nimbus-el_development.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/transition/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/transition/manifest.json) |
| [Reth · 2.12.1 · 94cda3c9](../../clients/reth_development.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/transition/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "trace_block",
  "params": [
    "0x3"
  ]
}
```

**Besu · 26.12-develop · af034515** (`besu/v26.12-develop-af03451/linux-x86_64/openjdk-java-25`)

- [H05](../../decisions/H05.md): The declared PoS range contains no synthetic PoW reward records, including withdrawal blocks. 1 reward records.

**Besu · 26.11.3 · 88978bb4** (`besu/v26.11.3/linux-x86_64/openjdk-java-25`)

- [H05](../../decisions/H05.md): The declared PoS range contains no synthetic PoW reward records, including withdrawal blocks. 1 reward records.

</details>
