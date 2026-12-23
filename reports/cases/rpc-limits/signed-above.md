# Signed above

`trace_rawTransaction` · rpc-limits · [All reports](../../README.md)

**What this checks:** Return one complete JSON-RPC response; never wrap an error envelope as a successful result. Unrequested vmTrace is null. Unrequested stateDiff is null. Output remains a byte string under every trace selection. A signed transaction within the limit executes with its original gas budget. Above the configured cap it is rejected without clamping (-38026 recommended).

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.11.0 · a8548715](../../clients/anvil_release.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/rpc-limits/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/rpc-limits/manifest.json) |
| [Anvil · 1.11.0-nightly · e0d6316a](../../clients/anvil_development.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/rpc-limits/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/rpc-limits/manifest.json) |
| [Besu · 26.12.1 · fd5c6b04](../../clients/besu_release.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/rpc-limits/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/rpc-limits/manifest.json) |
| [Besu · 26.12-develop · 7c0b3058](../../clients/besu_development.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/rpc-limits/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/rpc-limits/manifest.json) |
| [Erigon · 3.9.0 · f18cfaa3](../../clients/erigon_release.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/rpc-limits/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/rpc-limits/manifest.json) |
| [Erigon · 3.10.0-dev · 06e6448f](../../clients/erigon_development.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/rpc-limits/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/rpc-limits/manifest.json) |
| [Geth · 1.17.12-stable · d3ba1c85](../../clients/go-ethereum_release.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/rpc-limits/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/rpc-limits/manifest.json) |
| [Geth · 1.17.13-unstable · 9c1288ed](../../clients/go-ethereum_trace.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/rpc-limits/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/rpc-limits/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | RPC error `-38026` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/rpc-limits/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/rpc-limits/manifest.json) |
| [Nethermind · 2.4.0-preview · e891d126](../../clients/nethermind_development.md) | RPC error `-38026` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/rpc-limits/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/rpc-limits/manifest.json) |
| [Nimbus · 0.4.5 · 0ccd0218](../../clients/nimbus-el_development.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/rpc-limits/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/rpc-limits/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | 1 call frames; nonempty output | ⚠️ Differs | [Response](../../../evidence/2026-12-23/eval/rpc-limits/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/rpc-limits/manifest.json) |
| [Reth · 2.12.1 · 9932dde7](../../clients/reth_development.md) | RPC error `-32000` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/rpc-limits/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/rpc-limits/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "trace_rawTransaction",
  "params": [
    "0xf860808477359400831e84818080895a60005260206000f38718e5bb3abd109fa0f8b8e51ef1717d839f4c20db057b81185a55d9a7e7d14737b0fa03b460b40feea03d0d8379310b29530100ec694a8d15163a765830ff3e5f583f57c627c435147e",
    [
      "trace"
    ]
  ]
}
```

**Reth · 2.12.1 · 749867fe** (`Reth Version: 2.12.1+749867fe`)

- [H13](../../decisions/H13.md): A signed transaction within the limit executes with its original gas budget. Above the configured cap it is rejected without clamping (-38026 recommended). Signed gas 2000001 exceeds cap 2000000. Observed result {}

</details>
