# Blob fee cap unpriced eth call

`eth_call` · probes-prague · [All reports](../../README.md)

**What this checks:** A positive maxFeePerBlobGas on a call without execution fee fields keeps the selected block's BLOBBASEFEE.

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.10.1 · 7c15a1dd](../../clients/anvil_release.md) | `0xab5f25204fcd3dd3bdd4739b52bdeb75e30ed223` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-05/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/probes-prague/manifest.json) |
| [Anvil · 1.10.2-nightly · ff1ee578](../../clients/anvil_development.md) | `0xab5f25204fcd3dd3bdd4739b52bdeb75e30ed223` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-05/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/probes-prague/manifest.json) |
| [Besu · 26.11.3 · 88978bb4](../../clients/besu_release.md) | `0xab5f25204fcd3dd3bdd4739b52bdeb75e30ed223` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-05/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/probes-prague/manifest.json) |
| [Besu · 26.12-develop · affbd0b3](../../clients/besu_development.md) | `0xab5f25204fcd3dd3bdd4739b52bdeb75e30ed223` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-05/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/probes-prague/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../clients/erigon_release.md) | `0xab5f25204fcd3dd3bdd4739b52bdeb75e30ed223` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-05/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/probes-prague/manifest.json) |
| [Erigon · 3.10.0-dev · b7164237](../../clients/erigon_development.md) | `0xab5f25204fcd3dd3bdd4739b52bdeb75e30ed223` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-05/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/probes-prague/manifest.json) |
| [Geth · 1.17.12-unstable · 91bc0a94](../../clients/go-ethereum_trace.md) | `0xab5f25204fcd3dd3bdd4739b52bdeb75e30ed223` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-05/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/probes-prague/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | `0xab5f25204fcd3dd3bdd4739b52bdeb75e30ed223` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-05/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/probes-prague/manifest.json) |
| [Nethermind · 2.4.0-preview · 7f868247](../../clients/nethermind_development.md) | `0xab5f25204fcd3dd3bdd4739b52bdeb75e30ed223` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-05/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/probes-prague/manifest.json) |
| [Reth · 2.11.0 · b9abbcc1](../../clients/reth_release.md) | `0xab5f25204fcd3dd3bdd4739b52bdeb75e30ed223` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-05/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/probes-prague/manifest.json) |
| [Reth · 2.11.0 · e8dbfd2f](../../clients/reth_development.md) | `0xab5f25204fcd3dd3bdd4739b52bdeb75e30ed223` | 🔎 Control / not applicable | [Response](../../../evidence/2026-12-05/eval/probes-prague/observations.json.gz) · [Build/run](../../../evidence/2026-12-05/eval/probes-prague/manifest.json) |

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

**Anvil · 1.10.2-nightly · ff1ee578** (`anvil Version: 1.10.2-nightly+ff1ee578`)

- [H15](../../decisions/H15.md): A positive maxFeePerBlobGas on a call without execution fee fields keeps the selected block's BLOBBASEFEE. eth_call parity control for blob-fee-cap-unpriced. Observed: Expected [None]; got ['0xab5f25204fcd3dd3bdd4739b52bdeb75e30ed223']

**Anvil · 1.10.1 · 7c15a1dd** (`anvil Version: 1.10.1+7c15a1dd`)

- [H15](../../decisions/H15.md): A positive maxFeePerBlobGas on a call without execution fee fields keeps the selected block's BLOBBASEFEE. eth_call parity control for blob-fee-cap-unpriced. Observed: Expected [None]; got ['0xab5f25204fcd3dd3bdd4739b52bdeb75e30ed223']

**Besu · 26.12-develop · affbd0b3** (`besu/v26.12-develop-affbd0b/linux-x86_64/openjdk-java-25`)

- [H15](../../decisions/H15.md): A positive maxFeePerBlobGas on a call without execution fee fields keeps the selected block's BLOBBASEFEE. eth_call parity control for blob-fee-cap-unpriced. Observed: Expected [None]; got ['0xab5f25204fcd3dd3bdd4739b52bdeb75e30ed223']

**Besu · 26.11.3 · 88978bb4** (`besu/v26.11.3/linux-x86_64/openjdk-java-25`)

- [H15](../../decisions/H15.md): A positive maxFeePerBlobGas on a call without execution fee fields keeps the selected block's BLOBBASEFEE. eth_call parity control for blob-fee-cap-unpriced. Observed: Expected [None]; got ['0xab5f25204fcd3dd3bdd4739b52bdeb75e30ed223']

**Erigon · 3.10.0-dev · b7164237** (`3.10.0-dev-b7164237`)

- [H15](../../decisions/H15.md): A positive maxFeePerBlobGas on a call without execution fee fields keeps the selected block's BLOBBASEFEE. eth_call parity control for blob-fee-cap-unpriced. Observed: Expected [None]; got ['0xab5f25204fcd3dd3bdd4739b52bdeb75e30ed223']

**Erigon · 3.8.3 · 0c8ba465** (`3.8.3-0c8ba465`)

- [H15](../../decisions/H15.md): A positive maxFeePerBlobGas on a call without execution fee fields keeps the selected block's BLOBBASEFEE. eth_call parity control for blob-fee-cap-unpriced. Observed: Expected [None]; got ['0xab5f25204fcd3dd3bdd4739b52bdeb75e30ed223']

**Geth · 1.17.12-unstable · 91bc0a94** (`Geth/v1.17.12-unstable-91bc0a94-2026-12-04/linux-amd64/go1.26.1`)

- [H15](../../decisions/H15.md): A positive maxFeePerBlobGas on a call without execution fee fields keeps the selected block's BLOBBASEFEE. eth_call parity control for blob-fee-cap-unpriced. Observed: Expected [None]; got ['0xab5f25204fcd3dd3bdd4739b52bdeb75e30ed223']

**Nethermind · 2.4.0-preview · 7f868247** (`2.4.0-preview+7f868247`)

- [H15](../../decisions/H15.md): A positive maxFeePerBlobGas on a call without execution fee fields keeps the selected block's BLOBBASEFEE. eth_call parity control for blob-fee-cap-unpriced. Observed: Expected [None]; got ['0xab5f25204fcd3dd3bdd4739b52bdeb75e30ed223']

**Nethermind · 2.3.0 · 8b187c8c** (`2.3.0+8b187c8c`)

- [H15](../../decisions/H15.md): A positive maxFeePerBlobGas on a call without execution fee fields keeps the selected block's BLOBBASEFEE. eth_call parity control for blob-fee-cap-unpriced. Observed: Expected [None]; got ['0xab5f25204fcd3dd3bdd4739b52bdeb75e30ed223']

**Reth · 2.11.0 · e8dbfd2f** (`Reth Version: 2.11.0+e8dbfd2f`)

- [H15](../../decisions/H15.md): A positive maxFeePerBlobGas on a call without execution fee fields keeps the selected block's BLOBBASEFEE. eth_call parity control for blob-fee-cap-unpriced. Observed: Expected [None]; got ['0xab5f25204fcd3dd3bdd4739b52bdeb75e30ed223']

**Reth · 2.11.0 · b9abbcc1** (`Reth Version: 2.11.0+b9abbcc1`)

- [H15](../../decisions/H15.md): A positive maxFeePerBlobGas on a call without execution fee fields keeps the selected block's BLOBBASEFEE. eth_call parity control for blob-fee-cap-unpriced. Observed: Expected [None]; got ['0xab5f25204fcd3dd3bdd4739b52bdeb75e30ed223']

</details>
