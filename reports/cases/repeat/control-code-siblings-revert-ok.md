# Control code siblings revert ok

`eth_getCode` · repeat · [All reports](../../README.md)

| Build | Returned | Compared with draft | Evidence |
| --- | --- | --- | --- |
| [Anvil · 1.10.1 · 7c15a1dd](../../clients/anvil_release.md) | `0x6020600060006000600061100361ea60f1506020600060006000600061100261ea60f15000` | ⚪ Not assessed | [Response](../../../evidence/2026-12-10/eval/repeat/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/repeat/manifest.json) |
| [Anvil · 1.10.2-nightly · ebcdcce9](../../clients/anvil_development.md) | `0x6020600060006000600061100361ea60f1506020600060006000600061100261ea60f15000` | ⚪ Not assessed | [Response](../../../evidence/2026-12-10/eval/repeat/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/repeat/manifest.json) |
| [Besu · 26.11.3 · 88978bb4](../../clients/besu_release.md) | `0x6020600060006000600061100361ea60f1506020600060006000600061100261ea60f15000` | ⚪ Not assessed | [Response](../../../evidence/2026-12-10/eval/repeat/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/repeat/manifest.json) |
| [Besu · 26.12-develop · af034515](../../clients/besu_development.md) | `0x6020600060006000600061100361ea60f1506020600060006000600061100261ea60f15000` | ⚪ Not assessed | [Response](../../../evidence/2026-12-10/eval/repeat/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/repeat/manifest.json) |
| [Erigon · 3.8.3 · 0c8ba465](../../clients/erigon_release.md) | `0x6020600060006000600061100361ea60f1506020600060006000600061100261ea60f15000` | ⚪ Not assessed | [Response](../../../evidence/2026-12-10/eval/repeat/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/repeat/manifest.json) |
| [Erigon · 3.10.0-dev · 6eb5bc7c](../../clients/erigon_development.md) | `0x6020600060006000600061100361ea60f1506020600060006000600061100261ea60f15000` | ⚪ Not assessed | [Response](../../../evidence/2026-12-10/eval/repeat/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/repeat/manifest.json) |
| [Geth · 1.17.12-unstable · a136837b](../../clients/go-ethereum_trace.md) | `0x6020600060006000600061100361ea60f1506020600060006000600061100261ea60f15000` | ⚪ Not assessed | [Response](../../../evidence/2026-12-10/eval/repeat/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/repeat/manifest.json) |
| [Nethermind · 2.3.0 · 8b187c8c](../../clients/nethermind_release.md) | `0x6020600060006000600061100361ea60f1506020600060006000600061100261ea60f15000` | ⚪ Not assessed | [Response](../../../evidence/2026-12-10/eval/repeat/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/repeat/manifest.json) |
| [Nethermind · 2.4.0-preview · 167b641f](../../clients/nethermind_development.md) | `0x6020600060006000600061100361ea60f1506020600060006000600061100261ea60f15000` | ⚪ Not assessed | [Response](../../../evidence/2026-12-10/eval/repeat/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/repeat/manifest.json) |
| [Nimbus · 0.4.5 · e2f4acfe](../../clients/nimbus-el_development.md) | `0x6020600060006000600061100361ea60f1506020600060006000600061100261ea60f15000` | ⚪ Not assessed | [Response](../../../evidence/2026-12-10/eval/repeat/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/repeat/manifest.json) |
| [Reth · 2.12.1 · 749867fe](../../clients/reth_release.md) | `0x6020600060006000600061100361ea60f1506020600060006000600061100261ea60f15000` | ⚪ Not assessed | [Response](../../../evidence/2026-12-10/eval/repeat/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/repeat/manifest.json) |
| [Reth · 2.12.1 · 94cda3c9](../../clients/reth_development.md) | `0x6020600060006000600061100361ea60f1506020600060006000600061100261ea60f15000` | ⚪ Not assessed | [Response](../../../evidence/2026-12-10/eval/repeat/observations.json.gz) · [Build/run](../../../evidence/2026-12-10/eval/repeat/manifest.json) |

<details><summary>Request and assertion details</summary>

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "eth_getCode",
  "params": [
    "0x0000000000000000000000000000000000001005",
    "0x30"
  ]
}
```

</details>
