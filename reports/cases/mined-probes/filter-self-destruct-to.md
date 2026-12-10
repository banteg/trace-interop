# Filter self destruct to

`trace_filter` · mined-probes · [All reports](../../README.md)

**What this checks:** Reward and SELFDESTRUCT records carry result null. A SELFDESTRUCT to self also matches toAddress as its own beneficiary.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.10.1 · 7c15a1dd](../../clients/anvil_release.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/mined-probes/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/mined-probes/manifest.json) |
| [Anvil · 1.10.2-nightly · ebcdcce9](../../clients/anvil_development.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/mined-probes/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/mined-probes/manifest.json) |
| [Besu · 26.11.3 · 88978bb4](../../clients/besu_release.md) | 1 records | ⚠️ Differs | [Response](../../../evidence/2026-12-10/eval/mined-probes/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/mined-probes/manifest.json) |
| [Besu · 26.12-develop · af034515](../../clients/besu_development.md) | 1 records | ⚠️ Differs | [Response](../../../evidence/2026-12-10/eval/mined-probes/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/mined-probes/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../clients/erigon_release.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/mined-probes/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/mined-probes/manifest.json) |
| [Erigon · 3.10.0-dev · 6eb5bc7c](../../clients/erigon_development.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/mined-probes/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/mined-probes/manifest.json) |
| [Geth · 1.17.12-unstable · a136837b](../../clients/go-ethereum_trace.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/mined-probes/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/mined-probes/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/mined-probes/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/mined-probes/manifest.json) |
| [Nethermind · 2.4.0-preview · 167b641f](../../clients/nethermind_development.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/mined-probes/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/mined-probes/manifest.json) |
| [Nimbus · 0.4.5 · e2f4acfe](../../clients/nimbus-el_development.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/mined-probes/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/mined-probes/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/mined-probes/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/mined-probes/manifest.json) |
| [Reth · 2.12.1 · 94cda3c9](../../clients/reth_development.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/mined-probes/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/mined-probes/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "trace_filter",
  "params": [
    {
      "fromBlock": "0x4",
      "toAddress": [
        "0x000000000000000000000000000000000000de57"
      ],
      "toBlock": "0x4"
    }
  ]
}
```

**Besu · 26.12-develop · af034515** (`besu/v26.12-develop-af03451/linux-x86_64/openjdk-java-25`)

- [H23](../../decisions/H23.md): A SELFDESTRUCT to self also matches toAddress as its own beneficiary. Expected [['0x87cfeb711c34353c96b0d55c58aaf1b02f602aff3baa854ee9ba1feb1ca2c3a2', [], 'call'], ['0x87cfeb711c34353c96b0d55c58aaf1b02f602aff3baa854ee9ba1feb1ca2c3a2', [0], 'suicide']], got [['0x87cfeb711c34353c96b0d55c58aaf1b02f602aff3baa854ee9ba1feb1ca2c3a2', [], 'call']].

**Besu · 26.11.3 · 88978bb4** (`besu/v26.11.3/linux-x86_64/openjdk-java-25`)

- [H23](../../decisions/H23.md): A SELFDESTRUCT to self also matches toAddress as its own beneficiary. Expected [['0x87cfeb711c34353c96b0d55c58aaf1b02f602aff3baa854ee9ba1feb1ca2c3a2', [], 'call'], ['0x87cfeb711c34353c96b0d55c58aaf1b02f602aff3baa854ee9ba1feb1ca2c3a2', [0], 'suicide']], got [['0x87cfeb711c34353c96b0d55c58aaf1b02f602aff3baa854ee9ba1feb1ca2c3a2', [], 'call']].

</details>
