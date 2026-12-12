# Nethermind replay after a reorg

[Nethermind #16870](https://github.com/NethermindEth/nethermind/pull/16870) changes two replies in a comparison of [master 2b88ba0e](https://github.com/NethermindEth/nethermind/commit/2b88ba0e3aa0e12426b509dc781313cd1ef2c108) with [555e67a2](https://github.com/banteg/nethermind/commit/555e67a210b43be80da2271b300f1998a9f027ad). The [build lock](clients.lock.json) identifies both local images. These runs are separate from the [published matrix](../../../reports.lock.json).

## Transaction removed

The [65 requests per build](reorg-safe/manifest.json) switch from branch A to B and restore A. On B the receipt and `trace_get` both return null. For the same transaction hash the [wire responses](reorg-safe/observations.json.gz) show the following results.

| Lookup on B | Parent | Patch |
| --- | --- | --- |
| `trace_replayTransaction` | `{"jsonrpc":"2.0","result":,"id":1}` | `{"jsonrpc":"2.0","result":null,"id":1}` |
| `trace_transaction` | `[]` | `null` |

The three trace lookups return their original results after restoration. Apart from the client version, all other responses agree between builds. The separate canonical selector error codes remain unchanged.

## Transaction re-included

The [21 requests per build](reinclude/manifest.json) include the same hash on both branches. Replay returns block number 6 and a timestamp of 60, 72 and 60 across A, B and A again. The [paired results](reinclude/observations.json.gz) agree. The two concurrent latest-block reads are checked against both valid heads because either can win the race.

## Upstream fixtures

Both builds pass **23 of 26** [trace fixtures](fixtures/summary.json) at [ccd22e6d](https://github.com/ethereum/execution-apis/tree/ccd22e6df41bfe783f5a72a4159323c738f467c7). The same three cases differ on both builds. Two exercise Amsterdam state gas in trace_call. The raw transfer also expects stateGasReservoir and stateGasUsed, both zero. [#16757](https://github.com/NethermindEth/nethermind/pull/16757) tracks this work separately.

## Reproduction

On Linux amd64, use .NET SDK 11.0.101 and run the following from each checkout with its full revision in `REV`.

```sh
dotnet publish src/Nethermind/Nethermind.Runner -c Release -a x64 \
  -o /publish --no-self-contained -p:SourceRevisionId="$REV"
```

Copy the published directory to `/nethermind` in the runtime listed in the lock. Set that working directory and link `Nethermind.Runner` to `nethermind`. Confirm the revision with `./nethermind --version`. Record the new local image IDs, versions and SHA-256 of `Nethermind.JsonRpc.dll` in a fresh lock. On the [prepared Hive host](../../../docs/usage.md#run-the-matrix) run the following commands.

```sh
uv run trace-interop run --lock runs/local.lock.json --corpus reorg-safe --output runs/reorg-safe
uv run trace-interop run --lock runs/local.lock.json --corpus reinclude --output runs/reinclude
uv run python scripts/replay_fixtures.py --lock runs/local.lock.json --output runs/fixtures
```

The [regression test](../../../tests/test_boundaries.py) verifies the captures, both forkchoice transitions and the response comparison. In the Nethermind test project both serialized modes failed before the change and all 506 TraceRpcModuleTests passed afterward.
