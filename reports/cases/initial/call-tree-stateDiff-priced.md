# Call tree statediff priced

`trace_call` · initial · [All reports](../../README.md)

**What this checks:** Unrequested trace is an empty array. Unrequested vmTrace is null. Output remains a byte string under every trace selection. Unsigned execution accepts the supplied nonzero fee and returns one envelope per call; exact environment values are checked by coverage/model-environment. An account created and destroyed within the transaction is absent at both endpoints and has no account diff. Account balance deltas conserve transferred value, pay the exact miner tip and burn the selected block base fee, blob fee and any wei a same-transaction SELFDESTRUCT destroys. Assess the declared property.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.11.0 · a8548715](../../clients/anvil_release.md) | 0 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/initial/manifest.json) |
| [Anvil · 1.11.0-nightly · e0d6316a](../../clients/anvil_development.md) | 0 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/initial/manifest.json) |
| [Besu · 26.12.1 · fd5c6b04](../../clients/besu_release.md) | 0 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/initial/manifest.json) |
| [Besu · 26.12-develop · 7c0b3058](../../clients/besu_development.md) | 0 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/initial/manifest.json) |
| [Erigon · 3.9.0 · f18cfaa3](../../clients/erigon_release.md) | 0 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/initial/manifest.json) |
| [Erigon · 3.10.0-dev · 06e6448f](../../clients/erigon_development.md) | 0 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/initial/manifest.json) |
| [Geth · 1.17.12-stable · d3ba1c85](../../clients/go-ethereum_release.md) | 0 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/initial/manifest.json) |
| [Geth · 1.17.13-unstable · 9c1288ed](../../clients/go-ethereum_trace.md) | 0 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/initial/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | 0 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/initial/manifest.json) |
| [Nethermind · 2.4.0-preview · e891d126](../../clients/nethermind_development.md) | 0 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/initial/manifest.json) |
| [Nimbus · 0.4.5 · 0ccd0218](../../clients/nimbus-el_development.md) | 0 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/initial/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | 0 call frames; nonempty output | ⚠️ Differs | [Response](../../../evidence/2026-12-23/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/initial/manifest.json) |
| [Reth · 2.12.1 · 9932dde7](../../clients/reth_development.md) | 0 call frames; nonempty output | ⚠️ Differs | [Response](../../../evidence/2026-12-23/eval/initial/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/initial/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "trace_call",
  "params": [
    {
      "from": "0x7435ed30a8b4aeb0877cef0c6e8cffe834eb865f",
      "to": "0x9dcd17433742f4c0ca53122ab541d0ba67fc27d0",
      "gas": "0x927c0",
      "gasPrice": "0x77359400",
      "data": "0x"
    },
    [
      "stateDiff"
    ],
    "0x30"
  ]
}
```

**Anvil · 1.11.0-nightly · e0d6316a** (`anvil Version: 1.11.0-nightly+e0d6316a`)

- [H16](../../decisions/H16.md): Assess the declared property. For unsigned calls H16 defers to H15’s policy; this call’s fee accounting is judged under H15.

**Anvil · 1.11.0 · a8548715** (`anvil Version: 1.11.0+a8548715`)

- [H16](../../decisions/H16.md): Assess the declared property. For unsigned calls H16 defers to H15’s policy; this call’s fee accounting is judged under H15.

**Besu · 26.12-develop · 7c0b3058** (`besu/v26.12-develop-7c0b305/linux-x86_64/openjdk-java-25`)

- [H16](../../decisions/H16.md): Assess the declared property. For unsigned calls H16 defers to H15’s policy; this call’s fee accounting is judged under H15.

**Besu · 26.12.1 · fd5c6b04** (`besu/v26.12.1/linux-x86_64/openjdk-java-25`)

- [H16](../../decisions/H16.md): Assess the declared property. For unsigned calls H16 defers to H15’s policy; this call’s fee accounting is judged under H15.

**Erigon · 3.10.0-dev · 06e6448f** (`3.10.0-dev-06e6448f`)

- [H16](../../decisions/H16.md): Assess the declared property. For unsigned calls H16 defers to H15’s policy; this call’s fee accounting is judged under H15.

**Erigon · 3.9.0 · f18cfaa3** (`3.9.0-f18cfaa3`)

- [H16](../../decisions/H16.md): Assess the declared property. For unsigned calls H16 defers to H15’s policy; this call’s fee accounting is judged under H15.

**Geth · 1.17.12-stable · d3ba1c85** (`Geth/v1.17.12-stable-d3ba1c85/linux-amd64/go1.27.5`)

- [H16](../../decisions/H16.md): Assess the declared property. For unsigned calls H16 defers to H15’s policy; this call’s fee accounting is judged under H15.

**Geth · 1.17.13-unstable · 9c1288ed** (`Geth/v1.17.13-unstable-9c1288ed-2026-12-23/linux-amd64/go1.26.1`)

- [H16](../../decisions/H16.md): Assess the declared property. For unsigned calls H16 defers to H15’s policy; this call’s fee accounting is judged under H15.

**Nethermind · 2.4.0-preview · e891d126** (`2.4.0-preview+e891d126`)

- [H16](../../decisions/H16.md): Assess the declared property. For unsigned calls H16 defers to H15’s policy; this call’s fee accounting is judged under H15.

**Nethermind · 2.3.0 · 8b187c8c** (`2.3.0+8b187c8c`)

- [H16](../../decisions/H16.md): Assess the declared property. For unsigned calls H16 defers to H15’s policy; this call’s fee accounting is judged under H15.

**Nimbus · 0.4.5 · 0ccd0218** (`Nimbus/v0.4.5-0ccd0218/linux-amd64/Nim-2.4.4`)

- [H16](../../decisions/H16.md): Assess the declared property. For unsigned calls H16 defers to H15’s policy; this call’s fee accounting is judged under H15.

**Reth · 2.12.1 · 9932dde7** (`Reth Version: 2.12.1+9932dde7`)

- [H15](../../decisions/H15.md): Account balance deltas conserve transferred value, pay the exact miner tip and burn the selected block base fee, blob fee and any wei a same-transaction SELFDESTRUCT destroys. Gas=151147 (root execution gas plus independently calculated Prague intrinsic/floor cost, less the traced refund 0 (from the vmTrace SSTOREs and the state diff)), price=2000000000, expected tip=1998322570/gas, burn=1677430/gas, blob fee and destroyed wei=0.
- [H16](../../decisions/H16.md): Assess the declared property. For unsigned calls H16 defers to H15’s policy; this call’s fee accounting is judged under H15.

**Reth · 2.12.1 · 749867fe** (`Reth Version: 2.12.1+749867fe`)

- [H15](../../decisions/H15.md): Account balance deltas conserve transferred value, pay the exact miner tip and burn the selected block base fee, blob fee and any wei a same-transaction SELFDESTRUCT destroys. Gas=151147 (root execution gas plus independently calculated Prague intrinsic/floor cost, less the traced refund 0 (from the vmTrace SSTOREs and the state diff)), price=2000000000, expected tip=1998322570/gas, burn=1677430/gas, blob fee and destroyed wei=0.
- [H16](../../decisions/H16.md): Assess the declared property. For unsigned calls H16 defers to H15’s policy; this call’s fee accounting is judged under H15.

</details>
