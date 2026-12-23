# Response small

`trace_call` · rpc-limits · [All reports](../../README.md)

**What this checks:** Unrequested trace is an empty array. Unrequested stateDiff is null. Output remains a byte string under every trace selection. Every operation names its op and has only the specified members; stack words and storage operands use minimal hex quantities at every depth. A complete CODECOPY delta contains all bytes at the requested destination. An enforced response limit requires an explicit error or an abort after output begins. A successful CODECOPY trace includes all three pushes, the copy and the final STOP. The independently executable replay/raw root has exact costs, post-step gas, stack and memory effects. At every VM depth, every pc lies inside the code, PUSH matches bytecode, each step deducts its cost and a call or creation also receives its child leftover or, entering no frame, includes the gas it forwarded, subtraces appear only on calls and creations, MLOAD mem is its loaded word, call mem is the output window or the copied return data, and RETURN/REVERT report no mem. Root VM bytecode equals the creation input. Every modelled step has exact opcode cost, post-step gas, stack effects, memory writes and storage effects. Modelled execution returns exactly the independently computed bytes.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.11.0 · a8548715](../../clients/anvil_release.md) | 0 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/rpc-limits/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/rpc-limits/manifest.json) |
| [Anvil · 1.11.0-nightly · e0d6316a](../../clients/anvil_development.md) | 0 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/rpc-limits/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/rpc-limits/manifest.json) |
| [Besu · 26.12.1 · fd5c6b04](../../clients/besu_release.md) | 0 call frames; output `0x` | ⚠️ Differs; ⚠️ result shape differs | [Response](../../../evidence/2026-12-23/eval/rpc-limits/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/rpc-limits/manifest.json) |
| [Besu · 26.12-develop · 7c0b3058](../../clients/besu_development.md) | 0 call frames; output `0x` | ⚠️ Differs; ⚠️ result shape differs | [Response](../../../evidence/2026-12-23/eval/rpc-limits/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/rpc-limits/manifest.json) |
| [Erigon · 3.9.0 · f18cfaa3](../../clients/erigon_release.md) | 0 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/rpc-limits/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/rpc-limits/manifest.json) |
| [Erigon · 3.10.0-dev · 06e6448f](../../clients/erigon_development.md) | 0 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/rpc-limits/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/rpc-limits/manifest.json) |
| [Geth · 1.17.12-stable · d3ba1c85](../../clients/go-ethereum_release.md) | 0 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/rpc-limits/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/rpc-limits/manifest.json) |
| [Geth · 1.17.13-unstable · 9c1288ed](../../clients/go-ethereum_trace.md) | 0 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/rpc-limits/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/rpc-limits/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | 0 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/rpc-limits/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/rpc-limits/manifest.json) |
| [Nethermind · 2.4.0-preview · e891d126](../../clients/nethermind_development.md) | 0 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/rpc-limits/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/rpc-limits/manifest.json) |
| [Nimbus · 0.4.5 · 0ccd0218](../../clients/nimbus-el_development.md) | 0 call frames; output `0x` | ⚠️ Differs | [Response](../../../evidence/2026-12-23/eval/rpc-limits/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/rpc-limits/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | 0 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/rpc-limits/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/rpc-limits/manifest.json) |
| [Reth · 2.12.1 · 9932dde7](../../clients/reth_development.md) | 0 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/rpc-limits/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/rpc-limits/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "trace_call",
  "params": [
    {
      "data": "0x611000604060003900",
      "gas": "0x1e8480"
    },
    [
      "vmTrace"
    ],
    "latest"
  ]
}
```

**Besu · 26.12-develop · 7c0b3058** (`besu/v26.12-develop-7c0b305/linux-x86_64/openjdk-java-25`)

- [H21](../../decisions/H21.md): Every operation names its op and has only the specified members; stack words and storage operands use minimal hex quantities at every depth. First at root pc 0: members ['cost', 'ex', 'pc', 'sub'] (5 in total).
- Result shape at `vmTrace`: {'code': '0x611000604060003900', 'ops': [{'cost': 3, 'ex': {'mem': None, 'push': ['0x1000'], 'store': None, 'used': 1946887}, 'pc': 0, 'sub': None}, {'cost': 3, 'ex': {'mem': None, 'push': ['0x40'], 'store': None, 'used': 1946884}, 'pc': 3, 'sub': None}, {'cost': 3, 'ex': {'mem': None, 'push': ['0x0

**Besu · 26.12.1 · fd5c6b04** (`besu/v26.12.1/linux-x86_64/openjdk-java-25`)

- [H21](../../decisions/H21.md): Every operation names its op and has only the specified members; stack words and storage operands use minimal hex quantities at every depth. First at root pc 0: members ['cost', 'ex', 'pc', 'sub'] (5 in total).
- Result shape at `vmTrace`: {'code': '0x611000604060003900', 'ops': [{'cost': 3, 'ex': {'mem': None, 'push': ['0x1000'], 'store': None, 'used': 1946887}, 'pc': 0, 'sub': None}, {'cost': 3, 'ex': {'mem': None, 'push': ['0x40'], 'store': None, 'used': 1946884}, 'pc': 3, 'sub': None}, {'cost': 3, 'ex': {'mem': None, 'push': ['0x0

**Nimbus · 0.4.5 · 0ccd0218** (`Nimbus/v0.4.5-0ccd0218/linux-amd64/Nim-2.4.4`)

- [H20](../../decisions/H20.md): A successful CODECOPY trace includes all three pushes, the copy and the final STOP. Observed pcs [0, 3, 5, 7].
- [H20](../../decisions/H20.md): The independently executable replay/raw root has exact costs, post-step gas, stack and memory effects. operation count 4 != 5
- [H20](../../decisions/H20.md): Every modelled step has exact opcode cost, post-step gas, stack effects, memory writes and storage effects. operation count 4 != 5

</details>
