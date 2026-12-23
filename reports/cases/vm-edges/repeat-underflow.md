# Repeat underflow

`trace_call` · vm-edges · [All reports](../../README.md)

**What this checks:** Unrequested trace is an empty array. Unrequested stateDiff is null. Output remains a byte string under every trace selection. Every operation names its op and has only the specified members; stack words and storage operands use minimal hex quantities at every depth. Both calls at the same pc retain separate empty child traces, the forwarded gas charge and the parent continuation. The replay/raw root VM is an object with the frozen initcode or resolved one-hop execution code, 0x when no code runs. At every VM depth, every pc lies inside the code, PUSH matches bytecode, each step deducts its cost and a call or creation also receives its child leftover or, entering no frame, includes the gas it forwarded, subtraces appear only on calls and creations, MLOAD mem is its loaded word, call mem is the output window or the copied return data, and RETURN/REVERT report no mem. Root VM bytecode equals the creation input.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.11.0 · a8548715](../../clients/anvil_release.md) | 0 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/vm-edges/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/vm-edges/manifest.json) |
| [Anvil · 1.11.0-nightly · e0d6316a](../../clients/anvil_development.md) | 0 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/vm-edges/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/vm-edges/manifest.json) |
| [Besu · 26.12.1 · fd5c6b04](../../clients/besu_release.md) | 0 call frames; output `0x` | ⚠️ Differs; ⚠️ result shape differs | [Response](../../../evidence/2026-12-23/eval/vm-edges/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/vm-edges/manifest.json) |
| [Besu · 26.12-develop · 7c0b3058](../../clients/besu_development.md) | 0 call frames; output `0x` | ⚠️ Differs; ⚠️ result shape differs | [Response](../../../evidence/2026-12-23/eval/vm-edges/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/vm-edges/manifest.json) |
| [Erigon · 3.9.0 · f18cfaa3](../../clients/erigon_release.md) | 0 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/vm-edges/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/vm-edges/manifest.json) |
| [Erigon · 3.10.0-dev · 06e6448f](../../clients/erigon_development.md) | 0 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/vm-edges/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/vm-edges/manifest.json) |
| [Geth · 1.17.12-stable · d3ba1c85](../../clients/go-ethereum_release.md) | 0 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/vm-edges/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/vm-edges/manifest.json) |
| [Geth · 1.17.13-unstable · 9c1288ed](../../clients/go-ethereum_trace.md) | 0 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/vm-edges/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/vm-edges/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | 0 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/vm-edges/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/vm-edges/manifest.json) |
| [Nethermind · 2.4.0-preview · e891d126](../../clients/nethermind_development.md) | 0 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/vm-edges/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/vm-edges/manifest.json) |
| [Nimbus · 0.4.5 · 0ccd0218](../../clients/nimbus-el_development.md) | 0 call frames; output `0x` | ⚠️ Differs | [Response](../../../evidence/2026-12-23/eval/vm-edges/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/vm-edges/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | 0 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/vm-edges/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/vm-edges/manifest.json) |
| [Reth · 2.12.1 · 9932dde7](../../clients/reth_development.md) | 0 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/vm-edges/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/vm-edges/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "trace_call",
  "params": [
    {
      "data": "0x6b600180600b6000396000f301600052600c60146000f060005260025b60006000600060006000600051612710f1506001900380601c575000",
      "gas": "0xf4240"
    },
    [
      "vmTrace"
    ],
    "latest"
  ]
}
```

**Besu · 26.12-develop · 7c0b3058** (`besu/v26.12-develop-7c0b305/linux-x86_64/openjdk-java-25`)

- [H21](../../decisions/H21.md): Every operation names its op and has only the specified members; stack words and storage operands use minimal hex quantities at every depth. First at root pc 0: members ['cost', 'ex', 'pc', 'sub'] (53 in total).
- Result shape at `vmTrace`: {'code': '0x6b600180600b6000396000f301600052600c60146000f060005260025b60006000600060006000600051612710f1506001900380601c575000', 'ops': [{'cost': 3, 'ex': {'mem': None, 'push': ['0x600180600b6000396000f301'], 'store': None, 'used': 946225}, 'pc': 0, 'sub': None}, {'cost': 3, 'ex': {'mem': None, 'pus

**Besu · 26.12.1 · fd5c6b04** (`besu/v26.12.1/linux-x86_64/openjdk-java-25`)

- [H21](../../decisions/H21.md): Every operation names its op and has only the specified members; stack words and storage operands use minimal hex quantities at every depth. First at root pc 0: members ['cost', 'ex', 'pc', 'sub'] (53 in total).
- Result shape at `vmTrace`: {'code': '0x6b600180600b6000396000f301600052600c60146000f060005260025b60006000600060006000600051612710f1506001900380601c575000', 'ops': [{'cost': 3, 'ex': {'mem': None, 'push': ['0x600180600b6000396000f301'], 'store': None, 'used': 946225}, 'pc': 0, 'sub': None}, {'cost': 3, 'ex': {'mem': None, 'pus

**Nimbus · 0.4.5 · 0ccd0218** (`Nimbus/v0.4.5-0ccd0218/linux-amd64/Nim-2.4.4`)

- [H20](../../decisions/H20.md): Both calls at the same pc retain separate empty child traces, the forwarded gas charge and the parent continuation. Expected two calls at pc 45 costing 10100 each, then STOP at 56. Got calls at indices [19, 36], costs [10100, 10100].

</details>
