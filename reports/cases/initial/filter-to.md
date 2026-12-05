# Filter to

`trace_filter` · initial · [All reports](../../README.md)

**What this checks:** Compare address bytes: OR within each list, AND across lists by default and OR under mode union; missing/null/empty lists are unrestricted. A CREATE, SELFDESTRUCT or reward record matches the lists by its own from/to equivalents. Reward and SELFDESTRUCT records carry result null. Assess the declared property.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.10.1 · 7c15a1dd](../../clients/anvil_release.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/initial/manifest.json) |
| [Anvil · 1.10.2-nightly · ff1ee578](../../clients/anvil_development.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/initial/manifest.json) |
| [Besu · 26.11.3 · 88978bb4](../../clients/besu_release.md) | 1 records | ⚠️ Differs | [Response](../../../evidence/2026-12-05/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/initial/manifest.json) |
| [Besu · 26.12-develop · affbd0b3](../../clients/besu_development.md) | 1 records | ⚠️ Differs | [Response](../../../evidence/2026-12-05/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/initial/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../clients/erigon_release.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/initial/manifest.json) |
| [Erigon · 3.10.0-dev · b7164237](../../clients/erigon_development.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/initial/manifest.json) |
| [Geth · 1.17.12-unstable · 91bc0a94](../../clients/go-ethereum_trace.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/initial/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/initial/manifest.json) |
| [Nethermind · 2.4.0-preview · 7f868247](../../clients/nethermind_development.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/initial/manifest.json) |
| [Reth · 2.11.0 · b9abbcc1](../../clients/reth_release.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/initial/manifest.json) |
| [Reth · 2.11.0 · e8dbfd2f](../../clients/reth_development.md) | 2 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-05/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/initial/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "trace_filter",
  "params": [
    {
      "fromBlock": "0x2",
      "toBlock": "0x2",
      "toAddress": [
        "0x9dcd17433742f4c0ca53122ab541d0ba67fc27d0"
      ]
    }
  ]
}
```

**Besu · 26.12-develop · affbd0b3** (`besu/v26.12-develop-affbd0b/linux-x86_64/openjdk-java-25`)

- [H23](../../decisions/H23.md): A CREATE, SELFDESTRUCT or reward record matches the lists by its own from/to equivalents. Expected 1 such records from this client's block trace; got 0.
- [H09](../../decisions/H09.md): Assess the declared property. Address selection differs from its reference; failure-bearing frame selection is not established.

**Besu · 26.11.3 · 88978bb4** (`besu/v26.11.3/linux-x86_64/openjdk-java-25`)

- [H23](../../decisions/H23.md): A CREATE, SELFDESTRUCT or reward record matches the lists by its own from/to equivalents. Expected 1 such records from this client's block trace; got 0.
- [H09](../../decisions/H09.md): Assess the declared property. Address selection differs from its reference; failure-bearing frame selection is not established.

</details>
