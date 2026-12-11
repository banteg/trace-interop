# Root bn254

`trace_call` · vm-edges · [All reports](../../README.md)

**What this checks:** Unrequested stateDiff is null. Output remains a byte string under every trace selection. Every operation names its op and has only the specified members; stack words and storage operands use minimal hex quantities at every depth. Failed frames have an error string; an exceptional halt carries result null. An exceptional root precompile halt returns empty output, with no revertReason or success result. A root precompile has empty code and no VM instructions even on failure. The replay/raw root VM is an object with the frozen initcode or resolved one-hop execution code, 0x when no code runs. At every VM depth, every pc lies inside the code, PUSH matches bytecode, each step deducts its cost and a call or creation also receives its child leftover or, entering no frame, includes the gas it forwarded, subtraces appear only on calls and creations, MLOAD mem is its loaded word, call mem is the output window or the copied return data, and RETURN/REVERT report no mem.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.10.1 · 7c15a1dd](../../clients/anvil_release.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/vm-edges/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/vm-edges/manifest.json) |
| [Anvil · 1.10.2-nightly · ebcdcce9](../../clients/anvil_development.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/vm-edges/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/vm-edges/manifest.json) |
| [Besu · 26.11.3 · 88978bb4](../../clients/besu_release.md) | 1 call frames; nonempty output | ⚠️ Differs | [Response](../../../evidence/2026-12-11/supplement/vm-edges/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/vm-edges/manifest.json) |
| [Besu · 26.12-develop · af034515](../../clients/besu_development.md) | 1 call frames; output `0x` | ✅ Checked cases agree; ⚠️ result shape differs | [Response](../../../evidence/2026-12-11/supplement/vm-edges/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/vm-edges/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../clients/erigon_release.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/vm-edges/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/vm-edges/manifest.json) |
| [Erigon · 3.10.0-dev · 6eb5bc7c](../../clients/erigon_development.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/vm-edges/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/vm-edges/manifest.json) |
| [Geth · 1.17.12-unstable · a136837b](../../clients/go-ethereum_trace.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/vm-edges/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/vm-edges/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/vm-edges/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/vm-edges/manifest.json) |
| [Nethermind · 2.4.0-preview · 167b641f](../../clients/nethermind_development.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/vm-edges/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/vm-edges/manifest.json) |
| [Nimbus · 0.4.5 · e2f4acfe](../../clients/nimbus-el_development.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/vm-edges/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/vm-edges/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/vm-edges/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/vm-edges/manifest.json) |
| [Reth · 2.12.1 · 94cda3c9](../../clients/reth_development.md) | 1 call frames; output `0x` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-11/supplement/vm-edges/observations.json.gz) · [Build/run](../../../evidence/2026-12-11/supplement/vm-edges/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "trace_call",
  "params": [
    {
      "data": "0x000000000000000000000000000000000000000000000000000000000000002a000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
      "gas": "0xf4240",
      "to": "0x0000000000000000000000000000000000000006"
    },
    [
      "trace",
      "vmTrace"
    ],
    "latest"
  ]
}
```

**Besu · 26.12-develop · af034515** (`besu/v26.12-develop-af03451/linux-x86_64/openjdk-java-25`)

- Result shape at `trace/0`: {'action': {'callType': 'call', 'from': '0x0000000000000000000000000000000000000000', 'gas': '0xeee2c', 'input': '0x000000000000000000000000000000000000000000000000000000000000002a000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000

**Besu · 26.11.3 · 88978bb4** (`besu/v26.11.3/linux-x86_64/openjdk-java-25`)

- [H09](../../decisions/H09.md): An exceptional root precompile halt returns empty output, with no revertReason or success result. Output 0x6572726f72, root [{'action': {'callType': 'call', 'from': '0x0000000000000000000000000000000000000000', 'gas': '0xeee2c', 'input': '0x000000000000000000000000000000000000000000000000000000000000002a0000000000000000000

</details>
