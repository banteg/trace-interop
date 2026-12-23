# Filter credit

`trace_filter` · transition · [All reports](../../README.md)

**What this checks:** The range equals the transaction traces of its blocks in order, including the spend funded only by the withdrawal. The declared PoS range contains no synthetic PoW reward records, including withdrawal blocks. Reward and SELFDESTRUCT records carry result null. Reward records carry null transactionHash and transactionPosition.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.11.0 · a8548715](../../clients/anvil_release.md) | 3 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/transition/manifest.json) |
| [Anvil · 1.11.0-nightly · e0d6316a](../../clients/anvil_development.md) | 3 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/transition/manifest.json) |
| [Besu · 26.12.1 · fd5c6b04](../../clients/besu_release.md) | 5 records | ⚠️ Differs; ⚠️ result shape differs | [Response](../../../evidence/2026-12-23/eval/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/transition/manifest.json) |
| [Besu · 26.12-develop · 7c0b3058](../../clients/besu_development.md) | 5 records | ⚠️ Differs; ⚠️ result shape differs | [Response](../../../evidence/2026-12-23/eval/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/transition/manifest.json) |
| [Erigon · 3.9.0 · f18cfaa3](../../clients/erigon_release.md) | 3 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/transition/manifest.json) |
| [Erigon · 3.10.0-dev · 06e6448f](../../clients/erigon_development.md) | 3 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/transition/manifest.json) |
| [Geth · 1.17.12-stable · d3ba1c85](../../clients/go-ethereum_release.md) | 3 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/transition/manifest.json) |
| [Geth · 1.17.13-unstable · 9c1288ed](../../clients/go-ethereum_trace.md) | 3 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/transition/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | 3 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/transition/manifest.json) |
| [Nethermind · 2.4.0-preview · e891d126](../../clients/nethermind_development.md) | 3 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/transition/manifest.json) |
| [Nimbus · 0.4.5 · 0ccd0218](../../clients/nimbus-el_development.md) | 3 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/transition/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | 3 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/transition/manifest.json) |
| [Reth · 2.12.1 · 9932dde7](../../clients/reth_development.md) | 3 records | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/transition/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/transition/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "trace_filter",
  "params": [
    {
      "fromBlock": "0x2",
      "toBlock": "0x3"
    }
  ]
}
```

**Besu · 26.12-develop · 7c0b3058** (`besu/v26.12-develop-7c0b305/linux-x86_64/openjdk-java-25`)

- [H27](../../decisions/H27.md): The range equals the transaction traces of its blocks in order, including the spend funded only by the withdrawal. record 1: expected {'action': {'from': '0x7435ed30a8b4aeb0877cef0c6e8cffe834eb865f', 'to': '0x0000000000000000000000000000000000001002', 'value': '0x0'}, 'blockHash': '0x24a235f9a6ae3336ed9dbcfa4203469eca76a1150837c9b30a15585af3ace2f6', 'blockNumber': 3, 'error': None, 'result': {'output': '0x0000000000000000000000000000000000000000000000000de0b6b3a7640000'}, 'subtraces': 0, 'traceAddress': [], 'transactionHash': '0xcd375ad516bbeeaea924b6e78e80f308a6e43b77bdf1ab96ad903a2f06f9437f', 'transactionPosition': 0, 'type': 'call'}, got {'action': {'callType': 'call', 'from': '0x7435ed30a8b4aeb0877cef0c6e8cffe834eb865f', 'gas': '0x9858', 'input': '0x', 'to': '0x0000000000000000000000000000000000001002', 'value': '0x0'}, 'blockHash': '0x24a235f9a6ae3336ed9dbcfa4203469eca76a1150837c9b30a15585af3ace2f6', 'blockNumber': 3, 'result': {'gasUsed': '0xa3a', 'output': '0x0000000000000000000000000000000000000000000000000000000000000000'}, 'subtraces': 0, 'traceAddress': [], 'transactionHash': '0xcd375ad516bbeeaea924b6e78e80f308a6e43b77bdf1ab96ad903a2f06f9437f', 'transactionPosition': 0, 'type': 'call'}
- [H05](../../decisions/H05.md): The declared PoS range contains no synthetic PoW reward records, including withdrawal blocks. 2 reward records.
- Result shape at `3`: {'action': {'callType': 'call', 'from': '0x84e75c28348fb86acea1a93a39426d7d60f4cc46', 'input': '0x', 'to': '0x0000000000000000000000000000000000001002', 'value': '0x2a'}, 'blockHash': '0x24a235f9a6ae3336ed9dbcfa4203469eca76a1150837c9b30a15585af3ace2f6', 'blockNumber': 3, 'result': {'gasUsed': '0x0',

**Besu · 26.12.1 · fd5c6b04** (`besu/v26.12.1/linux-x86_64/openjdk-java-25`)

- [H27](../../decisions/H27.md): The range equals the transaction traces of its blocks in order, including the spend funded only by the withdrawal. record 1: expected {'action': {'from': '0x7435ed30a8b4aeb0877cef0c6e8cffe834eb865f', 'to': '0x0000000000000000000000000000000000001002', 'value': '0x0'}, 'blockHash': '0x24a235f9a6ae3336ed9dbcfa4203469eca76a1150837c9b30a15585af3ace2f6', 'blockNumber': 3, 'error': None, 'result': {'output': '0x0000000000000000000000000000000000000000000000000de0b6b3a7640000'}, 'subtraces': 0, 'traceAddress': [], 'transactionHash': '0xcd375ad516bbeeaea924b6e78e80f308a6e43b77bdf1ab96ad903a2f06f9437f', 'transactionPosition': 0, 'type': 'call'}, got {'action': {'callType': 'call', 'from': '0x7435ed30a8b4aeb0877cef0c6e8cffe834eb865f', 'gas': '0x9858', 'input': '0x', 'to': '0x0000000000000000000000000000000000001002', 'value': '0x0'}, 'blockHash': '0x24a235f9a6ae3336ed9dbcfa4203469eca76a1150837c9b30a15585af3ace2f6', 'blockNumber': 3, 'result': {'gasUsed': '0xa3a', 'output': '0x0000000000000000000000000000000000000000000000000000000000000000'}, 'subtraces': 0, 'traceAddress': [], 'transactionHash': '0xcd375ad516bbeeaea924b6e78e80f308a6e43b77bdf1ab96ad903a2f06f9437f', 'transactionPosition': 0, 'type': 'call'}
- [H05](../../decisions/H05.md): The declared PoS range contains no synthetic PoW reward records, including withdrawal blocks. 2 reward records.
- Result shape at `3`: {'action': {'callType': 'call', 'from': '0x84e75c28348fb86acea1a93a39426d7d60f4cc46', 'input': '0x', 'to': '0x0000000000000000000000000000000000001002', 'value': '0x2a'}, 'blockHash': '0x24a235f9a6ae3336ed9dbcfa4203469eca76a1150837c9b30a15585af3ace2f6', 'blockNumber': 3, 'result': {'gasUsed': '0x0',

</details>
