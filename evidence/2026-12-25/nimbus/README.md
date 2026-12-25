# Nimbus transaction lookup and replay on December 25, 2026

## Canonical transaction lookup

The published [master build](clients.lock.json) at [7816d42f](https://github.com/status-im/nimbus-eth1/commit/7816d42f9630e5636abb1cdff3ff489e437eb44f) includes [Nimbus #5404](https://github.com/status-im/nimbus-eth1/pull/5404). It confirms the [December 24 result](../../2026-12-24/nimbus/README.md) in both directions of a fork choice change.

- [Removal](reorg-safe/summary.json) received 65 replies. On B, the receipt, `trace_get`, `trace_transaction` and `trace_replayTransaction` all return null. Restoring A recovers the original block 42 results.
- [Re-inclusion](reinclude/summary.json) received 21 replies. The same transaction appears on both branches. All four lookups follow A → B → A. Concurrent filters may return either complete branch.

Both runs pass setup and all 13 H02 checks agree. Six H06 checks for unknown or noncanonical hashes and two H33 filters for displaced blocks still differ. The [December 23 matrix](../../../reports/clients/nimbus.md) measures `0ccd0218`, which predates the merge.

## System calls before replay

[Nimbus #5415](https://github.com/status-im/nimbus-eth1/pull/5415) by yash251 applies the block's system calls before replaying transactions. The [PR head](https://github.com/status-im/nimbus-eth1/commit/7e878390a7af0805a0d2fe2cb798e5af35aa944f) is one commit ahead of the published master above. Both builds passed setup for [mined probes](../preamble/mined-probes/summary.json) and the [fork transition](../preamble/transition/summary.json), with 89 and 20 replies per build respectively.

| Block 2 check | Master `7816d42f` | PR `7e878390` |
| --- | --- | --- |
| Beacon root | Timestamp 20 | Matches the beacon contract's root slot |
| Parent hash | Zero | Matches the history contract's parent slot |
| H28 system operation checks across mined probes | 16/42 | 42/42 |
| H16 fee and state checks across mined probes | 60/64 | 64/64 |

The PR reproduces the receipt-based fees for both reads, individually and in block replay. Apart from client versions, exactly six [responses](../preamble/mined-probes/observations.json.gz) changed. They cover `trace_transaction` and `trace_replayTransaction` for each read, plus `trace_block` and `trace_replayBlockTransactions` for block 2. Two unrelated H20 differences remain. All transition responses apart from the version were identical.

These focused checks do not change the matrix score. The system call result is from an open PR.

## Reproduction

Use the [December 23 harness](https://github.com/banteg/trace-interop/tree/84b32db500014ef429abe54126079e4cfbe58727) on Linux with Hive. The [reorg lock](clients.lock.json) pins the published image by digest. The [replay lock](../preamble/clients.lock.json) adds the PR binary. From a recursive checkout of the PR with Nim 2.4.4 on the build path, build the native dependencies and executable.

```sh
make nat-libs rocksdb
./env.sh /path/to/nim-2.4.4/bin/nim c -d:release -d:disableLTO --opt:none \
  -d:chronicles_log_level=TRACE --parallelBuild:14 -o:build/nimbus execution_chain/nimbus.nim
```

The PR build disables optimization. This comparison tests RPC results only. Put the binary at `/home/user/nimbus-eth1/build/nimbus` in a scratch image for Hive and update a copy of the replay lock with the local image ID, tag and binary digest. Set `REORG_LOCK` and `REPLAY_LOCK` to the two lock paths and run from the harness checkout.

```sh
for corpus in reorg-safe reinclude mined-probes transition; do
  case "$corpus" in
    reorg-safe|reinclude) lock="$REORG_LOCK" ;;
    *) lock="$REPLAY_LOCK" ;;
  esac
  uv run --locked trace-interop run --lock "$lock" --corpus "$corpus" --output "runs/nimbus-1225/$corpus"
done
```
