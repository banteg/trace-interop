# Get nested

`trace_get` · initial · [All reports](../../README.md)

**What this checks:** Return the transaction-tree record at [0, 0], or null if absent. Assess the declared property.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.11.0 · a8548715](../../clients/anvil_release.md) | `null` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/initial/manifest.json) |
| [Anvil · 1.11.0-nightly · e0d6316a](../../clients/anvil_development.md) | `null` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/initial/manifest.json) |
| [Besu · 26.12.1 · fd5c6b04](../../clients/besu_release.md) | `null` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/initial/manifest.json) |
| [Besu · 26.12-develop · 7c0b3058](../../clients/besu_development.md) | `null` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/initial/manifest.json) |
| [Erigon · 3.9.0 · f18cfaa3](../../clients/erigon_release.md) | `null` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/initial/manifest.json) |
| [Erigon · 3.10.0-dev · 06e6448f](../../clients/erigon_development.md) | `null` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/initial/manifest.json) |
| [Geth · 1.17.12-stable · d3ba1c85](../../clients/go-ethereum_release.md) | `null` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/initial/manifest.json) |
| [Geth · 1.17.13-unstable · 9c1288ed](../../clients/go-ethereum_trace.md) | `null` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/initial/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | `null` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/initial/manifest.json) |
| [Nethermind · 2.4.0-preview · e891d126](../../clients/nethermind_development.md) | `null` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/initial/manifest.json) |
| [Nimbus · 0.4.5 · 0ccd0218](../../clients/nimbus-el_development.md) | `null` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/initial/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | `null` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/initial/manifest.json) |
| [Reth · 2.12.1 · 9932dde7](../../clients/reth_development.md) | `null` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/initial/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "trace_get",
  "params": [
    "0x55d219e322321525fb6d15c388d730e0f6d0ae119e68163ffcea6d3ee50fa738",
    [
      "0x0",
      "0x0"
    ]
  ]
}
```

**Anvil · 1.11.0-nightly · e0d6316a** (`anvil Version: 1.11.0-nightly+e0d6316a`)

- [H06](../../decisions/H06.md): Assess the declared property. The transaction exists: which frame a path selects, including null for a missing path, is H02’s rule.

**Anvil · 1.11.0 · a8548715** (`anvil Version: 1.11.0+a8548715`)

- [H06](../../decisions/H06.md): Assess the declared property. The transaction exists: which frame a path selects, including null for a missing path, is H02’s rule.

**Besu · 26.12-develop · 7c0b3058** (`besu/v26.12-develop-7c0b305/linux-x86_64/openjdk-java-25`)

- [H06](../../decisions/H06.md): Assess the declared property. The transaction exists: which frame a path selects, including null for a missing path, is H02’s rule.

**Besu · 26.12.1 · fd5c6b04** (`besu/v26.12.1/linux-x86_64/openjdk-java-25`)

- [H06](../../decisions/H06.md): Assess the declared property. The transaction exists: which frame a path selects, including null for a missing path, is H02’s rule.

**Erigon · 3.10.0-dev · 06e6448f** (`3.10.0-dev-06e6448f`)

- [H06](../../decisions/H06.md): Assess the declared property. The transaction exists: which frame a path selects, including null for a missing path, is H02’s rule.

**Erigon · 3.9.0 · f18cfaa3** (`3.9.0-f18cfaa3`)

- [H06](../../decisions/H06.md): Assess the declared property. The transaction exists: which frame a path selects, including null for a missing path, is H02’s rule.

**Geth · 1.17.12-stable · d3ba1c85** (`Geth/v1.17.12-stable-d3ba1c85/linux-amd64/go1.27.5`)

- [H06](../../decisions/H06.md): Assess the declared property. The transaction exists: which frame a path selects, including null for a missing path, is H02’s rule.

**Geth · 1.17.13-unstable · 9c1288ed** (`Geth/v1.17.13-unstable-9c1288ed-2026-12-23/linux-amd64/go1.26.1`)

- [H06](../../decisions/H06.md): Assess the declared property. The transaction exists: which frame a path selects, including null for a missing path, is H02’s rule.

**Nethermind · 2.4.0-preview · e891d126** (`2.4.0-preview+e891d126`)

- [H06](../../decisions/H06.md): Assess the declared property. The transaction exists: which frame a path selects, including null for a missing path, is H02’s rule.

**Nethermind · 2.3.0 · 8b187c8c** (`2.3.0+8b187c8c`)

- [H06](../../decisions/H06.md): Assess the declared property. The transaction exists: which frame a path selects, including null for a missing path, is H02’s rule.

**Nimbus · 0.4.5 · 0ccd0218** (`Nimbus/v0.4.5-0ccd0218/linux-amd64/Nim-2.4.4`)

- [H06](../../decisions/H06.md): Assess the declared property. The transaction exists: which frame a path selects, including null for a missing path, is H02’s rule.

**Reth · 2.12.1 · 9932dde7** (`Reth Version: 2.12.1+9932dde7`)

- [H06](../../decisions/H06.md): Assess the declared property. The transaction exists: which frame a path selects, including null for a missing path, is H02’s rule.

**Reth · 2.12.1 · 749867fe** (`Reth Version: 2.12.1+749867fe`)

- [H06](../../decisions/H06.md): Assess the declared property. The transaction exists: which frame a path selects, including null for a missing path, is H02’s rule.

</details>
