# Raw state hash object

`trace_rawTransaction` · raw-selector · [All reports](../../README.md)

**What this checks:** Return one complete JSON-RPC response; never wrap an error envelope as a successful result. Record which state and block environment an explicit third selector uses.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.10.1 · 7c15a1dd](../../clients/anvil_release.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-06/coverage/raw-selector/observations.json.gz) · [Build/run](../../../evidence/2026-12-06/coverage/raw-selector/manifest.json) |
| [Anvil · 1.10.2-nightly · ff1ee578](../../clients/anvil_development.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-06/coverage/raw-selector/observations.json.gz) · [Build/run](../../../evidence/2026-12-06/coverage/raw-selector/manifest.json) |
| [Besu · 26.11.3 · 88978bb4](../../clients/besu_release.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-06/coverage/raw-selector/observations.json.gz) · [Build/run](../../../evidence/2026-12-06/coverage/raw-selector/manifest.json) |
| [Besu · 26.12-develop · affbd0b3](../../clients/besu_development.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-06/coverage/raw-selector/observations.json.gz) · [Build/run](../../../evidence/2026-12-06/coverage/raw-selector/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../clients/erigon_release.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-06/coverage/raw-selector/observations.json.gz) · [Build/run](../../../evidence/2026-12-06/coverage/raw-selector/manifest.json) |
| [Erigon · 3.10.0-dev · b7164237](../../clients/erigon_development.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-06/coverage/raw-selector/observations.json.gz) · [Build/run](../../../evidence/2026-12-06/coverage/raw-selector/manifest.json) |
| [Geth · 1.17.12-unstable · 91bc0a94](../../clients/go-ethereum_trace.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-06/coverage/raw-selector/observations.json.gz) · [Build/run](../../../evidence/2026-12-06/coverage/raw-selector/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-06/coverage/raw-selector/observations.json.gz) · [Build/run](../../../evidence/2026-12-06/coverage/raw-selector/manifest.json) |
| [Nethermind · 2.4.0-preview · 7f868247](../../clients/nethermind_development.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-06/coverage/raw-selector/observations.json.gz) · [Build/run](../../../evidence/2026-12-06/coverage/raw-selector/manifest.json) |
| [Reth · 2.11.0 · b9abbcc1](../../clients/reth_release.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-06/coverage/raw-selector/observations.json.gz) · [Build/run](../../../evidence/2026-12-06/coverage/raw-selector/manifest.json) |
| [Reth · 2.11.0 · e8dbfd2f](../../clients/reth_development.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-06/coverage/raw-selector/observations.json.gz) · [Build/run](../../../evidence/2026-12-06/coverage/raw-selector/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "trace_rawTransaction",
  "params": [
    "0xf87d80847735940083030d408080a643600052734a0f1452281bcec5bd90c3dce6162a5995bfe9df316020524860405260606000f38718e5bb3abd109fa0379dd8d06b2adb0b1c56d2112a5d9be3ce05b49d06ff57de79c26da3d879ea3da0020894ecc2d5844a5e7cd262bcb0190889f17d549a8b230cfa3e10f646e852cf",
    [
      "trace"
    ],
    {
      "blockHash": "0x55445029cff2a6e61d40e9bd8c5db22aeef3da108734b872b64aec7ffbf44733"
    }
  ]
}
```

**Anvil · 1.10.2-nightly · ff1ee578** (`anvil Version: 1.10.2-nightly+ff1ee578`)

- [H12](../../decisions/H12.md): Record which state and block environment an explicit third selector uses. Selector block 0x19 as an EIP-1898 object: honored: the block 0x19 post-state in the block 0x19 environment.

**Anvil · 1.10.1 · 7c15a1dd** (`anvil Version: 1.10.1+7c15a1dd`)

- [H12](../../decisions/H12.md): Record which state and block environment an explicit third selector uses. Selector block 0x19 as an EIP-1898 object: honored: the block 0x19 post-state in the block 0x19 environment.

**Besu · 26.12-develop · affbd0b3** (`besu/v26.12-develop-affbd0b/linux-x86_64/openjdk-java-25`)

- [H12](../../decisions/H12.md): Record which state and block environment an explicit third selector uses. Selector block 0x19 as an EIP-1898 object: rejected as invalid params (-32602: Invalid number of params).

**Besu · 26.11.3 · 88978bb4** (`besu/v26.11.3/linux-x86_64/openjdk-java-25`)

- [H12](../../decisions/H12.md): Record which state and block environment an explicit third selector uses. Selector block 0x19 as an EIP-1898 object: rejected as invalid params (-32602: Invalid number of params).

**Erigon · 3.10.0-dev · b7164237** (`3.10.0-dev-b7164237`)

- [H12](../../decisions/H12.md): Record which state and block environment an explicit third selector uses. Selector block 0x19 as an EIP-1898 object: rejected as invalid params (-32602: too many arguments, want at most 2).

**Erigon · 3.8.3 · 0c8ba465** (`3.8.3-0c8ba465`)

- [H12](../../decisions/H12.md): Record which state and block environment an explicit third selector uses. Selector block 0x19 as an EIP-1898 object: rejected as invalid params (-32602: too many arguments, want at most 2).

**Geth · 1.17.12-unstable · 91bc0a94** (`Geth/v1.17.12-unstable-91bc0a94-2026-12-04/linux-amd64/go1.26.1`)

- [H12](../../decisions/H12.md): Record which state and block environment an explicit third selector uses. Selector block 0x19 as an EIP-1898 object: rejected as invalid params (-32602: too many arguments, want at most 2).

**Nethermind · 2.4.0-preview · 7f868247** (`2.4.0-preview+7f868247`)

- [H12](../../decisions/H12.md): Record which state and block environment an explicit third selector uses. Selector block 0x19 as an EIP-1898 object: rejected as invalid params (-32602: too many arguments, want at most 2).

**Nethermind · 2.3.0 · 8b187c8c** (`2.3.0+8b187c8c`)

- [H12](../../decisions/H12.md): Record which state and block environment an explicit third selector uses. Selector block 0x19 as an EIP-1898 object: rejected as invalid params (-32602: too many arguments, want at most 2).

**Reth · 2.11.0 · e8dbfd2f** (`Reth Version: 2.11.0+e8dbfd2f`)

- [H12](../../decisions/H12.md): Record which state and block environment an explicit third selector uses. Selector block 0x19 as an EIP-1898 object: honored: the block 0x19 post-state in the block 0x19 environment.

**Reth · 2.11.0 · b9abbcc1** (`Reth Version: 2.11.0+b9abbcc1`)

- [H12](../../decisions/H12.md): Record which state and block environment an explicit third selector uses. Selector block 0x19 as an EIP-1898 object: honored: the block 0x19 post-state in the block 0x19 environment.

</details>
