# Nimbus replay and genesis checks on December 29

The published [master image](clients.lock.json) at [848248e0](https://github.com/status-im/nimbus-eth1/commit/848248e091876c2f9dd2e1534473bb69ecd3a7d8) includes [#5404](https://github.com/status-im/nimbus-eth1/pull/5404) and [#5415](https://github.com/status-im/nimbus-eth1/pull/5415). All six captures passed setup and received 312 replies. The [scored matrix](../../../reports/clients/nimbus.md) still measures the December 23 build at `0ccd0218`.

## System calls and transaction lookup

The [mined probes](mined-probes/summary.json) and [fork transition](transition/summary.json) produced the same 107 non-version replies as the [December 25 PR build](../../2026-12-25/nimbus/README.md#system-calls-before-replay). The beacon root and history contract reads now return the values written at block start. The sender debits and fee recipient credits agree with the receipts.

[Removal](reorg-safe/summary.json) and [re-inclusion](reinclude/summary.json) still follow both branch switches. The receipt and all three transaction trace lookups recover on restoration. Six unknown or noncanonical hash checks and two filters for displaced blocks still differ in the removal scenario.

## Genesis

The [proof-of-work chain](probes-forks/manifest.json) begins with an empty genesis block. Master reports a 5 ETH reward in `trace_block("0x0")` and a genesis-only `trace_filter`. A range covering blocks 0 through 2 returns three rewards instead of two. Individual block replay at genesis returns the expected empty list. The [separate hash selector](h30/manifest.json) already returns an empty list on its own chain.

We also built [Nimbus #5437](https://github.com/status-im/nimbus-eth1/pull/5437) at `abd74020` and its parent `d74de292` from [source](../genesis/clients.lock.json). Across [74 fork probes](../genesis/probes-forks/summary.json) and [43 selector checks](../genesis/h30/summary.json) per build, only three replies changed apart from version strings. The PR returns empty lists for the two genesis-only requests and keeps the rewards for blocks 1 and 2 unchanged in the range. The PR was still open at capture time.

## Release status

The master binary reports version `26.12.0-848248e0`. The [v26.12.0 tag](https://github.com/status-im/nimbus-eth1/compare/v26.12.0...f497ffd1ba2570f7b86dd9f4e64794fa9e8939a7) predates the replay fix by four commits. The [release workflow](https://github.com/status-im/nimbus-eth1/actions/runs/52177720606) failed preparing release notes. At capture time the latest published GitHub release was [v0.4.5](https://github.com/status-im/nimbus-eth1/releases/tag/v0.4.5). This run measures master only.

## Reproduce

Use Docker and a clean [tracker checkout](https://github.com/banteg/trace-interop/tree/84b32db500014ef429abe54126079e4cfbe58727) on Linux amd64. Set `LOCK` to a copy of [clients.lock.json](clients.lock.json) and `OUT` to a fresh directory outside the checkout.

```sh
for corpus in mined-probes transition probes-forks h30 reinclude reorg-safe; do
  uv run --locked trace-interop run --lock "$LOCK" --corpus "$corpus" --output "$OUT/$corpus"
done
```

For the [genesis comparison](../genesis/clients.lock.json), check out each pinned [Nimbus](https://github.com/status-im/nimbus-eth1) commit with recursive submodules. Build both with Nim 2.4.4 on Linux amd64.

```sh
mkdir -p build vendor/.nimble
make nat-libs rocksdb
./env.sh /path/to/nim-2.4.4/bin/nim c -d:release -d:disableLTO --opt:none \
  -d:chronicles_log_level=TRACE --parallelBuild:12 -o:build/nimbus execution_chain/nimbus.nim
build/nimbus --version
```

These unoptimized builds test behavior only. For each commit, put the binary at `/home/user/nimbus-eth1/build/nimbus` in a scratch image. Update a copy of the genesis lock with each local image tag, ID and binary digest. Point `LOCK` at that copy, select a fresh `OUT`, and rerun the tracker loop above with only `probes-forks` and `h30`.
