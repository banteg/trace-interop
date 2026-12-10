# Raw validation funds value all

`trace_rawTransaction` · raw-validation · [All reports](../../README.md)

**What this checks:** Return one complete JSON-RPC response; never wrap an error envelope as a successful result. Reject a signed transaction that fails execution validity at the selected state before EVM execution, for its own violation.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.10.1 · 7c15a1dd](../../clients/anvil_release.md) | RPC error `-32003` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/raw-validation/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/raw-validation/manifest.json) |
| [Anvil · 1.10.2-nightly · ebcdcce9](../../clients/anvil_development.md) | RPC error `-32003` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/raw-validation/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/raw-validation/manifest.json) |
| [Besu · 26.11.3 · 88978bb4](../../clients/besu_release.md) | RPC error `-32004` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/raw-validation/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/raw-validation/manifest.json) |
| [Besu · 26.12-develop · af034515](../../clients/besu_development.md) | RPC error `-32004` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/raw-validation/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/raw-validation/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../clients/erigon_release.md) | RPC error `-32000` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/raw-validation/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/raw-validation/manifest.json) |
| [Erigon · 3.10.0-dev · 6eb5bc7c](../../clients/erigon_development.md) | RPC error `-32000` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/raw-validation/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/raw-validation/manifest.json) |
| [Geth · 1.17.12-unstable · a136837b](../../clients/go-ethereum_trace.md) | RPC error `809` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/raw-validation/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/raw-validation/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | RPC error `-32000` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/raw-validation/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/raw-validation/manifest.json) |
| [Nethermind · 2.4.0-preview · 167b641f](../../clients/nethermind_development.md) | RPC error `-32000` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/raw-validation/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/raw-validation/manifest.json) |
| [Nimbus · 0.4.5 · e2f4acfe](../../clients/nimbus-el_development.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/raw-validation/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/raw-validation/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | RPC error `-32003` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/raw-validation/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/raw-validation/manifest.json) |
| [Reth · 2.12.1 · 94cda3c9](../../clients/reth_development.md) | RPC error `-32003` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/raw-validation/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/raw-validation/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "trace_rawTransaction",
  "params": [
    "0xf8730a842da282a9830186a0940000000000000000000000000000000000001002880de0b6b3a7640001808718e5bb3abd109fa045db63de254132f2e3ef3e798472b6afc3a97624aec0b0537f25f82a5b3585a4a03edc2ad5855f1d765a1ccc90d6326a3723bdd2c41b103b04bda7baeab5a5bae3",
    [
      "trace",
      "stateDiff",
      "vmTrace"
    ]
  ]
}
```

</details>
