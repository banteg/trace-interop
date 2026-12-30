# Nimbus master on December 30

[Master b9afdb60](clients.lock.json) includes both [#5437](https://github.com/status-im/nimbus-eth1/pull/5437) and [#5439](https://github.com/status-im/nimbus-eth1/pull/5439). The [v26.12.0 tag](https://github.com/status-im/nimbus-eth1/compare/v26.12.0...b9afdb60a9de21777a30186ac3cde942f88afbc2) predates both merges. At capture time [v0.4.5](https://github.com/status-im/nimbus-eth1/releases/tag/v0.4.5) remained the latest published GitHub release. The [chart](../../../reports/clients/nimbus.md) measures the December 23 build.

## Genesis

On the [proof-of-work fixture](probes-forks/summary.json), block zero has no miner. Master now returns empty lists for `trace_block("0x0")` and a genesis-only `trace_filter`. A filter from block 0 through block 2 retains the rewards for 1 and 2 and drops the extra 5 ETH at genesis. Across these 74 requests and the [43 selector requests](h30/summary.json), every non-version reply matches the [PR build](../../2026-12-29/nimbus/README.md#genesis).

We repeated four more scenarios from [December 29](../../2026-12-29/nimbus/README.md). All non-version replies were unchanged in [mined probes](mined-probes/summary.json), [fork transition](transition/summary.json), [removal](reorg-safe/summary.json) and [re-inclusion](reinclude/summary.json). The system contract reads and restored lookups still pass. The earlier differences on displaced blocks and hash selectors remain.

## Pruned state

We ran two published master images on the [same 160-block chain](../../../docs/scenarios.md#unavailable-historical-state). The block 2 header and transaction receipt remain available. Both images refuse the sender nonce at block 2 with `-32000` and the diagnostic `Historical data not available`. Both refuse the account proof with `4444`. At the head the sender nonce and call output both equal 160. These controls establish that state is unavailable independently of the four trace replies.

| Request at block 2 | [848248e0](../previous/pruned-long/observations.json.gz) | [b9afdb60](pruned-long/observations.json.gz) |
| --- | --- | --- |
| `trace_block` | `[]` | Error 4444 |
| `trace_filter` | `[]` | Error 4444 |
| `trace_transaction` | `[]` | Error 4444 |
| `trace_replayTransaction` | Empty trace and output `0x` | Error 4444 |

Only those four replies and the version changed across the 15 requests per image. The images [differ by several commits](https://github.com/status-im/nimbus-eth1/compare/848248e091876c2f9dd2e1534473bb69ecd3a7d8...b9afdb60a9de21777a30186ac3cde942f88afbc2). The test covers unavailable state with the block body retained. It does not exercise missing bodies or uncles. [H06](../../../reports/decisions/H06.md) also covers other lookups.

## Reproduce

Use Docker on Linux amd64. Set `BASE` to the absolute path of this directory and `OUT` to a new directory outside the checkout. From a clean [84b32db5 harness](https://github.com/banteg/trace-interop/tree/84b32db500014ef429abe54126079e4cfbe58727) run the six ordinary scenarios.

```sh
for corpus in probes-forks h30 mined-probes transition reorg-safe reinclude; do
  uv run --locked trace-interop run --lock "$BASE/clients.lock.json" --corpus "$corpus" --output "$OUT/$corpus"
done
```

From the clean [6296aeab harness](https://github.com/banteg/trace-interop/tree/6296aeabdc409806b82869d5ed8918e9f27bd939), run the long-history scenario twice. Both locks pin the published images by digest.

```sh
for label in previous nimbus; do
  uv run --locked trace-interop run --lock "$BASE/../$label/clients.lock.json" \
    --corpus pruned-long --output "$OUT/$label/pruned-long"
done
```
