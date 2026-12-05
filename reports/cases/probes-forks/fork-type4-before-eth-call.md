# Fork type4 before eth call

`eth_call` · probes-forks · [All reports](../../README.md)

**What this checks:** An explicit type 4 with no authorization fields runs at block 59, before Prague (block 60): type is not a feature.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.11.3 · 88978bb4](../../clients/besu_release.md) | `0x` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-05/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/probes-forks/manifest.json) |
| [Besu · 26.12-develop · affbd0b3](../../clients/besu_development.md) | `0x` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-05/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/probes-forks/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../clients/erigon_release.md) | `0x` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-05/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/probes-forks/manifest.json) |
| [Erigon · 3.10.0-dev · b7164237](../../clients/erigon_development.md) | `0x` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-05/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/probes-forks/manifest.json) |
| [Geth · 1.17.12-unstable · 91bc0a94](../../clients/go-ethereum_trace.md) | `0x` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-05/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/probes-forks/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | `0x` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-05/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/probes-forks/manifest.json) |
| [Nethermind · 2.4.0-preview · 7f868247](../../clients/nethermind_development.md) | `0x` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-05/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/probes-forks/manifest.json) |
| [Reth · 2.11.0 · b9abbcc1](../../clients/reth_release.md) | `0x` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-05/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/probes-forks/manifest.json) |
| [Reth · 2.11.0 · e8dbfd2f](../../clients/reth_development.md) | `0x` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-05/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/probes-forks/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "eth_call",
  "params": [
    {
      "data": "0x",
      "from": "0x7435ed30a8b4aeb0877cef0c6e8cffe834eb865f",
      "gas": "0x186a0",
      "to": "0x00000000000000000000000000000000000000ee",
      "type": "0x4"
    },
    "0x3b"
  ]
}
```

**Besu · 26.12-develop · affbd0b3** (`besu/v26.12-develop-affbd0b/linux-x86_64/openjdk-java-25`)

- [H14](../../decisions/H14.md): An explicit type 4 with no authorization fields runs at block 59, before Prague (block 60): type is not a feature. eth_call parity control for fork-type4-before. Observed: Expected ['0x']; got ['0x']

**Besu · 26.11.3 · 88978bb4** (`besu/v26.11.3/linux-x86_64/openjdk-java-25`)

- [H14](../../decisions/H14.md): An explicit type 4 with no authorization fields runs at block 59, before Prague (block 60): type is not a feature. eth_call parity control for fork-type4-before. Observed: Expected ['0x']; got ['0x']

**Erigon · 3.10.0-dev · b7164237** (`3.10.0-dev-b7164237`)

- [H14](../../decisions/H14.md): An explicit type 4 with no authorization fields runs at block 59, before Prague (block 60): type is not a feature. eth_call parity control for fork-type4-before. Observed: Expected ['0x']; got ['0x']

**Erigon · 3.8.3 · 0c8ba465** (`3.8.3-0c8ba465`)

- [H14](../../decisions/H14.md): An explicit type 4 with no authorization fields runs at block 59, before Prague (block 60): type is not a feature. eth_call parity control for fork-type4-before. Observed: Expected ['0x']; got ['0x']

**Geth · 1.17.12-unstable · 91bc0a94** (`Geth/v1.17.12-unstable-91bc0a94-2026-12-04/linux-amd64/go1.26.1`)

- [H14](../../decisions/H14.md): An explicit type 4 with no authorization fields runs at block 59, before Prague (block 60): type is not a feature. eth_call parity control for fork-type4-before. Observed: Expected ['0x']; got ['0x']

**Nethermind · 2.4.0-preview · 7f868247** (`2.4.0-preview+7f868247`)

- [H14](../../decisions/H14.md): An explicit type 4 with no authorization fields runs at block 59, before Prague (block 60): type is not a feature. eth_call parity control for fork-type4-before. Observed: Expected ['0x']; got ['0x']

**Nethermind · 2.3.0 · 8b187c8c** (`2.3.0+8b187c8c`)

- [H14](../../decisions/H14.md): An explicit type 4 with no authorization fields runs at block 59, before Prague (block 60): type is not a feature. eth_call parity control for fork-type4-before. Observed: Expected ['0x']; got ['0x']

**Reth · 2.11.0 · e8dbfd2f** (`Reth Version: 2.11.0+e8dbfd2f`)

- [H14](../../decisions/H14.md): An explicit type 4 with no authorization fields runs at block 59, before Prague (block 60): type is not a feature. eth_call parity control for fork-type4-before. Observed: Expected ['0x']; got ['0x']

**Reth · 2.11.0 · b9abbcc1** (`Reth Version: 2.11.0+b9abbcc1`)

- [H14](../../decisions/H14.md): An explicit type 4 with no authorization fields runs at block 59, before Prague (block 60): type is not a feature. eth_call parity control for fork-type4-before. Observed: Expected ['0x']; got ['0x']

</details>
