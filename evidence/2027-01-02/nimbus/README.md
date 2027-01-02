# Nimbus v0.4.6 and master · January 2, 2027

[Nimbus v0.4.6](https://github.com/status-im/nimbus-eth1/releases/tag/v0.4.6) is the first stable release to ship all nine Parity trace methods. Both images report v0.4.6. Their commit suffixes distinguish the binaries.

| Published image | Revision | Decisions in agreement | Transfers one wei over balance | Exact balance |
| --- | --- | ---: | ---: | ---: |
| `statusim/nimbus-eth1:v0.4.6` | [ad21a1ef](https://github.com/status-im/nimbus-eth1/commit/ad21a1efb8e70c630638025ab8776a129f0f8a60) | 22/33 | 32 results | 32 results |
| `statusim/nimbus-eth1:master` | [13dfe14f](https://github.com/status-im/nimbus-eth1/commit/13dfe14f5523b61dceb2f8f1cc537b8a2a5b24cd) | 22/33 | 32 errors (`-38014`) | 32 results |

This comparison uses the [tracker’s assertions](../../../docs/assertion-models.md) and [pinned draft](../../../spec.lock.json). The [December 23 chart](../../../reports/README.md#progress) still measures master `0ccd0218` alone for Nimbus. The next full matrix includes both channels. Nimbus follows the draft and stays outside the four clients’ policy vote.

## The funding boundary

The [fee tests](fee-policy/manifest.json) simulate a sender with 1 ETH. Each amount runs with zero gas price or both EIP-1559 fee caps set to zero, through `trace_call` and `trace_callMany`, with eight trace selections each.

* Sending 1 ETH succeeds on both builds. All 32 replies match between builds.
* Sending 1 ETH plus one wei succeeds on the release. In `funding-free-short/call/stateDiff`, the sender’s balance goes from `0xde0b6b3a7640000` to 2²⁵⁶ − 1. This is a [simulated state diff](fee-policy/observations.json.gz).
* Master rejects all 32 overdrawn requests with `-38014`. [#5460](https://github.com/status-im/nimbus-eth1/pull/5460) merged after the release commit. The [two-commit comparison](https://github.com/status-im/nimbus-eth1/compare/ad21a1efb...13dfe14f) also includes #5459.

The [compatibility tests](fee-compat/observations.json.gz) repeat the 16 single-call requests per amount alongside two `eth_call` controls. The repeated traces are counted once above. Both overdrawn `eth_call` requests change from results to `-32000` on master. Both exact-balance controls still succeed. H15 remains open on other fee checks.

## Other results

Each build returned 2,168 replies across 30 corpora. All 4,336 were eligible for assessment. The 19 unsupported requests per build were `debug_traceCall` comparisons. Both builds returned results for every `trace_*` method.

Compared with the December 23 master build (18/33), both builds gained four agreements.

| Decision | Evidence |
| --- | --- |
| H02 · `trace_get` | [Transaction lookups follow the restored chain](reinclude/summary.json) |
| H05 · Reward records | [Genesis has no block reward](probes-forks/summary.json) |
| H16 · Replay fee accounting | [System contract reads charge the expected fees](mined-probes/summary.json) |
| H28 · Historical state | [Replay sees the beacon root and parent hash](mined-probes/observations.json.gz) |

Both builds return `4444` on all four [pruned history requests](pruned-long/observations.json.gz). H06 still differs. Four [simulations](reorg-safe/observations.json.gz) accept a displaced hash with `requireCanonical` set, and the reversed range case also fails.

The remaining differences are H06, H09, H10, H14, H15, H20, H21, H29, H30, H32 and H33. Master reduces H15 assertion failures from 267 to 219, including the 16 repeated requests. All other non-version replies match between the builds.

## Reproduce

The [lock](clients.lock.json) pins both Linux amd64 images by digest. The stable binary’s commit prefix matches the [release tag](https://github.com/status-im/nimbus-eth1/tree/v0.4.6). Master also carries the full revision in its image labels. We captured the runs on Fedora with the [clean harness](https://github.com/banteg/trace-interop/tree/6296aeabdc409806b82869d5ed8918e9f27bd939) and its [Nimbus adapter](../../../docs/usage.md). The separate upstream Hive fixture replay still awaits [#1686](https://github.com/ethereum/hive/pull/1686).

Set `LOCK` to an absolute path to the saved lock and `OUT` to a new directory. From the harness checkout, use the December 23 scenario list. Skip the short pruning chain because Nimbus retains its history. The [long chain](pruned-long/summary.json) verifies actual pruning before checking the four trace methods.

```sh
for corpus in $(jq -r '.[] | select(.corpus != "pruned") | .corpus' evidence/2026-12-23/eval/matrix.json); do
  uv run --locked trace-interop run --corpus "$corpus" --lock "$LOCK" --output "$OUT/$corpus"
done
```

To verify the retained comparison in the current tracker, run
`uv run --locked python -m unittest discover -s tests -p test_boundaries.py -k nimbus_first_trace_release`.
