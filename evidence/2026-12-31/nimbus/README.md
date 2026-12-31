# Nimbus block selectors on December 31

The published [master image](clients.lock.json) is the merge commit of [Nimbus #5449](https://github.com/status-im/nimbus-eth1/pull/5449), `3c5b9161`. Compared with [b9afdb60](before/clients.lock.json), seven requests now report a missing block with `-32001` instead of `-32602`. The [scored matrix](../../../reports/clients/nimbus.md) still measures December 23. These are master builds. The [trace proposal](https://github.com/ethereum/execution-apis/pull/895) remains open.

| Request | Count | Evidence |
| --- | ---: | --- |
| `trace_call` at block `0xffff` above the head | 1 | [Before](before/a/observations.json.gz) and [after](a/observations.json.gz) |
| `trace_call` and `trace_callMany` with an unknown hash as a string or an object | 4 | [Before](before/raw-selector/observations.json.gz) and [after](raw-selector/observations.json.gz) |
| Both methods with the hash of branch B before the node receives it | 2 | [Before](../../2026-12-30/nimbus/reorg-safe/observations.json.gz) and [after](reorg-safe/observations.json.gz) |

## Known noncanonical hashes

After switching from A to B, both simulations still return results for A with `requireCanonical: true`. After restoring A, the same happens for B. These four requests should fail. The harness accepts either `-32000` or `-32001` for a known noncanonical block. Only `-32001` satisfies the unknown-block check.

[H06](../../../reports/decisions/H06.md) also has a separate difference for a [reversed filter range](probes-forks/manifest.json). Two filters for displaced hashes remain under [H33](../../../reports/decisions/H33.md).

## Comparison and reproduction

Each side has 329 replies across six scenarios, including eight unsupported `debug_traceCall` controls on each build. Apart from version strings and the seven error changes, only the [concurrent trace during restoration](reinclude/observations.json.gz) changed. It saw B on the older build and A on the newer one. Each reply matched a complete branch. The [hash and range probes](h30/summary.json) were unchanged.

Use Docker on Linux amd64 and a clean [6296aeab checkout](https://github.com/banteg/trace-interop/tree/6296aeabdc409806b82869d5ed8918e9f27bd939). Set `BASE` to this evidence directory and `OUT` to a fresh absolute path outside the checkout.

```sh
for corpus in a raw-selector reorg-safe h30 probes-forks reinclude; do
  uv run --locked trace-interop run --lock "$BASE/clients.lock.json" --corpus "$corpus" --output "$OUT/$corpus"
done
for corpus in a raw-selector; do
  uv run --locked trace-interop run --lock "$BASE/before/clients.lock.json" --corpus "$corpus" --output "$OUT/before/$corpus"
done
```

The other four baseline scenarios reuse [December 30 captures](../../2026-12-30/nimbus/README.md) on the same older image. All six request sets match pairwise. The two published images [differ by several commits](https://github.com/status-im/nimbus-eth1/compare/b9afdb60a9de21777a30186ac3cde942f88afbc2...3c5b91617f216bcf304e371e3318b2d1174e5996).
