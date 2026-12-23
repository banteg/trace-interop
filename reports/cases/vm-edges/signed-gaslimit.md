# Signed gaslimit

`trace_rawTransaction` · vm-edges · [All reports](../../README.md)

**What this checks:** Return one complete JSON-RPC response; never wrap an error envelope as a successful result. Unrequested vmTrace is null. Unrequested stateDiff is null. Output remains a byte string under every trace selection. GASLIMIT in a signed simulation reads the selected block gas limit, independent of the transaction budget.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.11.0 · a8548715](../../clients/anvil_release.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/vm-edges/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/vm-edges/manifest.json) |
| [Anvil · 1.11.0-nightly · e0d6316a](../../clients/anvil_development.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/vm-edges/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/vm-edges/manifest.json) |
| [Besu · 26.12.1 · fd5c6b04](../../clients/besu_release.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/vm-edges/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/vm-edges/manifest.json) |
| [Besu · 26.12-develop · 7c0b3058](../../clients/besu_development.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/vm-edges/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/vm-edges/manifest.json) |
| [Erigon · 3.9.0 · f18cfaa3](../../clients/erigon_release.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/vm-edges/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/vm-edges/manifest.json) |
| [Erigon · 3.10.0-dev · 06e6448f](../../clients/erigon_development.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/vm-edges/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/vm-edges/manifest.json) |
| [Geth · 1.17.12-stable · d3ba1c85](../../clients/go-ethereum_release.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/vm-edges/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/vm-edges/manifest.json) |
| [Geth · 1.17.13-unstable · 9c1288ed](../../clients/go-ethereum_trace.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/vm-edges/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/vm-edges/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/vm-edges/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/vm-edges/manifest.json) |
| [Nethermind · 2.4.0-preview · e891d126](../../clients/nethermind_development.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/vm-edges/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/vm-edges/manifest.json) |
| [Nimbus · 0.4.5 · 0ccd0218](../../clients/nimbus-el_development.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/vm-edges/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/vm-edges/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/vm-edges/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/vm-edges/manifest.json) |
| [Reth · 2.12.1 · 9932dde7](../../clients/reth_development.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/vm-edges/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/vm-edges/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "trace_rawTransaction",
  "params": [
    "0xf86080847735940083030d408080894560005260206000f38718e5bb3abd109fa0b2a755dda3369d2af6dca1e2482cd61ff398b2333778857e30d7a876afcf2b5da0660680c8b9ee537e77bf76c677156a9f53d4ffb9a63e22f6c49b1a6ed441bcd8",
    [
      "trace"
    ]
  ]
}
```

</details>
