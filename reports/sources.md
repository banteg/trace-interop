# Client source guide

Entry points for reviewing the proposed changes. Links are pinned to the tested development revisions (master for Geth and Nimbus), so line numbers remain stable. They identify relevant code, not necessarily the full fix.

## Anvil

| Area | Source | Revision |
| --- | --- | --- |
| Lookup | [Trace lookup](https://github.com/foundry-rs/foundry/blob/e0d6316aac2da0abe0b29af502138629b30172f9/crates/anvil/src/eth/backend/mem/traces.rs#L109) | `e0d6316aac2d` |
| Filter | [Address filtering](https://github.com/foundry-rs/foundry/blob/e0d6316aac2da0abe0b29af502138629b30172f9/crates/anvil/src/eth/backend/mem/traces.rs#L514) | `e0d6316aac2d` |
| Call | [Call simulation and trace types](https://github.com/foundry-rs/foundry/blob/e0d6316aac2da0abe0b29af502138629b30172f9/crates/anvil/src/eth/api.rs#L1679) | `e0d6316aac2d` |
| Raw | [Signed transaction replay](https://github.com/foundry-rs/foundry/blob/e0d6316aac2da0abe0b29af502138629b30172f9/crates/anvil/src/eth/backend/mem/traces.rs#L262) | `e0d6316aac2d` |
| Replay | [Replay results](https://github.com/foundry-rs/foundry/blob/e0d6316aac2da0abe0b29af502138629b30172f9/crates/anvil/src/eth/backend/mem/traces.rs#L220) | `e0d6316aac2d` |
| Frames | [Mined-trace frame builder](https://github.com/foundry-rs/foundry/blob/e0d6316aac2da0abe0b29af502138629b30172f9/crates/anvil/src/eth/backend/mem/storage.rs#L705) | `e0d6316aac2d` |
| Vm | [VM trace builder (evm2-inspectors 1.0.0 at 6ebb4344)](https://github.com/alloy-rs/evm2/blob/6ebb43443d0c93853dd94d1b9cfd6a5ee6a97e69/crates/inspectors/src/tracing/builder/parity.rs#L235) | `6ebb43443d0c` |
| State | [State-diff builder (evm2-inspectors 1.0.0 at 6ebb4344)](https://github.com/alloy-rs/evm2/blob/6ebb43443d0c93853dd94d1b9cfd6a5ee6a97e69/crates/inspectors/src/tracing/builder/parity.rs#L558) | `6ebb43443d0c` |
| Bounds | [Filter range defaults](https://github.com/foundry-rs/foundry/blob/e0d6316aac2da0abe0b29af502138629b30172f9/crates/anvil/src/eth/backend/mem/traces.rs#L563) | `e0d6316aac2d` |
| Many | [Batched call block default](https://github.com/foundry-rs/foundry/blob/e0d6316aac2da0abe0b29af502138629b30172f9/crates/anvil/src/eth/api.rs#L4566) | `e0d6316aac2d` |

## Besu

| Area | Source | Revision |
| --- | --- | --- |
| Lookup | [Trace lookup](https://github.com/besu-eth/besu/blob/7c0b30589ebefb88d68cac2e5cb55a3bb1d20ca4/ethereum/api/src/main/java/org/hyperledger/besu/ethereum/api/jsonrpc/internal/methods/TraceGet.java#L37) | `7c0b30589ebe` |
| Filter | [Filter execution pipeline](https://github.com/besu-eth/besu/blob/7c0b30589ebefb88d68cac2e5cb55a3bb1d20ca4/ethereum/api/src/main/java/org/hyperledger/besu/ethereum/api/jsonrpc/internal/methods/TraceFilter.java#L209) | `7c0b30589ebe` |
| Call | [Call simulation](https://github.com/besu-eth/besu/blob/7c0b30589ebefb88d68cac2e5cb55a3bb1d20ca4/ethereum/api/src/main/java/org/hyperledger/besu/ethereum/api/jsonrpc/internal/methods/AbstractTraceCall.java#L42) | `7c0b30589ebe` |
| Raw | [Signed transaction replay](https://github.com/besu-eth/besu/blob/7c0b30589ebefb88d68cac2e5cb55a3bb1d20ca4/ethereum/api/src/main/java/org/hyperledger/besu/ethereum/api/jsonrpc/internal/methods/TraceRawTransaction.java#L48) | `7c0b30589ebe` |
| Replay | [Block replay](https://github.com/besu-eth/besu/blob/7c0b30589ebefb88d68cac2e5cb55a3bb1d20ca4/ethereum/api/src/main/java/org/hyperledger/besu/ethereum/api/jsonrpc/internal/methods/TraceReplayBlockTransactions.java#L59) | `7c0b30589ebe` |
| Frames | [Call-frame inclusion](https://github.com/besu-eth/besu/blob/7c0b30589ebefb88d68cac2e5cb55a3bb1d20ca4/ethereum/api/src/main/java/org/hyperledger/besu/ethereum/api/jsonrpc/internal/results/tracing/flat/FlatTraceGenerator.java#L365) | `7c0b30589ebe` |
| Vm | [VM memory deltas](https://github.com/besu-eth/besu/blob/7c0b30589ebefb88d68cac2e5cb55a3bb1d20ca4/ethereum/api/src/main/java/org/hyperledger/besu/ethereum/api/jsonrpc/internal/results/tracing/vm/VmTraceGenerator.java#L265) | `7c0b30589ebe` |
| Bounds | [Filter range defaults](https://github.com/besu-eth/besu/blob/7c0b30589ebefb88d68cac2e5cb55a3bb1d20ca4/ethereum/api/src/main/java/org/hyperledger/besu/ethereum/api/jsonrpc/internal/parameters/FilterParameter.java#L106) | `7c0b30589ebe` |
| Many | [Batched call argument count](https://github.com/besu-eth/besu/blob/7c0b30589ebefb88d68cac2e5cb55a3bb1d20ca4/ethereum/api/src/main/java/org/hyperledger/besu/ethereum/api/jsonrpc/internal/methods/TraceCallMany.java#L98) | `7c0b30589ebe` |
| Tags | [Filter block-tag resolver](https://github.com/besu-eth/besu/blob/7c0b30589ebefb88d68cac2e5cb55a3bb1d20ca4/ethereum/api/src/main/java/org/hyperledger/besu/ethereum/api/jsonrpc/internal/methods/TraceFilter.java#L359) | `7c0b30589ebe` |
| State | [State differences](https://github.com/besu-eth/besu/blob/7c0b30589ebefb88d68cac2e5cb55a3bb1d20ca4/ethereum/api/src/main/java/org/hyperledger/besu/ethereum/api/jsonrpc/internal/results/tracing/diff/StateTraceGenerator.java#L148) | `7c0b30589ebe` |

## Erigon

| Area | Source | Revision |
| --- | --- | --- |
| Lookup | [Trace lookup](https://github.com/erigontech/erigon/blob/06e6448f24f3aa898f85eec2988dad53c73fa5ac/rpc/jsonrpc/trace_filtering.go#L134) | `06e6448f24f3` |
| Filter | [Address filtering](https://github.com/erigontech/erigon/blob/06e6448f24f3aa898f85eec2988dad53c73fa5ac/rpc/jsonrpc/trace_filtering.go#L303) | `06e6448f24f3` |
| Call | [Call simulation](https://github.com/erigontech/erigon/blob/06e6448f24f3aa898f85eec2988dad53c73fa5ac/rpc/jsonrpc/trace_adhoc.go#L1341) | `06e6448f24f3` |
| Raw | [Signed transaction replay](https://github.com/erigontech/erigon/blob/06e6448f24f3aa898f85eec2988dad53c73fa5ac/rpc/jsonrpc/trace_adhoc.go#L2003) | `06e6448f24f3` |
| Replay | [Replay results](https://github.com/erigontech/erigon/blob/06e6448f24f3aa898f85eec2988dad53c73fa5ac/rpc/jsonrpc/trace_adhoc.go#L1178) | `06e6448f24f3` |
| Frames | [Call frames and precompiles](https://github.com/erigontech/erigon/blob/06e6448f24f3aa898f85eec2988dad53c73fa5ac/rpc/jsonrpc/trace_adhoc.go#L536) | `06e6448f24f3` |
| Vm | [VM execution deltas](https://github.com/erigontech/erigon/blob/06e6448f24f3aa898f85eec2988dad53c73fa5ac/rpc/jsonrpc/trace_adhoc.go#L799) | `06e6448f24f3` |
| State | [State differences](https://github.com/erigontech/erigon/blob/06e6448f24f3aa898f85eec2988dad53c73fa5ac/rpc/jsonrpc/trace_adhoc.go#L1020) | `06e6448f24f3` |
| Bounds | [Filter range defaults](https://github.com/erigontech/erigon/blob/06e6448f24f3aa898f85eec2988dad53c73fa5ac/rpc/jsonrpc/trace_filtering.go#L329) | `06e6448f24f3` |
| Many | [Batched call block default](https://github.com/erigontech/erigon/blob/06e6448f24f3aa898f85eec2988dad53c73fa5ac/rpc/jsonrpc/trace_adhoc.go#L1567) | `06e6448f24f3` |
| Tags | [Filter pending-tag check](https://github.com/erigontech/erigon/blob/06e6448f24f3aa898f85eec2988dad53c73fa5ac/rpc/jsonrpc/trace_filtering.go#L309) | `06e6448f24f3` |

## Geth

| Area | Source | Revision |
| --- | --- | --- |
| Lookup | [Trace lookup](https://github.com/ethereum/go-ethereum/blob/9c1288ed3d5ef8ae622091d23e121b2de9d70295/internal/traceapi/api.go#L232) | `9c1288ed3d5e` |
| Filter | [Address filtering](https://github.com/ethereum/go-ethereum/blob/9c1288ed3d5ef8ae622091d23e121b2de9d70295/internal/traceapi/api.go#L265) | `9c1288ed3d5e` |
| Call | [Call simulation](https://github.com/ethereum/go-ethereum/blob/9c1288ed3d5ef8ae622091d23e121b2de9d70295/internal/traceapi/api.go#L119) | `9c1288ed3d5e` |
| Raw | [Signed transaction replay](https://github.com/ethereum/go-ethereum/blob/9c1288ed3d5ef8ae622091d23e121b2de9d70295/internal/traceapi/api.go#L172) | `9c1288ed3d5e` |
| Replay | [Replay results](https://github.com/ethereum/go-ethereum/blob/9c1288ed3d5ef8ae622091d23e121b2de9d70295/internal/traceapi/api.go#L201) | `9c1288ed3d5e` |
| Frames | [Call frames and precompiles](https://github.com/ethereum/go-ethereum/blob/9c1288ed3d5ef8ae622091d23e121b2de9d70295/eth/tracers/parity/tracer.go#L244) | `9c1288ed3d5e` |
| Vm | [VM execution deltas](https://github.com/ethereum/go-ethereum/blob/9c1288ed3d5ef8ae622091d23e121b2de9d70295/eth/tracers/parity/tracer.go#L484) | `9c1288ed3d5e` |
| State | [State differences](https://github.com/ethereum/go-ethereum/blob/9c1288ed3d5ef8ae622091d23e121b2de9d70295/eth/tracers/parity/tracer.go#L447) | `9c1288ed3d5e` |

## Nethermind

| Area | Source | Revision |
| --- | --- | --- |
| Lookup | [Trace lookup](https://github.com/NethermindEth/nethermind/blob/e891d126e684668df222d3873bac92aa2c85d198/src/Nethermind/Nethermind.JsonRpc/Modules/Trace/TraceRpcModule.cs#L772) | `e891d126e684` |
| Filter | [Address matching](https://github.com/NethermindEth/nethermind/blob/e891d126e684668df222d3873bac92aa2c85d198/src/Nethermind/Nethermind.JsonRpc/Modules/Trace/TxTraceFilter.cs#L67) | `e891d126e684` |
| Call | [Call simulation](https://github.com/NethermindEth/nethermind/blob/e891d126e684668df222d3873bac92aa2c85d198/src/Nethermind/Nethermind.JsonRpc/Modules/Trace/TraceRpcModule.cs#L141) | `e891d126e684` |
| Raw | [Signed transaction replay](https://github.com/NethermindEth/nethermind/blob/e891d126e684668df222d3873bac92aa2c85d198/src/Nethermind/Nethermind.JsonRpc/Modules/Trace/TraceRpcModule.cs#L330) | `e891d126e684` |
| Replay | [Replay serialization](https://github.com/NethermindEth/nethermind/blob/e891d126e684668df222d3873bac92aa2c85d198/src/Nethermind/Nethermind.JsonRpc/Modules/Trace/ParityReplayEnvelopeWriter.cs#L31) | `e891d126e684` |
| Frames | [Call frames and precompiles](https://github.com/NethermindEth/nethermind/blob/e891d126e684668df222d3873bac92aa2c85d198/src/Nethermind/Nethermind.Blockchain/Tracing/ParityStyle/ParityLikeTxTracer.cs#L666) | `e891d126e684` |
| Vm | [VM step serialization](https://github.com/NethermindEth/nethermind/blob/e891d126e684668df222d3873bac92aa2c85d198/src/Nethermind/Nethermind.Blockchain/Tracing/ParityStyle/ParityVmOperationTraceConverter.cs#L181) | `e891d126e684` |
| State | [Code and nonce state changes](https://github.com/NethermindEth/nethermind/blob/e891d126e684668df222d3873bac92aa2c85d198/src/Nethermind/Nethermind.Blockchain/Tracing/ParityStyle/ParityLikeTxTracer.cs#L597) | `e891d126e684` |
| Bounds | [Filter range defaults](https://github.com/NethermindEth/nethermind/blob/e891d126e684668df222d3873bac92aa2c85d198/src/Nethermind/Nethermind.JsonRpc/Modules/Trace/TraceFilterForRpc.cs#L47) | `e891d126e684` |
| Many | [Batched call block default](https://github.com/NethermindEth/nethermind/blob/e891d126e684668df222d3873bac92aa2c85d198/src/Nethermind/Nethermind.JsonRpc/Modules/Trace/TraceRpcModule.cs#L167) | `e891d126e684` |
| Tags | [Filter tag lookup](https://github.com/NethermindEth/nethermind/blob/e891d126e684668df222d3873bac92aa2c85d198/src/Nethermind/Nethermind.JsonRpc/Modules/Trace/TraceRpcModule.cs#L523) | `e891d126e684` |

## Nimbus

| Area | Source | Revision |
| --- | --- | --- |
| Lookup | [Trace lookup](https://github.com/status-im/nimbus-eth1/blob/0ccd02188885d94329db3469631ce79ac66600d8/execution_chain/rpc/trace.nim#L490) | `0ccd02188885` |
| Filter | [Address filtering](https://github.com/status-im/nimbus-eth1/blob/0ccd02188885d94329db3469631ce79ac66600d8/execution_chain/rpc/trace.nim#L97) | `0ccd02188885` |
| Call | [Call simulation](https://github.com/status-im/nimbus-eth1/blob/0ccd02188885d94329db3469631ce79ac66600d8/execution_chain/rpc/trace.nim#L385) | `0ccd02188885` |
| Raw | [Signed transaction replay](https://github.com/status-im/nimbus-eth1/blob/0ccd02188885d94329db3469631ce79ac66600d8/execution_chain/rpc/trace.nim#L578) | `0ccd02188885` |
| Replay | [Replay results](https://github.com/status-im/nimbus-eth1/blob/0ccd02188885d94329db3469631ce79ac66600d8/execution_chain/rpc/trace.nim#L305) | `0ccd02188885` |
| Frames | [Call frames and precompiles](https://github.com/status-im/nimbus-eth1/blob/0ccd02188885d94329db3469631ce79ac66600d8/execution_chain/evm/tracer/parity_tracer.nim#L272) | `0ccd02188885` |
| Vm | [VM execution deltas](https://github.com/status-im/nimbus-eth1/blob/0ccd02188885d94329db3469631ce79ac66600d8/execution_chain/evm/tracer/parity_tracer.nim#L332) | `0ccd02188885` |
| State | [State differences](https://github.com/status-im/nimbus-eth1/blob/0ccd02188885d94329db3469631ce79ac66600d8/execution_chain/evm/tracer/parity_tracer.nim#L531) | `0ccd02188885` |

## Reth

| Area | Source | Revision |
| --- | --- | --- |
| Lookup | [Trace lookup](https://github.com/paradigmxyz/reth/blob/9932dde7fa99edac61055d81ce446c76cb5ef99a/crates/rpc/rpc/src/trace.rs#L267) | `9932dde7fa99` |
| Filter | [Address filtering](https://github.com/paradigmxyz/reth/blob/9932dde7fa99edac61055d81ce446c76cb5ef99a/crates/rpc/rpc/src/trace.rs#L420) | `9932dde7fa99` |
| Call | [Call simulation](https://github.com/paradigmxyz/reth/blob/9932dde7fa99edac61055d81ce446c76cb5ef99a/crates/rpc/rpc/src/trace.rs#L101) | `9932dde7fa99` |
| Raw | [Signed transaction replay](https://github.com/paradigmxyz/reth/blob/9932dde7fa99edac61055d81ce446c76cb5ef99a/crates/rpc/rpc/src/trace.rs#L128) | `9932dde7fa99` |
| Replay | [Replay results](https://github.com/paradigmxyz/reth/blob/9932dde7fa99edac61055d81ce446c76cb5ef99a/crates/rpc/rpc/src/trace.rs#L242) | `9932dde7fa99` |
| Vm | [VM trace builder (evm2-inspectors 1.0.0 at 6ebb4344)](https://github.com/alloy-rs/evm2/blob/6ebb43443d0c93853dd94d1b9cfd6a5ee6a97e69/crates/inspectors/src/tracing/builder/parity.rs#L235) | `6ebb43443d0c` |
| State | [State-diff builder (evm2-inspectors 1.0.0 at 6ebb4344)](https://github.com/alloy-rs/evm2/blob/6ebb43443d0c93853dd94d1b9cfd6a5ee6a97e69/crates/inspectors/src/tracing/builder/parity.rs#L558) | `6ebb43443d0c` |
| Frames | [Precompile frame selection (evm2-inspectors 1.0.0 at 6ebb4344)](https://github.com/alloy-rs/evm2/blob/6ebb43443d0c93853dd94d1b9cfd6a5ee6a97e69/crates/inspectors/src/tracing/builder/parity.rs#L375) | `6ebb43443d0c` |
| Bounds | [Filter range defaults](https://github.com/paradigmxyz/reth/blob/9932dde7fa99edac61055d81ce446c76cb5ef99a/crates/rpc/rpc/src/trace.rs#L443) | `9932dde7fa99` |
| Many | [Batched call block default](https://github.com/paradigmxyz/reth/blob/9932dde7fa99edac61055d81ce446c76cb5ef99a/crates/rpc/rpc/src/trace.rs#L183) | `9932dde7fa99` |
| Tags | [Filter block-selector type](https://github.com/paradigmxyz/reth/blob/9932dde7fa99edac61055d81ce446c76cb5ef99a/crates/rpc/rpc/src/trace.rs#L422) | `9932dde7fa99` |

Reth’s and Anvil’s inspector links point into the `revm-inspectors` 0.43.0 dependency. File hashes and anchor text are retained in [the source catalog](../decisions/sources.json).
