# Sequential funding large/many/trace statediff vmtrace

`trace_callMany` · fee-policy · [All reports](../../../../README.md)

**What this checks:** A failure found after output exists is one complete JSON-RPC error with no partial result, or an aborted transport. Reject the independently invalid call for its fee/funding violation; a defect invalid regardless of state takes precedence. The eth_simulateV1 code is recommended. A supplied error.data.index must identify the failing decoded item; the field is recommended. Return one execution envelope per input call, in order. Reject this independently invalid fee/funding request before execution.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.11.0 · a8548715](../../../../clients/anvil_release.md) | RPC error `-32003` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-23/eval/fee-policy/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-23/eval/fee-policy/manifest.json) |
| [Anvil · 1.11.0-nightly · e0d6316a](../../../../clients/anvil_development.md) | RPC error `-32003` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-23/eval/fee-policy/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-23/eval/fee-policy/manifest.json) |
| [Besu · 26.12.1 · fd5c6b04](../../../../clients/besu_release.md) | RPC error `-32004` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-23/eval/fee-policy/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-23/eval/fee-policy/manifest.json) |
| [Besu · 26.12-develop · 7c0b3058](../../../../clients/besu_development.md) | RPC error `-32004` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-23/eval/fee-policy/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-23/eval/fee-policy/manifest.json) |
| [Erigon · 3.9.0 · f18cfaa3](../../../../clients/erigon_release.md) | RPC error `-38014` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-23/eval/fee-policy/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-23/eval/fee-policy/manifest.json) |
| [Erigon · 3.10.0-dev · 06e6448f](../../../../clients/erigon_development.md) | RPC error `-38014` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-23/eval/fee-policy/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-23/eval/fee-policy/manifest.json) |
| [Geth · 1.17.12-stable · d3ba1c85](../../../../clients/go-ethereum_release.md) | RPC error `-38014` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-23/eval/fee-policy/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-23/eval/fee-policy/manifest.json) |
| [Geth · 1.17.13-unstable · 9c1288ed](../../../../clients/go-ethereum_trace.md) | RPC error `-38014` | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-23/eval/fee-policy/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-23/eval/fee-policy/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../../../clients/nethermind_release.md) | transport error | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-23/eval/fee-policy/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-23/eval/fee-policy/manifest.json) |
| [Nethermind · 2.4.0-preview · e891d126](../../../../clients/nethermind_development.md) | transport error | ✅ Checked cases agree | [Response](../../../../../evidence/2026-12-23/eval/fee-policy/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-23/eval/fee-policy/manifest.json) |
| [Nimbus · 0.4.5 · 0ccd0218](../../../../clients/nimbus-el_development.md) | 2 records | ⚠️ Differs | [Response](../../../../../evidence/2026-12-23/eval/fee-policy/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-23/eval/fee-policy/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../../../clients/reth_release.md) | 2 records | ⚠️ Differs | [Response](../../../../../evidence/2026-12-23/eval/fee-policy/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-23/eval/fee-policy/manifest.json) |
| [Reth · 2.12.1 · 9932dde7](../../../../clients/reth_development.md) | 2 records | ⚠️ Differs | [Response](../../../../../evidence/2026-12-23/eval/fee-policy/observations.json.gz) · [Build/run](../../../../../evidence/2026-12-23/eval/fee-policy/manifest.json) |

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
          "data": "0x6113885b600190038060035700",
          "from": "0x7e5f4552091a69125d5dfcb7b8c2659029395bdf",
          "gas": "0x30d40",
          "gasPrice": "0x2da282a9",
          "value": "0x0"
        },
        [
          "trace",
          "stateDiff",
          "vmTrace"
        ]
      ],
      [
        {
          "data": "0x",
          "from": "0x7e5f4552091a69125d5dfcb7b8c2659029395bdf",
          "gas": "0x30d40",
          "gasPrice": "0x2da282a9",
          "to": "0x0000000000000000000000000000000000004444",
          "value": "0xde02b6f7625c0c0"
        },
        [
          "trace",
          "stateDiff",
          "vmTrace"
        ]
      ]
    ],
    "latest"
  ]
}
```

**Nimbus · 0.4.5 · 0ccd0218** (`Nimbus/v0.4.5-0ccd0218/linux-amd64/Nim-2.4.4`)

- [H25](../../../../decisions/H25.md): A failure found after output exists is one complete JSON-RPC error with no partial result, or an aborted transport. Completed the bundle, so no failure occurred after output existed.
- [H15](../../../../decisions/H15.md): Reject this independently invalid fee/funding request before execution. Second call funding must use the post-fee balance of the first call, whose trace is large.

**Reth · 2.12.1 · 9932dde7** (`Reth Version: 2.12.1+9932dde7`)

- [H25](../../../../decisions/H25.md): A failure found after output exists is one complete JSON-RPC error with no partial result, or an aborted transport. Completed the bundle, so no failure occurred after output existed.
- [H15](../../../../decisions/H15.md): Reject this independently invalid fee/funding request before execution. Second call funding must use the post-fee balance of the first call, whose trace is large.

**Reth · 2.12.1 · 749867fe** (`Reth Version: 2.12.1+749867fe`)

- [H25](../../../../decisions/H25.md): A failure found after output exists is one complete JSON-RPC error with no partial result, or an aborted transport. Completed the bundle, so no failure occurred after output existed.
- [H15](../../../../decisions/H15.md): Reject this independently invalid fee/funding request before execution. Second call funding must use the post-fee balance of the first call, whose trace is large.

</details>
