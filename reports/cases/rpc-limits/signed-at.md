# Signed at

`trace_rawTransaction` · rpc-limits · [All reports](../../README.md)

**What this checks:** Return one complete JSON-RPC response; never wrap an error envelope as a successful result. Unrequested vmTrace is null. Unrequested stateDiff is null. Output remains a byte string under every trace selection. A signed transaction within the limit executes with its original gas budget. Above the configured cap it is rejected without clamping (-38026 recommended).

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.10.1 · 7c15a1dd](../../clients/anvil_release.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/rpc-limits/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/rpc-limits/manifest.json) |
| [Anvil · 1.10.2-nightly · ebcdcce9](../../clients/anvil_development.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/rpc-limits/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/rpc-limits/manifest.json) |
| [Besu · 26.11.3 · 88978bb4](../../clients/besu_release.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/rpc-limits/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/rpc-limits/manifest.json) |
| [Besu · 26.12-develop · af034515](../../clients/besu_development.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/rpc-limits/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/rpc-limits/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../clients/erigon_release.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/rpc-limits/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/rpc-limits/manifest.json) |
| [Erigon · 3.10.0-dev · 6eb5bc7c](../../clients/erigon_development.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/rpc-limits/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/rpc-limits/manifest.json) |
| [Geth · 1.17.12-unstable · a136837b](../../clients/go-ethereum_trace.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/rpc-limits/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/rpc-limits/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/rpc-limits/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/rpc-limits/manifest.json) |
| [Nethermind · 2.4.0-preview · 167b641f](../../clients/nethermind_development.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/rpc-limits/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/rpc-limits/manifest.json) |
| [Nimbus · 0.4.5 · e2f4acfe](../../clients/nimbus-el_development.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/rpc-limits/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/rpc-limits/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/rpc-limits/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/rpc-limits/manifest.json) |
| [Reth · 2.12.1 · 94cda3c9](../../clients/reth_development.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/rpc-limits/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/rpc-limits/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "trace_rawTransaction",
  "params": [
    "0xf860808477359400831e84808080895a60005260206000f38718e5bb3abd109fa0212d8e9797f30890762ce167d58a91f0b287215a363b2c73e8dde617fc468106a0103b79d848a06bad7efb96587f80deec386aab7f8efa01dc1d75f3062ca80b60",
    [
      "trace"
    ]
  ]
}
```

</details>
