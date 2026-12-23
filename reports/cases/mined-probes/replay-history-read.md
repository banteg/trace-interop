# Replay history read

`trace_replayTransaction` · mined-probes · [All reports](../../README.md)

**What this checks:** Individual replay includes its transactionHash. Output remains a byte string under every trace selection. Every operation names its op and has only the specified members; stack words and storage operands use minimal hex quantities at every depth. Replay applies the block’s pre-transaction system call, so the read returns the value the block stored. Replay applies the block’s pre-transaction system call, so the read returns the value the block stored. The reader records STATICCALL success and the word in slots 1 and 0. Block-level system writes belong to no transaction’s stateDiff. The reader makes one STATICCALL to the system contract. The vmTrace SSTOREs write the observed success flag and word. Account balance deltas conserve transferred value, pay the exact miner tip and burn the selected block base fee, blob fee and any wei a same-transaction SELFDESTRUCT destroys.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.11.0 · a8548715](../../clients/anvil_release.md) | 2 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/mined-probes/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/mined-probes/manifest.json) |
| [Anvil · 1.11.0-nightly · e0d6316a](../../clients/anvil_development.md) | 2 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/mined-probes/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/mined-probes/manifest.json) |
| [Besu · 26.12.1 · fd5c6b04](../../clients/besu_release.md) | 2 call frames; nonempty output | ⚠️ Differs; ⚠️ result shape differs | [Response](../../../evidence/2026-12-23/eval/mined-probes/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/mined-probes/manifest.json) |
| [Besu · 26.12-develop · 7c0b3058](../../clients/besu_development.md) | 2 call frames; nonempty output | ⚠️ Differs; ⚠️ result shape differs | [Response](../../../evidence/2026-12-23/eval/mined-probes/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/mined-probes/manifest.json) |
| [Erigon · 3.9.0 · f18cfaa3](../../clients/erigon_release.md) | 2 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/mined-probes/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/mined-probes/manifest.json) |
| [Erigon · 3.10.0-dev · 06e6448f](../../clients/erigon_development.md) | 2 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/mined-probes/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/mined-probes/manifest.json) |
| [Geth · 1.17.12-stable · d3ba1c85](../../clients/go-ethereum_release.md) | 2 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/mined-probes/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/mined-probes/manifest.json) |
| [Geth · 1.17.13-unstable · 9c1288ed](../../clients/go-ethereum_trace.md) | 2 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/mined-probes/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/mined-probes/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | 2 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/mined-probes/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/mined-probes/manifest.json) |
| [Nethermind · 2.4.0-preview · e891d126](../../clients/nethermind_development.md) | 2 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/mined-probes/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/mined-probes/manifest.json) |
| [Nimbus · 0.4.5 · 0ccd0218](../../clients/nimbus-el_development.md) | 2 call frames; nonempty output | ⚠️ Differs | [Response](../../../evidence/2026-12-23/eval/mined-probes/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/mined-probes/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | 2 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/mined-probes/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/mined-probes/manifest.json) |
| [Reth · 2.12.1 · 9932dde7](../../clients/reth_development.md) | 2 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/mined-probes/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/mined-probes/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "trace_replayTransaction",
  "params": [
    "0x5bff67694ccfbfa88f7d81a185ee437e5b484809505cc49446810603b5f823f2",
    [
      "trace",
      "stateDiff",
      "vmTrace"
    ]
  ]
}
```

**Besu · 26.12-develop · 7c0b3058** (`besu/v26.12-develop-7c0b305/linux-x86_64/openjdk-java-25`)

- [H21](../../decisions/H21.md): Every operation names its op and has only the specified members; stack words and storage operands use minimal hex quantities at every depth. First at root pc 0: members ['cost', 'ex', 'pc', 'sub'] (56 in total).
- [H28](../../decisions/H28.md): Replay applies the block’s pre-transaction system call, so the read returns the value the block stored. Expected 0x2bbb1ec4c4b7d44e05e437734ee13d193a22291da15db8b43316bfa0376b206d, got 0x0000000000000000000000000000000000000000000000000000000000000000.
- [H28](../../decisions/H28.md): Replay applies the block’s pre-transaction system call, so the read returns the value the block stored. The reader records STATICCALL success and the word in slots 1 and 0. 0x0000000000000000000000000000000000002935: expected {'balance': '=', 'code': '=', 'nonce': '=', 'storage': {'0x0000000000000000000000000000000000000000000000000000000000000000': {'*': {'from': '0x0000000000000000000000000000000000000000000000000000000000000000', 'to': '0x2bbb1ec4c4b7d44e05e437734ee13d193a22291da15db8b43316bfa0376b206d'}}, '0x0000000000000000000000000000000000000000000000000000000000000001': {'*': {'from': '0x0000000000000000000000000000000000000000000000000000000000000000', 'to': '0x0000000000000000000000000000000000000000000000000000000000000001'}}}}, got {'balance': '=', 'code': '=', 'nonce': '=', 'storage': {'0x0000000000000000000000000000000000000000000000000000000000000001': {'*': {'from': '0x0000000000000000000000000000000000000000000000000000000000000000', 'to': '0x0000000000000000000000000000000000000000000000000000000000000001'}}}}.
- [H28](../../decisions/H28.md): Replay applies the block’s pre-transaction system call, so the read returns the value the block stored. call [0]: result.output 0x0000000000000000000000000000000000000000000000000000000000000000 != 0x2bbb1ec4c4b7d44e05e437734ee13d193a22291da15db8b43316bfa0376b206d
- [H28](../../decisions/H28.md): Replay applies the block’s pre-transaction system call, so the read returns the value the block stored. call []: result.output 0x0000000000000000000000000000000000000000000000000000000000000000 != 0x2bbb1ec4c4b7d44e05e437734ee13d193a22291da15db8b43316bfa0376b206d
- [H28](../../decisions/H28.md): The vmTrace SSTOREs write the observed success flag and word. Expected root SSTORE effects [('0x1', '0x1'), ('0x0', '0x2bbb1ec4c4b7d44e05e437734ee13d193a22291da15db8b43316bfa0376b206d')], got [('0x1', '0x1'), ('0x0', '0x0')].
- [H16](../../decisions/H16.md): Account balance deltas conserve transferred value, pay the exact miner tip and burn the selected block base fee, blob fee and any wei a same-transaction SELFDESTRUCT destroys. Gas=70071 (independent receipt), price=2765670938, expected tip=2000000000/gas, burn=765670938/gas, blob fee and destroyed wei=0.
- Result shape at `/`: {'output': '0x0000000000000000000000000000000000000000000000000000000000000000', 'stateDiff': {'0x0000000000000000000000000000000000000000': {'balance': {'*': {'from': '0x816901b22000', 'to': '0xdcabb2f63c00'}}, 'code': '=', 'nonce': '=', 'storage': {}}, '0x0000000000000000000000000000000000002935':

**Besu · 26.12.1 · fd5c6b04** (`besu/v26.12.1/linux-x86_64/openjdk-java-25`)

- [H21](../../decisions/H21.md): Every operation names its op and has only the specified members; stack words and storage operands use minimal hex quantities at every depth. First at root pc 0: members ['cost', 'ex', 'pc', 'sub'] (56 in total).
- [H28](../../decisions/H28.md): Replay applies the block’s pre-transaction system call, so the read returns the value the block stored. Expected 0x2bbb1ec4c4b7d44e05e437734ee13d193a22291da15db8b43316bfa0376b206d, got 0x0000000000000000000000000000000000000000000000000000000000000000.
- [H28](../../decisions/H28.md): Replay applies the block’s pre-transaction system call, so the read returns the value the block stored. The reader records STATICCALL success and the word in slots 1 and 0. 0x0000000000000000000000000000000000002935: expected {'balance': '=', 'code': '=', 'nonce': '=', 'storage': {'0x0000000000000000000000000000000000000000000000000000000000000000': {'*': {'from': '0x0000000000000000000000000000000000000000000000000000000000000000', 'to': '0x2bbb1ec4c4b7d44e05e437734ee13d193a22291da15db8b43316bfa0376b206d'}}, '0x0000000000000000000000000000000000000000000000000000000000000001': {'*': {'from': '0x0000000000000000000000000000000000000000000000000000000000000000', 'to': '0x0000000000000000000000000000000000000000000000000000000000000001'}}}}, got {'balance': '=', 'code': '=', 'nonce': '=', 'storage': {'0x0000000000000000000000000000000000000000000000000000000000000001': {'*': {'from': '0x0000000000000000000000000000000000000000000000000000000000000000', 'to': '0x0000000000000000000000000000000000000000000000000000000000000001'}}}}.
- [H28](../../decisions/H28.md): Replay applies the block’s pre-transaction system call, so the read returns the value the block stored. call [0]: result.output 0x0000000000000000000000000000000000000000000000000000000000000000 != 0x2bbb1ec4c4b7d44e05e437734ee13d193a22291da15db8b43316bfa0376b206d
- [H28](../../decisions/H28.md): Replay applies the block’s pre-transaction system call, so the read returns the value the block stored. call []: result.output 0x0000000000000000000000000000000000000000000000000000000000000000 != 0x2bbb1ec4c4b7d44e05e437734ee13d193a22291da15db8b43316bfa0376b206d
- [H28](../../decisions/H28.md): The vmTrace SSTOREs write the observed success flag and word. Expected root SSTORE effects [('0x1', '0x1'), ('0x0', '0x2bbb1ec4c4b7d44e05e437734ee13d193a22291da15db8b43316bfa0376b206d')], got [('0x1', '0x1'), ('0x0', '0x0')].
- [H16](../../decisions/H16.md): Account balance deltas conserve transferred value, pay the exact miner tip and burn the selected block base fee, blob fee and any wei a same-transaction SELFDESTRUCT destroys. Gas=70071 (independent receipt), price=2765670938, expected tip=2000000000/gas, burn=765670938/gas, blob fee and destroyed wei=0.
- Result shape at `/`: {'output': '0x0000000000000000000000000000000000000000000000000000000000000000', 'stateDiff': {'0x0000000000000000000000000000000000000000': {'balance': {'*': {'from': '0x816901b22000', 'to': '0xdcabb2f63c00'}}, 'code': '=', 'nonce': '=', 'storage': {}}, '0x0000000000000000000000000000000000002935':

**Nimbus · 0.4.5 · 0ccd0218** (`Nimbus/v0.4.5-0ccd0218/linux-amd64/Nim-2.4.4`)

- [H28](../../decisions/H28.md): Replay applies the block’s pre-transaction system call, so the read returns the value the block stored. Expected 0x2bbb1ec4c4b7d44e05e437734ee13d193a22291da15db8b43316bfa0376b206d, got 0x0000000000000000000000000000000000000000000000000000000000000000.
- [H28](../../decisions/H28.md): Replay applies the block’s pre-transaction system call, so the read returns the value the block stored. The reader records STATICCALL success and the word in slots 1 and 0. 0x0000000000000000000000000000000000002935: expected {'balance': '=', 'code': '=', 'nonce': '=', 'storage': {'0x0000000000000000000000000000000000000000000000000000000000000000': {'*': {'from': '0x0000000000000000000000000000000000000000000000000000000000000000', 'to': '0x2bbb1ec4c4b7d44e05e437734ee13d193a22291da15db8b43316bfa0376b206d'}}, '0x0000000000000000000000000000000000000000000000000000000000000001': {'*': {'from': '0x0000000000000000000000000000000000000000000000000000000000000000', 'to': '0x0000000000000000000000000000000000000000000000000000000000000001'}}}}, got {'balance': '=', 'code': '=', 'nonce': '=', 'storage': {'0x0000000000000000000000000000000000000000000000000000000000000001': {'*': {'from': '0x0000000000000000000000000000000000000000000000000000000000000000', 'to': '0x0000000000000000000000000000000000000000000000000000000000000001'}}}}.
- [H28](../../decisions/H28.md): Replay applies the block’s pre-transaction system call, so the read returns the value the block stored. call [0]: result.output 0x0000000000000000000000000000000000000000000000000000000000000000 != 0x2bbb1ec4c4b7d44e05e437734ee13d193a22291da15db8b43316bfa0376b206d
- [H28](../../decisions/H28.md): Replay applies the block’s pre-transaction system call, so the read returns the value the block stored. call []: result.output 0x0000000000000000000000000000000000000000000000000000000000000000 != 0x2bbb1ec4c4b7d44e05e437734ee13d193a22291da15db8b43316bfa0376b206d
- [H28](../../decisions/H28.md): The vmTrace SSTOREs write the observed success flag and word. Expected root SSTORE effects [('0x1', '0x1'), ('0x0', '0x2bbb1ec4c4b7d44e05e437734ee13d193a22291da15db8b43316bfa0376b206d')], got [('0x1', '0x1'), ('0x0', '0x0')].
- [H16](../../decisions/H16.md): Account balance deltas conserve transferred value, pay the exact miner tip and burn the selected block base fee, blob fee and any wei a same-transaction SELFDESTRUCT destroys. Gas=70071 (independent receipt), price=2765670938, expected tip=2000000000/gas, burn=765670938/gas, blob fee and destroyed wei=0.

</details>
