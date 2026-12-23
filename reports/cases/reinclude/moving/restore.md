# Moving/restore

`trace_block` · reinclude · [All reports](../../../README.md)

**What this checks:** Reward and SELFDESTRUCT records carry result null. Reward records carry null transactionHash and transactionPosition. A latest lookup concurrent with forkchoice uses one complete branch for its header, transaction order and execution output. The declared PoS range contains no synthetic PoW reward records, including withdrawal blocks. Assess this declared topic case.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.12.1 · fd5c6b04](../../../clients/besu_release.md) | 33 records | ⚠️ Differs | [Response](../../../../evidence/2026-12-23/eval/reinclude/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reinclude/manifest.json) |
| [Besu · 26.12-develop · 7c0b3058](../../../clients/besu_development.md) | 33 records | ⚠️ Differs | [Response](../../../../evidence/2026-12-23/eval/reinclude/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reinclude/manifest.json) |
| [Erigon · 3.9.0 · f18cfaa3](../../../clients/erigon_release.md) | 32 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/reinclude/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reinclude/manifest.json) |
| [Erigon · 3.10.0-dev · 06e6448f](../../../clients/erigon_development.md) | 32 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/reinclude/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reinclude/manifest.json) |
| [Geth · 1.17.12-stable · d3ba1c85](../../../clients/go-ethereum_release.md) | 32 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/reinclude/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reinclude/manifest.json) |
| [Geth · 1.17.13-unstable · 9c1288ed](../../../clients/go-ethereum_trace.md) | 32 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/reinclude/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reinclude/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../../clients/nethermind_release.md) | 32 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/reinclude/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reinclude/manifest.json) |
| [Nethermind · 2.4.0-preview · e891d126](../../../clients/nethermind_development.md) | 32 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/reinclude/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reinclude/manifest.json) |
| [Nimbus · 0.4.5 · 0ccd0218](../../../clients/nimbus-el_development.md) | Setup incomplete; not assessed | ⚪ Not assessed | [Response](../../../../evidence/2026-12-23/eval/reinclude/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reinclude/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../../clients/reth_release.md) | 32 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/reinclude/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reinclude/manifest.json) |
| [Reth · 2.12.1 · 9932dde7](../../../clients/reth_development.md) | 32 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/reinclude/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/reinclude/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "trace_block",
  "params": [
    "latest"
  ]
}
```

**Besu · 26.12-develop · 7c0b3058** (`besu/v26.12-develop-7c0b305/linux-x86_64/openjdk-java-25`)

- [H05](../../../decisions/H05.md): The declared PoS range contains no synthetic PoW reward records, including withdrawal blocks. 1 reward records.

**Besu · 26.12.1 · fd5c6b04** (`besu/v26.12.1/linux-x86_64/openjdk-java-25`)

- [H05](../../../decisions/H05.md): The declared PoS range contains no synthetic PoW reward records, including withdrawal blocks. 1 reward records.

**Nimbus · 0.4.5 · 0ccd0218** (`Nimbus/v0.4.5-0ccd0218/linux-amd64/Nim-2.4.4`)

- [H05](../../../decisions/H05.md): Assess this declared topic case. Independent setup control failed or unavailable: restored/receipt
- [H32](../../../decisions/H32.md): Assess this declared topic case. Independent setup control failed or unavailable: restored/receipt

</details>
