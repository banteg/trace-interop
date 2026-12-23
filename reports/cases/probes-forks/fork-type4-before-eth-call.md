# Fork type4 before eth call

`eth_call` · probes-forks · [All reports](../../README.md)

**What this checks:** An explicit type 4 with no authorization fields runs at block 59, before Prague (block 60): type is not a feature.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Besu · 26.12.1 · fd5c6b04](../../clients/besu_release.md) | `0x` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |
| [Besu · 26.12-develop · 7c0b3058](../../clients/besu_development.md) | `0x` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |
| [Erigon · 3.9.0 · f18cfaa3](../../clients/erigon_release.md) | `0x` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |
| [Erigon · 3.10.0-dev · 06e6448f](../../clients/erigon_development.md) | `0x` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |
| [Geth · 1.17.12-stable · d3ba1c85](../../clients/go-ethereum_release.md) | `0x` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |
| [Geth · 1.17.13-unstable · 9c1288ed](../../clients/go-ethereum_trace.md) | `0x` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | `0x` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |
| [Nethermind · 2.4.0-preview · e891d126](../../clients/nethermind_development.md) | `0x` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |
| [Nimbus · 0.4.5 · 0ccd0218](../../clients/nimbus-el_development.md) | `0x` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | `0x` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |
| [Reth · 2.12.1 · 9932dde7](../../clients/reth_development.md) | `0x` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-23/eval/probes-forks/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-forks/manifest.json) |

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

**Besu · 26.12-develop · 7c0b3058** (`besu/v26.12-develop-7c0b305/linux-x86_64/openjdk-java-25`)

- [H14](../../decisions/H14.md): An explicit type 4 with no authorization fields runs at block 59, before Prague (block 60): type is not a feature. eth_call parity control for fork-type4-before. Observed: Expected ['0x']; got ['0x']

**Besu · 26.12.1 · fd5c6b04** (`besu/v26.12.1/linux-x86_64/openjdk-java-25`)

- [H14](../../decisions/H14.md): An explicit type 4 with no authorization fields runs at block 59, before Prague (block 60): type is not a feature. eth_call parity control for fork-type4-before. Observed: Expected ['0x']; got ['0x']

**Erigon · 3.10.0-dev · 06e6448f** (`3.10.0-dev-06e6448f`)

- [H14](../../decisions/H14.md): An explicit type 4 with no authorization fields runs at block 59, before Prague (block 60): type is not a feature. eth_call parity control for fork-type4-before. Observed: Expected ['0x']; got ['0x']

**Erigon · 3.9.0 · f18cfaa3** (`3.9.0-f18cfaa3`)

- [H14](../../decisions/H14.md): An explicit type 4 with no authorization fields runs at block 59, before Prague (block 60): type is not a feature. eth_call parity control for fork-type4-before. Observed: Expected ['0x']; got ['0x']

**Geth · 1.17.12-stable · d3ba1c85** (`Geth/v1.17.12-stable-d3ba1c85/linux-amd64/go1.27.5`)

- [H14](../../decisions/H14.md): An explicit type 4 with no authorization fields runs at block 59, before Prague (block 60): type is not a feature. eth_call parity control for fork-type4-before. Observed: Expected ['0x']; got ['0x']

**Geth · 1.17.13-unstable · 9c1288ed** (`Geth/v1.17.13-unstable-9c1288ed-2026-12-23/linux-amd64/go1.26.1`)

- [H14](../../decisions/H14.md): An explicit type 4 with no authorization fields runs at block 59, before Prague (block 60): type is not a feature. eth_call parity control for fork-type4-before. Observed: Expected ['0x']; got ['0x']

**Nethermind · 2.4.0-preview · e891d126** (`2.4.0-preview+e891d126`)

- [H14](../../decisions/H14.md): An explicit type 4 with no authorization fields runs at block 59, before Prague (block 60): type is not a feature. eth_call parity control for fork-type4-before. Observed: Expected ['0x']; got ['0x']

**Nethermind · 2.3.0 · 8b187c8c** (`2.3.0+8b187c8c`)

- [H14](../../decisions/H14.md): An explicit type 4 with no authorization fields runs at block 59, before Prague (block 60): type is not a feature. eth_call parity control for fork-type4-before. Observed: Expected ['0x']; got ['0x']

**Nimbus · 0.4.5 · 0ccd0218** (`Nimbus/v0.4.5-0ccd0218/linux-amd64/Nim-2.4.4`)

- [H14](../../decisions/H14.md): An explicit type 4 with no authorization fields runs at block 59, before Prague (block 60): type is not a feature. eth_call parity control for fork-type4-before. Observed: Expected ['0x']; got ['0x']

**Reth · 2.12.1 · 9932dde7** (`Reth Version: 2.12.1+9932dde7`)

- [H14](../../decisions/H14.md): An explicit type 4 with no authorization fields runs at block 59, before Prague (block 60): type is not a feature. eth_call parity control for fork-type4-before. Observed: Expected ['0x']; got ['0x']

**Reth · 2.12.1 · 749867fe** (`Reth Version: 2.12.1+749867fe`)

- [H14](../../decisions/H14.md): An explicit type 4 with no authorization fields runs at block 59, before Prague (block 60): type is not a feature. eth_call parity control for fork-type4-before. Observed: Expected ['0x']; got ['0x']

</details>
