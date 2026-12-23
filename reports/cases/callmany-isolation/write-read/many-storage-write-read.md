# Write read/many storage write read

`trace_callMany` · callmany-isolation · [All reports](../../../README.md)

**What this checks:** Return one execution envelope per input call, in order. The second call reads the first call’s simulated write. Each call reports its own sender nonce transition, including a reverted call. Only the first call writes slot zero; reverted writes and later reads add no storage transition. Account balance deltas conserve transferred value, pay the exact miner tip and burn the selected block base fee, blob fee and any wei a same-transaction SELFDESTRUCT destroys.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.11.0 · a8548715](../../../clients/anvil_release.md) | 2 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/callmany-isolation/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/callmany-isolation/manifest.json) |
| [Anvil · 1.11.0-nightly · e0d6316a](../../../clients/anvil_development.md) | 2 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/callmany-isolation/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/callmany-isolation/manifest.json) |
| [Besu · 26.12.1 · fd5c6b04](../../../clients/besu_release.md) | 2 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/callmany-isolation/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/callmany-isolation/manifest.json) |
| [Besu · 26.12-develop · 7c0b3058](../../../clients/besu_development.md) | 2 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/callmany-isolation/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/callmany-isolation/manifest.json) |
| [Erigon · 3.9.0 · f18cfaa3](../../../clients/erigon_release.md) | 2 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/callmany-isolation/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/callmany-isolation/manifest.json) |
| [Erigon · 3.10.0-dev · 06e6448f](../../../clients/erigon_development.md) | 2 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/callmany-isolation/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/callmany-isolation/manifest.json) |
| [Geth · 1.17.12-stable · d3ba1c85](../../../clients/go-ethereum_release.md) | 2 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/callmany-isolation/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/callmany-isolation/manifest.json) |
| [Geth · 1.17.13-unstable · 9c1288ed](../../../clients/go-ethereum_trace.md) | 2 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/callmany-isolation/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/callmany-isolation/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../../clients/nethermind_release.md) | 2 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/callmany-isolation/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/callmany-isolation/manifest.json) |
| [Nethermind · 2.4.0-preview · e891d126](../../../clients/nethermind_development.md) | 2 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/callmany-isolation/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/callmany-isolation/manifest.json) |
| [Nimbus · 0.4.5 · 0ccd0218](../../../clients/nimbus-el_development.md) | 2 records | ✅ Checked cases agree | [Response](../../../../evidence/2026-12-23/eval/callmany-isolation/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/callmany-isolation/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../../clients/reth_release.md) | 2 records | ⚠️ Differs | [Response](../../../../evidence/2026-12-23/eval/callmany-isolation/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/callmany-isolation/manifest.json) |
| [Reth · 2.12.1 · 9932dde7](../../../clients/reth_development.md) | 2 records | ⚠️ Differs | [Response](../../../../evidence/2026-12-23/eval/callmany-isolation/observations.json.gz) · [Build/run](../../../../evidence/2026-12-23/eval/callmany-isolation/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "trace_callMany",
  "params": [
    [
      [
        {
          "data": "0x000000000000000000000000000000000000000000000000000000000000002a0000000000000000000000000000000000000000000000000000000000000000",
          "from": "0x7435ed30a8b4aeb0877cef0c6e8cffe834eb865f",
          "gas": "0x927c0",
          "gasPrice": "0x77359400",
          "to": "0x0000000000000000000000000000000000001001"
        },
        [
          "trace",
          "stateDiff"
        ]
      ],
      [
        {
          "data": "0x",
          "from": "0x7435ed30a8b4aeb0877cef0c6e8cffe834eb865f",
          "gas": "0x927c0",
          "gasPrice": "0x77359400",
          "to": "0x0000000000000000000000000000000000001001"
        },
        [
          "trace",
          "stateDiff"
        ]
      ]
    ],
    "0x30"
  ]
}
```

**Reth · 2.12.1 · 9932dde7** (`Reth Version: 2.12.1+9932dde7`)

- [H15](../../../decisions/H15.md): Account balance deltas conserve transferred value, pay the exact miner tip and burn the selected block base fee, blob fee and any wei a same-transaction SELFDESTRUCT destroys. Gas=43536 (root execution gas plus independently calculated Prague intrinsic/floor cost, less the modelled refund 0), price=2000000000, expected tip=1998322570/gas, burn=1677430/gas, blob fee and destroyed wei=0.
- [H15](../../../decisions/H15.md): Account balance deltas conserve transferred value, pay the exact miner tip and burn the selected block base fee, blob fee and any wei a same-transaction SELFDESTRUCT destroys. Gas=23137 (root execution gas plus independently calculated Prague intrinsic/floor cost, less the modelled refund 0), price=2000000000, expected tip=1998322570/gas, burn=1677430/gas, blob fee and destroyed wei=0.

**Reth · 2.12.1 · 749867fe** (`Reth Version: 2.12.1+749867fe`)

- [H15](../../../decisions/H15.md): Account balance deltas conserve transferred value, pay the exact miner tip and burn the selected block base fee, blob fee and any wei a same-transaction SELFDESTRUCT destroys. Gas=43536 (root execution gas plus independently calculated Prague intrinsic/floor cost, less the modelled refund 0), price=2000000000, expected tip=1998322570/gas, burn=1677430/gas, blob fee and destroyed wei=0.
- [H15](../../../decisions/H15.md): Account balance deltas conserve transferred value, pay the exact miner tip and burn the selected block base fee, blob fee and any wei a same-transaction SELFDESTRUCT destroys. Gas=23137 (root execution gas plus independently calculated Prague intrinsic/floor cost, less the modelled refund 0), price=2000000000, expected tip=1998322570/gas, burn=1677430/gas, blob fee and destroyed wei=0.

</details>
