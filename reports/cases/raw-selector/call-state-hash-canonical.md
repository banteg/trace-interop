# Call state hash canonical

`trace_call` · raw-selector · [All reports](../../README.md)

**What this checks:** Unrequested vmTrace is null. Unrequested stateDiff is null. Output remains a byte string under every trace selection. Every creation names its creationMethod; a successful one uses address, code and gasUsed. trace_call and trace_callMany accept a block number or a block hash, as a string or an EIP-1898 object: the call runs on the selected block’s post-state, in its environment.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.11.0 · a8548715](../../clients/anvil_release.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/raw-selector/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/raw-selector/manifest.json) |
| [Anvil · 1.11.0-nightly · e0d6316a](../../clients/anvil_development.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/raw-selector/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/raw-selector/manifest.json) |
| [Besu · 26.12.1 · fd5c6b04](../../clients/besu_release.md) | RPC error `-32602` | ⚠️ Differs | [Response](../../../evidence/2026-12-23/eval/raw-selector/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/raw-selector/manifest.json) |
| [Besu · 26.12-develop · 7c0b3058](../../clients/besu_development.md) | RPC error `-32602` | ⚠️ Differs | [Response](../../../evidence/2026-12-23/eval/raw-selector/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/raw-selector/manifest.json) |
| [Erigon · 3.9.0 · f18cfaa3](../../clients/erigon_release.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/raw-selector/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/raw-selector/manifest.json) |
| [Erigon · 3.10.0-dev · 06e6448f](../../clients/erigon_development.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/raw-selector/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/raw-selector/manifest.json) |
| [Geth · 1.17.12-stable · d3ba1c85](../../clients/go-ethereum_release.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/raw-selector/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/raw-selector/manifest.json) |
| [Geth · 1.17.13-unstable · 9c1288ed](../../clients/go-ethereum_trace.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/raw-selector/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/raw-selector/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/raw-selector/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/raw-selector/manifest.json) |
| [Nethermind · 2.4.0-preview · e891d126](../../clients/nethermind_development.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/raw-selector/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/raw-selector/manifest.json) |
| [Nimbus · 0.4.5 · 0ccd0218](../../clients/nimbus-el_development.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/raw-selector/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/raw-selector/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/raw-selector/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/raw-selector/manifest.json) |
| [Reth · 2.12.1 · 9932dde7](../../clients/reth_development.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-23/eval/raw-selector/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/raw-selector/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "trace_call",
  "params": [
    {
      "data": "0x43600052734a0f1452281bcec5bd90c3dce6162a5995bfe9df316020524860405260606000f3",
      "from": "0x84e75c28348fb86acea1a93a39426d7d60f4cc46",
      "gas": "0x30d40",
      "gasPrice": "0x77359400"
    },
    [
      "trace"
    ],
    {
      "blockHash": "0x55445029cff2a6e61d40e9bd8c5db22aeef3da108734b872b64aec7ffbf44733",
      "requireCanonical": true
    }
  ]
}
```

**Besu · 26.12-develop · 7c0b3058** (`besu/v26.12-develop-7c0b305/linux-x86_64/openjdk-java-25`)

- [H32](../../decisions/H32.md): trace_call and trace_callMany accept a block number or a block hash, as a string or an EIP-1898 object: the call runs on the selected block’s post-state, in its environment. Selector block 0x19 by hash with requireCanonical true: Expected an execution; rejected as invalid params (-32602: Invalid block param (block not found)).

**Besu · 26.12.1 · fd5c6b04** (`besu/v26.12.1/linux-x86_64/openjdk-java-25`)

- [H32](../../decisions/H32.md): trace_call and trace_callMany accept a block number or a block hash, as a string or an EIP-1898 object: the call runs on the selected block’s post-state, in its environment. Selector block 0x19 by hash with requireCanonical true: Expected an execution; rejected as invalid params (-32602: Invalid block param (block not found)).

</details>
