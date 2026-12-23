# Raw validation execution oog valid statediff

`trace_rawTransaction` · raw-validation · [All reports](../../README.md)

**What this checks:** Return one complete JSON-RPC response; never wrap an error envelope as a successful result. Unrequested trace is an empty array. Unrequested vmTrace is null. Output remains a byte string under every trace selection. The valid signed control executes and returns the marker or constructor ADDRESS bytes under every selection. Requested stateDiff records the signed execution state changes. The first-opcode out-of-gas control cannot commit a marker storage write.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.11.0 · a8548715](../../clients/anvil_release.md) | 0 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/raw-validation/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/raw-validation/manifest.json) |
| [Anvil · 1.11.0-nightly · e0d6316a](../../clients/anvil_development.md) | 0 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/raw-validation/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/raw-validation/manifest.json) |
| [Besu · 26.12.1 · fd5c6b04](../../clients/besu_release.md) | 0 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/raw-validation/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/raw-validation/manifest.json) |
| [Besu · 26.12-develop · 7c0b3058](../../clients/besu_development.md) | 0 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/raw-validation/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/raw-validation/manifest.json) |
| [Erigon · 3.9.0 · f18cfaa3](../../clients/erigon_release.md) | 0 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/raw-validation/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/raw-validation/manifest.json) |
| [Erigon · 3.10.0-dev · 06e6448f](../../clients/erigon_development.md) | 0 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/raw-validation/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/raw-validation/manifest.json) |
| [Geth · 1.17.12-stable · d3ba1c85](../../clients/go-ethereum_release.md) | 0 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/raw-validation/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/raw-validation/manifest.json) |
| [Geth · 1.17.13-unstable · 9c1288ed](../../clients/go-ethereum_trace.md) | 0 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/raw-validation/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/raw-validation/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | 0 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/raw-validation/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/raw-validation/manifest.json) |
| [Nethermind · 2.4.0-preview · e891d126](../../clients/nethermind_development.md) | 0 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/raw-validation/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/raw-validation/manifest.json) |
| [Nimbus · 0.4.5 · 0ccd0218](../../clients/nimbus-el_development.md) | 0 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/raw-validation/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/raw-validation/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | 0 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/raw-validation/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/raw-validation/manifest.json) |
| [Reth · 2.12.1 · 9932dde7](../../clients/reth_development.md) | 0 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/raw-validation/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/raw-validation/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "trace_rawTransaction",
  "params": [
    "0xf86a0a842da282a982520894000000000000000000000000000000000000100201808718e5bb3abd109fa0438c25241c47cb30acced697295dbdc7efd1c51379f4d9a278676f0a234be35ba03a1865e41b9a3ae09cb8e900d0295dc60fa0d1412a2b6658dffc7498eb8ca34d",
    [
      "stateDiff"
    ]
  ]
}
```

</details>
