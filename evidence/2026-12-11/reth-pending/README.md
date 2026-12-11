# Pending state on Reth #27593

[PR #27593](https://github.com/paradigmxyz/reth/pull/27593) fixes the mismatch in
[the pinned builds](../supplement/pending-state/manifest.json). Hive captured
[30 exchanges](pending-state/summary.json) across the PR head and its main-branch
parent, with no transport failures. The [manifest](pending-state/manifest.json)
records the requests and the [responses](pending-state/observations.json.gz)
retain the raw values.

| Observation | [Parent 3d9dbaec](https://github.com/paradigmxyz/reth/commit/3d9dbaec229181bfdab760b527f6ca59f7e2e19a) | [PR a49db921](https://github.com/banteg/reth/commit/a49db921d18184babb5ace8b2ef7a87894759d80) |
| --- | --- | --- |
| Pending headers before and after | Block 49, one transfer | Block 49, same transfer |
| Pending balance before and after | 1 wei | 1 wei |
| `eth_call` | 49, 0 wei | 49, 1 wei |
| `trace_call` | 49, 0 wei | 49, 1 wei |
| `trace_callMany` | 49, 0 wei | 49, 1 wei |

Each execution returns the block number and the balance of the recipient in two
words. The headers must extend the frozen head and include the signed transfer.
Both trace methods must return the pair. A rejection cannot verify this change.

## Build comparison

These local Linux amd64 builds use the same Cargo lock, flags and December 10
Reth development runtime image. The [lock](clients.lock.json) records the source
commits, binary hashes, features, runtime digest and local Docker image IDs.
The Fedora builds use the dev profile with debug symbols and JIT disabled.
The measurements only compare these builds and stay outside the [report lock](../../../reports.lock.json).

```sh
CARGO_PROFILE_DEV_DEBUG=0 CARGO_INCREMENTAL=0 cargo build --locked \
  --bin reth --package reth --no-default-features \
  --features portable,jemalloc,asm-keccak,keccak-cache-global,min-trace-logs
```

For each checkout copy `target/debug/reth` into `/usr/local/bin/reth` in the pinned
runtime. Check its `--version` and record the new image ID and binary hash in a
local copy of the lock. Then run `uv run trace-interop run --corpus pending-state
--lock runs/local.lock.json --output runs/pending-state` on the prepared Hive host.
