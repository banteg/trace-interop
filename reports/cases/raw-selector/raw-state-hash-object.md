# Raw state hash object

`trace_rawTransaction` · raw-selector · [All reports](../../README.md)

**What this checks:** Return one complete JSON-RPC response; never wrap an error envelope as a successful result. Record which state and block environment an explicit third selector uses.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.10.1 · 7c15a1dd](../../clients/anvil_release.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/raw-selector/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/raw-selector/manifest.json) |
| [Anvil · 1.10.2-nightly · ebcdcce9](../../clients/anvil_development.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/raw-selector/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/raw-selector/manifest.json) |
| [Besu · 26.11.3 · 88978bb4](../../clients/besu_release.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/raw-selector/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/raw-selector/manifest.json) |
| [Besu · 26.12-develop · af034515](../../clients/besu_development.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/raw-selector/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/raw-selector/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../clients/erigon_release.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/raw-selector/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/raw-selector/manifest.json) |
| [Erigon · 3.10.0-dev · 6eb5bc7c](../../clients/erigon_development.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/raw-selector/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/raw-selector/manifest.json) |
| [Geth · 1.17.12-unstable · a136837b](../../clients/go-ethereum_trace.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/raw-selector/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/raw-selector/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/raw-selector/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/raw-selector/manifest.json) |
| [Nethermind · 2.4.0-preview · 167b641f](../../clients/nethermind_development.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/raw-selector/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/raw-selector/manifest.json) |
| [Nimbus · 0.4.5 · e2f4acfe](../../clients/nimbus-el_development.md) | RPC error `-32602` | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/raw-selector/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/raw-selector/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/raw-selector/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/raw-selector/manifest.json) |
| [Reth · 2.12.1 · 94cda3c9](../../clients/reth_development.md) | 1 call frames; nonempty output | ✅ Checked cases agree | [Response](../../../evidence/2026-12-10/eval/raw-selector/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/raw-selector/manifest.json) |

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

**Anvil · 1.10.2-nightly · ebcdcce9** (`anvil Version: 1.10.2-nightly+ebcdcce9`)

- [H12](../../decisions/H12.md): Record which state and block environment an explicit third selector uses. Selector block 0x19 as an EIP-1898 object: honored: the block 0x19 post-state in the block 0x19 environment.

**Anvil · 1.10.1 · 7c15a1dd** (`anvil Version: 1.10.1+7c15a1dd`)

- [H12](../../decisions/H12.md): Record which state and block environment an explicit third selector uses. Selector block 0x19 as an EIP-1898 object: honored: the block 0x19 post-state in the block 0x19 environment.

**Besu · 26.12-develop · af034515** (`besu/v26.12-develop-af03451/linux-x86_64/openjdk-java-25`)

- [H12](../../decisions/H12.md): Record which state and block environment an explicit third selector uses. Selector block 0x19 as an EIP-1898 object: rejected as invalid params (-32602: Invalid number of params).

**Besu · 26.11.3 · 88978bb4** (`besu/v26.11.3/linux-x86_64/openjdk-java-25`)

- [H12](../../decisions/H12.md): Record which state and block environment an explicit third selector uses. Selector block 0x19 as an EIP-1898 object: rejected as invalid params (-32602: Invalid number of params).

**Erigon · 3.10.0-dev · 6eb5bc7c** (`3.10.0-dev-6eb5bc7c`)

- [H12](../../decisions/H12.md): Record which state and block environment an explicit third selector uses. Selector block 0x19 as an EIP-1898 object: rejected as invalid params (-32602: too many arguments, want at most 2).

**Erigon · 3.8.3 · 0c8ba465** (`3.8.3-0c8ba465`)

- [H12](../../decisions/H12.md): Record which state and block environment an explicit third selector uses. Selector block 0x19 as an EIP-1898 object: rejected as invalid params (-32602: too many arguments, want at most 2).

**Geth · 1.17.12-unstable · a136837b** (`Geth/v1.17.12-unstable-a136837b-2026-12-10/linux-amd64/go1.26.1`)

- [H12](../../decisions/H12.md): Record which state and block environment an explicit third selector uses. Selector block 0x19 as an EIP-1898 object: rejected as invalid params (-32602: too many arguments, want at most 2).

**Nethermind · 2.4.0-preview · 167b641f** (`2.4.0-preview+167b641f`)

- [H12](../../decisions/H12.md): Record which state and block environment an explicit third selector uses. Selector block 0x19 as an EIP-1898 object: rejected as invalid params (-32602: too many arguments, want at most 2).

**Nethermind · 2.3.0 · 8b187c8c** (`2.3.0+8b187c8c`)

- [H12](../../decisions/H12.md): Record which state and block environment an explicit third selector uses. Selector block 0x19 as an EIP-1898 object: rejected as invalid params (-32602: too many arguments, want at most 2).

**Nimbus · 0.4.5 · e2f4acfe** (`Nimbus/v0.4.5-e2f4acfe/linux-amd64/Nim-2.2.14`)

- [H12](../../decisions/H12.md): Record which state and block environment an explicit third selector uses. Selector block 0x19 as an EIP-1898 object: rejected as invalid params (-32602: `trace_rawTransaction` raised an exception).

**Reth · 2.12.1 · 94cda3c9** (`Reth Version: 2.12.1+94cda3c9`)

- [H12](../../decisions/H12.md): Record which state and block environment an explicit third selector uses. Selector block 0x19 as an EIP-1898 object: honored: the block 0x19 post-state in the block 0x19 environment.

**Reth · 2.12.1 · 749867fe** (`Reth Version: 2.12.1+749867fe`)

- [H12](../../decisions/H12.md): Record which state and block environment an explicit third selector uses. Selector block 0x19 as an EIP-1898 object: honored: the block 0x19 post-state in the block 0x19 environment.

</details>
