# Genesis filter

`trace_filter` · probes-forks · [All reports](../../README.md)

**What this checks:** The genesis block has no transaction or reward records. Reward and SELFDESTRUCT records carry result null. Reward records carry null transactionHash and transactionPosition.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.12.1 · fd5c6b04](../../clients/besu_release.md) | `[]` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |
| [Besu · 26.12-develop · 7c0b3058](../../clients/besu_development.md) | `[]` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |
| [Erigon · 3.9.0 · f18cfaa3](../../clients/erigon_release.md) | `[]` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |
| [Erigon · 3.10.0-dev · 06e6448f](../../clients/erigon_development.md) | `[]` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |
| [Geth · 1.17.12-stable · d3ba1c85](../../clients/go-ethereum_release.md) | `[]` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |
| [Geth · 1.17.13-unstable · 9c1288ed](../../clients/go-ethereum_trace.md) | `[]` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | `[]` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |
| [Nethermind · 2.4.0-preview · e891d126](../../clients/nethermind_development.md) | `[]` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |
| [Nimbus · 0.4.5 · 0ccd0218](../../clients/nimbus-el_development.md) | 1 records | ⚠️ Differs | [Response](../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | `[]` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |
| [Reth · 2.12.1 · 9932dde7](../../clients/reth_development.md) | `[]` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "trace_filter",
  "params": [
    {
      "fromBlock": "0x0",
      "toBlock": "0x0"
    }
  ]
}
```

**Nimbus · 0.4.5 · 0ccd0218** (`Nimbus/v0.4.5-0ccd0218/linux-amd64/Nim-2.4.4`)

- [H05](../../decisions/H05.md): The genesis block has no transaction or reward records. 1 unexpected extra records, first {'action': {'author': '0x0000000000000000000000000000000000000000', 'rewardType': 'block', 'value': '0x4563918244f40000'}, 'blockHash': '0xcf99eb0a280bf38e32a54b8cb1d4403fd277ef7b4ff1836b6b2dc3d8d098e409', 'blockNumber': 0, 'result': None, 'subtraces': 0, 'traceAddress': [], 'transactionHash': None, 'transactionPosition': None, 'type': 'reward'}

</details>
