# Nimbus RPC namespaces in Hive

[Hive #1686](https://github.com/ethereum/hive/pull/1686) enables the trace and testing APIs that each Nimbus build supports. With the proposed adapter, the [Nimbus build from the December 21 rerun](https://github.com/ethereum/execution-apis/pull/895#issuecomment-7917437674) passed **22 of 26** trace fixtures. The [pinned fixture matrix](../../../reports/fixtures.md) continues to use unmodified Hive.

| Nimbus | Adapter | Trace | Testing | RPC log |
| --- | --- | --- | --- | --- |
| 102bfcd8 | [Upstream](replays/baseline.json) | 26 method-not-found errors | 0/9 | [Log](replays/baseline.log.gz) |
| 102bfcd8 | [Proposed](replays/patched.json) | 22/26 | 3/9 | [Log](replays/patched.log.gz) |
| 102bfcd8 | [Proposed, trace only](replays/traceonly.json) | 22/26 | Skipped | [Log](replays/traceonly.log.gz) |
| 5d74d210 | [Proposed](replays/latest.json) | 22/26 | 3/9 | [Log](replays/latest.log.gz) |
| v0.4.5 (13599af3) | [Proposed](replays/release.json) | 26 method-not-found errors | 3/9 | [Log](replays/release.log.gz) |

Nimbus v0.4.5 predates the trace namespace. It starts with testing enabled and trace disabled. The development builds expose both. A separate smoke test on 102bfcd8 returned the same genesis block trace over HTTP and WebSocket.

## Remaining differences

- The two Amsterdam calls and the raw transfer lack state gas fields. The CREATE VM trace omits the final STOP. [Nimbus #5297](https://github.com/status-im/nimbus-eth1/pull/5297) addresses both behaviors. It depends on [#5292](https://github.com/status-im/nimbus-eth1/pull/5292) and [#5293](https://github.com/status-im/nimbus-eth1/pull/5293).
- The invalid-transaction case for `testing_buildBlockV1` returns the expected error code with an extra `data` member. The five commit fixtures stop before reaching the commit call. The first comparison of the latest block expects a `chainId` on two transactions where Nimbus omits it. A direct request to `testing_commitBlockV1` returned -32601 on 102bfcd8. The [testing module](https://github.com/status-im/nimbus-eth1/blob/102bfcd826c008968af4144c4c616af806d7287c/execution_chain/rpc/testing.nim#L37-L46) registers only the build method.
- The head did not advance through the commit fixtures. Running just the trace fixtures reproduced the same 22 passes and four differences. This leaves behavior after successful commits untested.

## Reproduction

Use [Hive 28abc34d](https://github.com/ethereum/hive/tree/28abc34dfd2a8199560f0faee3a847a411b88ab4) for the baseline and [1669c060](https://github.com/banteg/hive/tree/1669c0606e281167b432d2496c2fa604c30e3265) for the proposed adapter. The simulator and fixtures are identical. From the Hive checkout, run

```sh
go build -o hive .
./hive --client nimbus-el_master-102bfcd --sim ethereum/rpc-compat \
  --sim.buildarg branch=fafca6049da399233f45ffbc2aa77358394a28ce \
  --sim.limit '/(testing_|trace_)' --sim.parallelism 1
```

For the trace-only run, use `--sim.limit '/trace_'`. The [manifest](replays/manifest.json) records image digests, exact revisions and the hashes of the original Hive result files. The JSON extracts contain the per-case results and byte offsets into the decompressed detail logs. [Checksums](replays/checksums.json) cover the retained files.
