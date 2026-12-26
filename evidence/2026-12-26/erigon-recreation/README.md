# Storage after SELFDESTRUCT and CREATE2 · December 26, 2026

Erigon 3.8.3 and 3.9.0 read an old storage value when replaying a pre-Cancun block with `stateDiff`. **The last transaction's receipt records 43,156 gas. Its replayed balance changes account for 23,256 gas.** The missing 19,900 gas affects both the sender debit and the fee recipient credit. The receipt and the imported block are correct.

This is a six-transaction reproduction of [Erigon #28263](https://github.com/erigontech/erigon/issues/28263) on a synthetic chain. [Erigon #28467](https://github.com/erigontech/erigon/pull/28467) targets the 3.9 branch. The test compares published images, including the earlier 3.8 release. It does not test the PR or either release branch tip.

## What each build returned

The pairs show the old value of slot zero returned by transactions 3 and 6, numbered from one. Each fresh contract should return **0, 0**. The results were identical for `["stateDiff"]` and `["trace", "stateDiff"]`.

| [Pinned build](clients.lock.json) | Block replay | Call bundle | Last transaction's gas from the sender debit |
| --- | --- | --- | ---: |
| Erigon 3.8.3 · `0c8ba465` | 0, 7 | 7, 7 | 23,256 |
| Erigon 3.9.0 · `f18cfaa3` | 0, 7 | 7, 7 | 23,256 |
| Erigon development · `06e6448f` | 0, 0 | 0, 0 | 43,156 |
| Geth 1.17.12 · `d3ba1c85` | 0, 0 | 0, 0 | 43,156 |

All four builds return 0, 0 with `["trace"]` alone in both `trace_replayBlockTransactions` and `trace_callMany`. Individual `trace_replayTransaction` calls with trace and state diff also return zero, report both storage changes and match the receipts. Both Hive runs produced the same 104 parsed replies. The [retained run](replay/summary.json) passed setup on all four builds. This check is separate from the [December 23 matrix](../../../reports/README.md).

## Why the two writes matter

[Block 2](chain/block.json) runs under Shanghai rules, before Cancun changes SELFDESTRUCT. Slot zero starts at 7. The block runs the same sequence twice.

1. Destroy the contract with an empty call.
2. Have the factory deploy the same runtime at the same address with CREATE2. Both creation calls return the expected address.
3. Read slot zero, store 7 and return the value read. A standalone call against the parent returns 7. After re-creation the slot must start at zero.

The read warms the slot. A new write costs 20,000 gas, while writing 7 over an existing 7 costs 100. The stale read also makes the storage change disappear from the diff. In block replay, testing only the first write would miss the bug. The bundle uses the same six calls against block 1 without fees.

[Requests and inputs](replay/manifest.json) · [Wire replies](replay/observations.json.gz) · [Regression checks](../../../tests/test_erigon_recreation.py)

## Reproduction

On Linux amd64 with Docker, Go and uv, use a clean [tracker checkout](https://github.com/banteg/trace-interop/tree/84b32db500014ef429abe54126079e4cfbe58727) and a scratch copy of this directory outside the checkout. The driver uses the tracker's Hive adapter and checks the four image IDs. From the checkout, set `PROBE` to the absolute path of the scratch copy and choose an unused output path.

```sh
uv run --locked python "$PROBE/capture.py" "$PROBE/new-run"
```

The frozen [chain](chain/chain.rlp) is sufficient for replay. To regenerate it, use Go 1.27.5 and the [Hive module](https://github.com/ethereum/hive/tree/43ea47bef5761351e3da7b726050ea80ab362c52) at the recorded revision. From the scratch copy, set `HIVE` to that checkout and run

```sh
cd chain
cp "$HIVE/go.mod" "$HIVE/go.sum" .
go run generate.go
sha256sum chain.rlp
```

The expected SHA-256 is `bcca5d1c9e944ffc6fe0f9bd0adb1188d46ce89ae4c43c2ff07215bc08004a58`. The [generator](chain/generate.go) uses the public fixture account from [mined probes](../../../fixtures/chains/mined-probes/genesis.json).
