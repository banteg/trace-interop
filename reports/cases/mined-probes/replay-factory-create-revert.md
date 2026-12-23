# Replay factory create revert

`trace_replayTransaction` · mined-probes · [All reports](../../README.md)

**What this checks:** Individual replay includes its transactionHash. Output remains a byte string under every trace selection. Every operation names its op and has only the specified members; stack words and storage operands use minimal hex quantities at every depth. Failed frames have an error string; an exceptional halt carries result null. A REVERT frame keeps result {gasUsed, output}; a reverted CREATE has no address or code. The sender pays value, receipt gas at the effective price and any blob fee, and its nonce advances once. The fee recipient gains exactly the priority fee on the receipt gas. The factory call contains its failed nested create frame. The handled nested failure leaves the root successful; root gasUsed is its execution gas, action.gas excludes intrinsic gas. A reverted nested CREATE reports error Reverted and result {gasUsed, output} without address or code. The would-be address of a reverted nested CREATE has no account diff. The creator’s nonce increment survives its child’s REVERT. State-diff account markers agree with genesis and prior signed-transaction existence, including empty fields; a modelled new account is reported. Account balance deltas conserve transferred value, pay the exact miner tip and burn the selected block base fee, blob fee and any wei a same-transaction SELFDESTRUCT destroys.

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
| [Nimbus · 0.4.5 · 0ccd0218](../../clients/nimbus-el_development.md) | 2 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/mined-probes/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/mined-probes/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | 2 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/mined-probes/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/mined-probes/manifest.json) |
| [Reth · 2.12.1 · 9932dde7](../../clients/reth_development.md) | 2 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/mined-probes/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/mined-probes/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "trace_replayTransaction",
  "params": [
    "0xffba49c281a4842a09a763f7723d4d6d210f1c6c33463e4c7828e50e27dc2b74",
    [
      "trace",
      "stateDiff",
      "vmTrace"
    ]
  ]
}
```

**Besu · 26.12-develop · 7c0b3058** (`besu/v26.12-develop-7c0b305/linux-x86_64/openjdk-java-25`)

- [H21](../../decisions/H21.md): Every operation names its op and has only the specified members; stack words and storage operands use minimal hex quantities at every depth. First at root pc 0: members ['cost', 'ex', 'pc', 'sub'] (19 in total).
- [H09](../../decisions/H09.md): A REVERT frame keeps result {gasUsed, output}; a reverted CREATE has no address or code. First at traceAddress [0]: error 'Reverted', result omitted.
- [H09](../../decisions/H09.md): A reverted nested CREATE reports error Reverted and result {gasUsed, output} without address or code. create [0]: result None != {'gasUsed': '0x11', 'output': '0xdeadbeef'}
- Result shape at `/`: {'output': '0x0000000000000000000000000000000000000000000000000000000000000000', 'stateDiff': {'0x0000000000000000000000000000000000000000': {'balance': {'*': {'from': '0x189b4a90c8800', 'to': '0x1ea8d660b1000'}}, 'code': '=', 'nonce': '=', 'storage': {}}, '0x000000000000000000000000000000000000fac0

**Besu · 26.12.1 · fd5c6b04** (`besu/v26.12.1/linux-x86_64/openjdk-java-25`)

- [H21](../../decisions/H21.md): Every operation names its op and has only the specified members; stack words and storage operands use minimal hex quantities at every depth. First at root pc 0: members ['cost', 'ex', 'pc', 'sub'] (19 in total).
- [H09](../../decisions/H09.md): A REVERT frame keeps result {gasUsed, output}; a reverted CREATE has no address or code. First at traceAddress [0]: error 'Reverted', result omitted.
- [H09](../../decisions/H09.md): A reverted nested CREATE reports error Reverted and result {gasUsed, output} without address or code. create [0]: result None != {'gasUsed': '0x11', 'output': '0xdeadbeef'}
- Result shape at `/`: {'output': '0x0000000000000000000000000000000000000000000000000000000000000000', 'stateDiff': {'0x0000000000000000000000000000000000000000': {'balance': {'*': {'from': '0x189b4a90c8800', 'to': '0x1ea8d660b1000'}}, 'code': '=', 'nonce': '=', 'storage': {}}, '0x000000000000000000000000000000000000fac0

</details>
