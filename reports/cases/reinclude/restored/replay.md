# Restored/replay

`trace_replayTransaction` · reinclude · [All reports](../../../README.md)

**What this checks:** Individual replay includes its transactionHash. Unrequested vmTrace is null. Unrequested stateDiff is null. Output remains a byte string under every trace selection. A transaction included on both branches resolves to its current canonical inclusion and returns its block number and timestamp. Assess this declared topic case.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.11.3 · 88978bb4](../../../clients/besu_release.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-11/supplement/reinclude/observations.json.gz) · [Build/run](../../../../evidence/2026-12-11/supplement/reinclude/manifest.json) |
| [Besu · 26.12-develop · af034515](../../../clients/besu_development.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-11/supplement/reinclude/observations.json.gz) · [Build/run](../../../../evidence/2026-12-11/supplement/reinclude/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../../clients/erigon_release.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-11/supplement/reinclude/observations.json.gz) · [Build/run](../../../../evidence/2026-12-11/supplement/reinclude/manifest.json) |
| [Erigon · 3.10.0-dev · 6eb5bc7c](../../../clients/erigon_development.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-11/supplement/reinclude/observations.json.gz) · [Build/run](../../../../evidence/2026-12-11/supplement/reinclude/manifest.json) |
| [Geth · 1.17.12-unstable · a136837b](../../../clients/go-ethereum_trace.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-11/supplement/reinclude/observations.json.gz) · [Build/run](../../../../evidence/2026-12-11/supplement/reinclude/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../../clients/nethermind_release.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-11/supplement/reinclude/observations.json.gz) · [Build/run](../../../../evidence/2026-12-11/supplement/reinclude/manifest.json) |
| [Nethermind · 2.4.0-preview · 167b641f](../../../clients/nethermind_development.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-11/supplement/reinclude/observations.json.gz) · [Build/run](../../../../evidence/2026-12-11/supplement/reinclude/manifest.json) |
| [Nimbus · 0.4.5 · e2f4acfe](../../../clients/nimbus-el_development.md) | Setup incomplete; not assessed | ⚪ Not assessed | [Response](../../../../evidence/2026-12-11/supplement/reinclude/observations.json.gz) · [Build/run](../../../../evidence/2026-12-11/supplement/reinclude/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../../clients/reth_release.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-11/supplement/reinclude/observations.json.gz) · [Build/run](../../../../evidence/2026-12-11/supplement/reinclude/manifest.json) |
| [Reth · 2.12.1 · 94cda3c9](../../../clients/reth_development.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-11/supplement/reinclude/observations.json.gz) · [Build/run](../../../../evidence/2026-12-11/supplement/reinclude/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "trace_replayTransaction",
  "params": [
    "0x730fc06c00de598bec7eb25e2634843a7298018383d86e225f4a59d960c8dbf8",
    [
      "trace"
    ]
  ]
}
```

**Nimbus · 0.4.5 · e2f4acfe** (`Nimbus/v0.4.5-e2f4acfe/linux-amd64/Nim-2.2.14`)

- [H06](../../../decisions/H06.md): Assess this declared topic case. Scenario setup stopped: canonical RPC head did not become 0x05bc0a7b0dd6043ccebbe6a47d619277babc664a5b264641abb26efeffeb28db (last observed 0xd7e70d24537f8f821605fcfb4c155ff2dea60bd4f6681c94049cee82286bfdaf)

</details>
