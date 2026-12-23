# Response large

`trace_call` · rpc-limits · [All reports](../../README.md)

**What this checks:** A failure found after output exists is one complete JSON-RPC error with no partial result, or an aborted transport. Unrequested trace is an empty array. Unrequested stateDiff is null. Output remains a byte string under every trace selection. Every operation names its op and has only the specified members; stack words and storage operands use minimal hex quantities at every depth. A complete CODECOPY delta contains all bytes at the requested destination. An enforced response limit requires an explicit error or an abort after output begins. A successful CODECOPY trace includes all three pushes, the copy and the final STOP. At every VM depth, every pc lies inside the code, PUSH matches bytecode, each step deducts its cost and a call or creation also receives its child leftover or, entering no frame, includes the gas it forwarded, subtraces appear only on calls and creations, MLOAD mem is its loaded word, call mem is the output window or the copied return data, and RETURN/REVERT report no mem. Root VM bytecode equals the creation input. Inspect a completed VM trace.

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
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | RPC error `-32008` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/rpc-limits/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/rpc-limits/manifest.json) |
| [Reth · 2.12.1 · 9932dde7](../../clients/reth_development.md) | RPC error `-32008` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/rpc-limits/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/rpc-limits/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "trace_call",
  "params": [
    {
      "data": "0x62081000604060003900",
      "gas": "0x1e8480"
    },
    [
      "vmTrace"
    ],
    "latest"
  ]
}
```

**Anvil · 1.11.0-nightly · e0d6316a** (`anvil Version: 1.11.0-nightly+e0d6316a`)

- [H25](../../decisions/H25.md): A failure found after output exists is one complete JSON-RPC error with no partial result, or an aborted transport. Completed the bundle, so no failure occurred after output existed.

**Anvil · 1.11.0 · a8548715** (`anvil Version: 1.11.0+a8548715`)

- [H25](../../decisions/H25.md): A failure found after output exists is one complete JSON-RPC error with no partial result, or an aborted transport. Completed the bundle, so no failure occurred after output existed.

**Besu · 26.12-develop · 7c0b3058** (`besu/v26.12-develop-7c0b305/linux-x86_64/openjdk-java-25`)

- [H25](../../decisions/H25.md): A failure found after output exists is one complete JSON-RPC error with no partial result, or an aborted transport. Completed the bundle, so no failure occurred after output existed.
- [H21](../../decisions/H21.md): Every operation names its op and has only the specified members; stack words and storage operands use minimal hex quantities at every depth. First at root pc 0: members ['cost', 'ex', 'pc', 'sub'] (5 in total).
- Result shape at `vmTrace`: {'code': '0x62081000604060003900', 'ops': [{'cost': 3, 'ex': {'mem': None, 'push': ['0x81000'], 'store': None, 'used': 1946871}, 'pc': 0, 'sub': None}, {'cost': 3, 'ex': {'mem': None, 'push': ['0x40'], 'store': None, 'used': 1946868}, 'pc': 4, 'sub': None}, {'cost': 3, 'ex': {'mem': None, 'push': ['

**Besu · 26.12.1 · fd5c6b04** (`besu/v26.12.1/linux-x86_64/openjdk-java-25`)

- [H25](../../decisions/H25.md): A failure found after output exists is one complete JSON-RPC error with no partial result, or an aborted transport. Completed the bundle, so no failure occurred after output existed.
- [H21](../../decisions/H21.md): Every operation names its op and has only the specified members; stack words and storage operands use minimal hex quantities at every depth. First at root pc 0: members ['cost', 'ex', 'pc', 'sub'] (5 in total).
- Result shape at `vmTrace`: {'code': '0x62081000604060003900', 'ops': [{'cost': 3, 'ex': {'mem': None, 'push': ['0x81000'], 'store': None, 'used': 1946871}, 'pc': 0, 'sub': None}, {'cost': 3, 'ex': {'mem': None, 'push': ['0x40'], 'store': None, 'used': 1946868}, 'pc': 4, 'sub': None}, {'cost': 3, 'ex': {'mem': None, 'push': ['

**Erigon · 3.10.0-dev · 06e6448f** (`3.10.0-dev-06e6448f`)

- [H25](../../decisions/H25.md): A failure found after output exists is one complete JSON-RPC error with no partial result, or an aborted transport. Completed the bundle, so no failure occurred after output existed.

**Erigon · 3.9.0 · f18cfaa3** (`3.9.0-f18cfaa3`)

- [H25](../../decisions/H25.md): A failure found after output exists is one complete JSON-RPC error with no partial result, or an aborted transport. Completed the bundle, so no failure occurred after output existed.

**Geth · 1.17.12-stable · d3ba1c85** (`Geth/v1.17.12-stable-d3ba1c85/linux-amd64/go1.27.5`)

- [H25](../../decisions/H25.md): A failure found after output exists is one complete JSON-RPC error with no partial result, or an aborted transport. Completed the bundle, so no failure occurred after output existed.

**Geth · 1.17.13-unstable · 9c1288ed** (`Geth/v1.17.13-unstable-9c1288ed-2026-12-23/linux-amd64/go1.26.1`)

- [H25](../../decisions/H25.md): A failure found after output exists is one complete JSON-RPC error with no partial result, or an aborted transport. Completed the bundle, so no failure occurred after output existed.

**Nethermind · 2.4.0-preview · e891d126** (`2.4.0-preview+e891d126`)

- [H25](../../decisions/H25.md): A failure found after output exists is one complete JSON-RPC error with no partial result, or an aborted transport. Completed the bundle, so no failure occurred after output existed.

**Nethermind · 2.3.0 · 8b187c8c** (`2.3.0+8b187c8c`)

- [H25](../../decisions/H25.md): A failure found after output exists is one complete JSON-RPC error with no partial result, or an aborted transport. Completed the bundle, so no failure occurred after output existed.

**Nimbus · 0.4.5 · 0ccd0218** (`Nimbus/v0.4.5-0ccd0218/linux-amd64/Nim-2.4.4`)

- [H25](../../decisions/H25.md): A failure found after output exists is one complete JSON-RPC error with no partial result, or an aborted transport. Completed the bundle, so no failure occurred after output existed.
- [H20](../../decisions/H20.md): A successful CODECOPY trace includes all three pushes, the copy and the final STOP. Observed pcs [0, 4, 6, 8].

**Reth · 2.12.1 · 9932dde7** (`Reth Version: 2.12.1+9932dde7`)

- [H20](../../decisions/H20.md): Inspect a completed VM trace. The client rejected the large response, so there are no VM operations to inspect.

**Reth · 2.12.1 · 749867fe** (`Reth Version: 2.12.1+749867fe`)

- [H20](../../decisions/H20.md): Inspect a completed VM trace. The client rejected the large response, so there are no VM operations to inspect.

</details>
