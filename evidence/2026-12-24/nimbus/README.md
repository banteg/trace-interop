# Nimbus transaction lookup after a reorg

[Nimbus #5404](https://github.com/status-im/nimbus-eth1/pull/5404) by yash251 starts transaction lookup at the fork choice head. The parent starts at the last imported block. Importing a block does not necessarily make it canonical.

On December 24, 2026, I ran the same two Hive scenarios on the [parent](https://github.com/status-im/nimbus-eth1/commit/fdbbca35a7bb09c90f7c5473c3315c6f0f5a680d) and [PR head](https://github.com/status-im/nimbus-eth1/commit/bf771b6d27659655fbfa2c68635161101d89b437). Each scenario switches from A to B and back to A. The public head follows both switches on both builds. The difference appears when looking up the transaction by hash after restoring A.

| Scenario | Parent `fdbbca35` | PR `bf771b6d` |
| --- | --- | --- |
| [Transaction removed on B](reorg-safe/observations.json.gz) | The receipt and three trace methods still return null after restoration. | All four return null on B, then reproduce their original block 42 results on A. |
| [Transaction included on both branches](reinclude/observations.json.gz) | The restored head is A, but the receipt still names B. The replay returns block 6 and timestamp 72. | The receipt and traces follow A → B → A. Replay returns block 6 with timestamps 60 → 72 → 60. |

All 172 requests received replies. Each build answered [65 removal](reorg-safe/summary.json) and [21 re-inclusion](reinclude/summary.json) requests. The three methods were `trace_get`, `trace_transaction` and `trace_replayTransaction`. The failed receipt control excludes the parent's re-inclusion run from trace assessment. Its replies above are observations only. The PR passed both setup checks. The two concurrent filters may each return either complete branch.

This covers the two [H02](../../../reports/decisions/H02.md) differences in the December 23 capture and the transaction lookup part of [H06](../../../reports/decisions/H06.md). Six simulation checks for unknown or noncanonical block hashes still differ, as do two [H33](../../../reports/decisions/H33.md) filters on displaced blocks. The [matrix](../../../reports.lock.json) still measures `0ccd0218`. Neither local build counts toward the score.

## Reproduction

Use the [locked commits and binary digests](clients.lock.json) on a Linux Hive host with the [December 23 harness](https://github.com/banteg/trace-interop/tree/84b32db500014ef429abe54126079e4cfbe58727). Build each Nimbus revision with its recursive submodules, native dependencies (`make nat-libs rocksdb`) and Nim 2.4.4. Both runs used unoptimized C code with LTO disabled. These checks compare RPC results only.

```sh
./env.sh /path/to/nim-2.4.4/bin/nim c -d:release -d:disableLTO --opt:none \
  -d:chronicles_log_level=TRACE --parallelBuild:12 -o:build/nimbus execution_chain/nimbus.nim
```

The compiler was invoked by absolute path. Both `web3_clientVersion` strings identify Nim 2.4.4. The extra consensus banner in `nimbus --version` reports 2.2.14 from the build environment's separate `nim --version` lookup.

For each build, copy the executable to `/home/user/nimbus-eth1/build/nimbus` in a scratch image. Hive copies it into the runtime image. Record the new local image IDs and binary digests in a separate copy of the lock. From the harness checkout run

```sh
for corpus in reorg-safe reinclude; do
  uv run --locked trace-interop run --lock /path/to/clients.lock.json \
    --corpus "$corpus" --output "runs/nimbus-5404/$corpus"
done
```

Expect the second command to exit nonzero. The parent's failed receipt control sets `complete` to false even though no replies are missing. Compare the `before/`, `after/` and `restored/` lookups in each manifest ([removal](reorg-safe/manifest.json), [re-inclusion](reinclude/manifest.json)). Apart from the version strings, the only parsed responses that changed between builds were the eight restored lookups.
