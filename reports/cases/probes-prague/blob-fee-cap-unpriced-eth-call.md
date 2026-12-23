# Blob fee cap unpriced eth call

`eth_call` · probes-prague · [All reports](../../README.md)

**What this checks:** A positive maxFeePerBlobGas on a call without execution fee fields keeps the selected block's BLOBBASEFEE.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.11.0 · a8548715](../../clients/anvil_release.md) | `0xab5f25204fcd3dd3bdd4739b52bdeb75e30ed223` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-23/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-prague/manifest.json) |
| [Anvil · 1.11.0-nightly · e0d6316a](../../clients/anvil_development.md) | `0xab5f25204fcd3dd3bdd4739b52bdeb75e30ed223` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-23/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-prague/manifest.json) |
| [Besu · 26.12.1 · fd5c6b04](../../clients/besu_release.md) | `0xab5f25204fcd3dd3bdd4739b52bdeb75e30ed223` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-23/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-prague/manifest.json) |
| [Besu · 26.12-develop · 7c0b3058](../../clients/besu_development.md) | `0xab5f25204fcd3dd3bdd4739b52bdeb75e30ed223` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-23/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-prague/manifest.json) |
| [Erigon · 3.9.0 · f18cfaa3](../../clients/erigon_release.md) | `0xab5f25204fcd3dd3bdd4739b52bdeb75e30ed223` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-23/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-prague/manifest.json) |
| [Erigon · 3.10.0-dev · 06e6448f](../../clients/erigon_development.md) | `0xab5f25204fcd3dd3bdd4739b52bdeb75e30ed223` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-23/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-prague/manifest.json) |
| [Geth · 1.17.12-stable · d3ba1c85](../../clients/go-ethereum_release.md) | `0xab5f25204fcd3dd3bdd4739b52bdeb75e30ed223` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-23/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-prague/manifest.json) |
| [Geth · 1.17.13-unstable · 9c1288ed](../../clients/go-ethereum_trace.md) | `0xab5f25204fcd3dd3bdd4739b52bdeb75e30ed223` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-23/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-prague/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | `0xab5f25204fcd3dd3bdd4739b52bdeb75e30ed223` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-23/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-prague/manifest.json) |
| [Nethermind · 2.4.0-preview · e891d126](../../clients/nethermind_development.md) | `0xab5f25204fcd3dd3bdd4739b52bdeb75e30ed223` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-23/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-prague/manifest.json) |
| [Nimbus · 0.4.5 · 0ccd0218](../../clients/nimbus-el_development.md) | `0xab5f25204fcd3dd3bdd4739b52bdeb75e30ed223` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-23/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-prague/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | `0xab5f25204fcd3dd3bdd4739b52bdeb75e30ed223` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-23/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-prague/manifest.json) |
| [Reth · 2.12.1 · 9932dde7](../../clients/reth_development.md) | `0xab5f25204fcd3dd3bdd4739b52bdeb75e30ed223` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-23/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-23/eval/probes-prague/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "id": 1,
  "jsonrpc": "2.0",
  "method": "eth_call",
  "params": [
    {
      "blobVersionedHashes": [
        "0x015a4cab4911426699ed34483de6640cf55a568afc5c5edffdcbd8bcd4452f68"
      ],
      "data": "0x00000000000000000000000000000000000000000000000000000000000000004a60005260206000f3",
      "from": "0x7e5f4552091a69125d5dfcb7b8c2659029395bdf",
      "gas": "0x493e0",
      "maxFeePerBlobGas": "0x1",
      "to": "0x4e59b44847b379578588920ca78fbf26c0b4956c"
    },
    "latest"
  ]
}
```

**Anvil · 1.11.0-nightly · e0d6316a** (`anvil Version: 1.11.0-nightly+e0d6316a`)

- [H15](../../decisions/H15.md): A positive maxFeePerBlobGas on a call without execution fee fields keeps the selected block's BLOBBASEFEE. eth_call parity control for blob-fee-cap-unpriced. Observed: Expected [None]; got ['0xab5f25204fcd3dd3bdd4739b52bdeb75e30ed223']

**Anvil · 1.11.0 · a8548715** (`anvil Version: 1.11.0+a8548715`)

- [H15](../../decisions/H15.md): A positive maxFeePerBlobGas on a call without execution fee fields keeps the selected block's BLOBBASEFEE. eth_call parity control for blob-fee-cap-unpriced. Observed: Expected [None]; got ['0xab5f25204fcd3dd3bdd4739b52bdeb75e30ed223']

**Besu · 26.12-develop · 7c0b3058** (`besu/v26.12-develop-7c0b305/linux-x86_64/openjdk-java-25`)

- [H15](../../decisions/H15.md): A positive maxFeePerBlobGas on a call without execution fee fields keeps the selected block's BLOBBASEFEE. eth_call parity control for blob-fee-cap-unpriced. Observed: Expected [None]; got ['0xab5f25204fcd3dd3bdd4739b52bdeb75e30ed223']

**Besu · 26.12.1 · fd5c6b04** (`besu/v26.12.1/linux-x86_64/openjdk-java-25`)

- [H15](../../decisions/H15.md): A positive maxFeePerBlobGas on a call without execution fee fields keeps the selected block's BLOBBASEFEE. eth_call parity control for blob-fee-cap-unpriced. Observed: Expected [None]; got ['0xab5f25204fcd3dd3bdd4739b52bdeb75e30ed223']

**Erigon · 3.10.0-dev · 06e6448f** (`3.10.0-dev-06e6448f`)

- [H15](../../decisions/H15.md): A positive maxFeePerBlobGas on a call without execution fee fields keeps the selected block's BLOBBASEFEE. eth_call parity control for blob-fee-cap-unpriced. Observed: Expected [None]; got ['0xab5f25204fcd3dd3bdd4739b52bdeb75e30ed223']

**Erigon · 3.9.0 · f18cfaa3** (`3.9.0-f18cfaa3`)

- [H15](../../decisions/H15.md): A positive maxFeePerBlobGas on a call without execution fee fields keeps the selected block's BLOBBASEFEE. eth_call parity control for blob-fee-cap-unpriced. Observed: Expected [None]; got ['0xab5f25204fcd3dd3bdd4739b52bdeb75e30ed223']

**Geth · 1.17.12-stable · d3ba1c85** (`Geth/v1.17.12-stable-d3ba1c85/linux-amd64/go1.27.5`)

- [H15](../../decisions/H15.md): A positive maxFeePerBlobGas on a call without execution fee fields keeps the selected block's BLOBBASEFEE. eth_call parity control for blob-fee-cap-unpriced. Observed: Expected [None]; got ['0xab5f25204fcd3dd3bdd4739b52bdeb75e30ed223']

**Geth · 1.17.13-unstable · 9c1288ed** (`Geth/v1.17.13-unstable-9c1288ed-2026-12-23/linux-amd64/go1.26.1`)

- [H15](../../decisions/H15.md): A positive maxFeePerBlobGas on a call without execution fee fields keeps the selected block's BLOBBASEFEE. eth_call parity control for blob-fee-cap-unpriced. Observed: Expected [None]; got ['0xab5f25204fcd3dd3bdd4739b52bdeb75e30ed223']

**Nethermind · 2.4.0-preview · e891d126** (`2.4.0-preview+e891d126`)

- [H15](../../decisions/H15.md): A positive maxFeePerBlobGas on a call without execution fee fields keeps the selected block's BLOBBASEFEE. eth_call parity control for blob-fee-cap-unpriced. Observed: Expected [None]; got ['0xab5f25204fcd3dd3bdd4739b52bdeb75e30ed223']

**Nethermind · 2.3.0 · 8b187c8c** (`2.3.0+8b187c8c`)

- [H15](../../decisions/H15.md): A positive maxFeePerBlobGas on a call without execution fee fields keeps the selected block's BLOBBASEFEE. eth_call parity control for blob-fee-cap-unpriced. Observed: Expected [None]; got ['0xab5f25204fcd3dd3bdd4739b52bdeb75e30ed223']

**Nimbus · 0.4.5 · 0ccd0218** (`Nimbus/v0.4.5-0ccd0218/linux-amd64/Nim-2.4.4`)

- [H15](../../decisions/H15.md): A positive maxFeePerBlobGas on a call without execution fee fields keeps the selected block's BLOBBASEFEE. eth_call parity control for blob-fee-cap-unpriced. Observed: Expected [None]; got ['0xab5f25204fcd3dd3bdd4739b52bdeb75e30ed223']

**Reth · 2.12.1 · 9932dde7** (`Reth Version: 2.12.1+9932dde7`)

- [H15](../../decisions/H15.md): A positive maxFeePerBlobGas on a call without execution fee fields keeps the selected block's BLOBBASEFEE. eth_call parity control for blob-fee-cap-unpriced. Observed: Expected [None]; got ['0xab5f25204fcd3dd3bdd4739b52bdeb75e30ed223']

**Reth · 2.12.1 · 749867fe** (`Reth Version: 2.12.1+749867fe`)

- [H15](../../decisions/H15.md): A positive maxFeePerBlobGas on a call without execution fee fields keeps the selected block's BLOBBASEFEE. eth_call parity control for blob-fee-cap-unpriced. Observed: Expected [None]; got ['0xab5f25204fcd3dd3bdd4739b52bdeb75e30ed223']

</details>
