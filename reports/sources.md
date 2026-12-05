# Client source guide

Entry points for reviewing the proposed changes. Links are pinned to the tested development revisions (master for Geth), so line numbers remain stable. They identify relevant code, not necessarily the full fix.

## Anvil

| Area | Source | Revision |
| --- | --- | --- |
| Lookup | [Trace lookup](https://github.com/foundry-rs/foundry/blob/ff1ee578073c301ffef8b8c69eb8e2a15856d052/crates/anvil/src/eth/backend/mem/mod.rs#L4333) | `ff1ee578073c` |
| Filter | [Address filtering](https://github.com/foundry-rs/foundry/blob/ff1ee578073c301ffef8b8c69eb8e2a15856d052/crates/anvil/src/eth/backend/mem/mod.rs#L4714) | `ff1ee578073c` |
| Call | [Call simulation and trace types](https://github.com/foundry-rs/foundry/blob/ff1ee578073c301ffef8b8c69eb8e2a15856d052/crates/anvil/src/eth/api.rs#L1661) | `ff1ee578073c` |
| Raw | [Signed transaction replay](https://github.com/foundry-rs/foundry/blob/ff1ee578073c301ffef8b8c69eb8e2a15856d052/crates/anvil/src/eth/backend/mem/mod.rs#L4484) | `ff1ee578073c` |
| Replay | [Replay results](https://github.com/foundry-rs/foundry/blob/ff1ee578073c301ffef8b8c69eb8e2a15856d052/crates/anvil/src/eth/backend/mem/mod.rs#L4444) | `ff1ee578073c` |
| Frames | [Mined-trace frame builder](https://github.com/foundry-rs/foundry/blob/ff1ee578073c301ffef8b8c69eb8e2a15856d052/crates/anvil/src/eth/backend/mem/storage.rs#L657) | `ff1ee578073c` |
| Vm | [VM trace builder (evm2-inspectors 0.1.0 at 35aa3280)](https://github.com/alloy-rs/evm2/blob/6ebb43443d0c93853dd94d1b9cfd6a5ee6a97e69/crates/inspectors/src/tracing/builder/parity.rs#L235) | `6ebb43443d0c` |
| State | [State-diff builder (evm2-inspectors 0.1.0 at 35aa3280)](https://github.com/alloy-rs/evm2/blob/6ebb43443d0c93853dd94d1b9cfd6a5ee6a97e69/crates/inspectors/src/tracing/builder/parity.rs#L558) | `6ebb43443d0c` |
| Bounds | [Filter range defaults](https://github.com/foundry-rs/foundry/blob/ff1ee578073c301ffef8b8c69eb8e2a15856d052/crates/anvil/src/eth/backend/mem/mod.rs#L4765) | `ff1ee578073c` |
| Many | [Batched call block default](https://github.com/foundry-rs/foundry/blob/ff1ee578073c301ffef8b8c69eb8e2a15856d052/crates/anvil/src/eth/api.rs#L4513) | `ff1ee578073c` |

## Besu

| Area | Source | Revision |
| --- | --- | --- |
| Lookup | [Trace lookup](https://github.com/besu-eth/besu/blob/affbd0b321929648195d3d7ced5bd414a4453ed2/ethereum/api/src/main/java/org/hyperledger/besu/ethereum/api/jsonrpc/internal/methods/TraceGet.java#L37) | `affbd0b32192` |
| Filter | [Filter execution pipeline](https://github.com/besu-eth/besu/blob/affbd0b321929648195d3d7ced5bd414a4453ed2/ethereum/api/src/main/java/org/hyperledger/besu/ethereum/api/jsonrpc/internal/methods/TraceFilter.java#L209) | `affbd0b32192` |
| Call | [Call simulation](https://github.com/besu-eth/besu/blob/affbd0b321929648195d3d7ced5bd414a4453ed2/ethereum/api/src/main/java/org/hyperledger/besu/ethereum/api/jsonrpc/internal/methods/AbstractTraceCall.java#L42) | `affbd0b32192` |
| Raw | [Signed transaction replay](https://github.com/besu-eth/besu/blob/affbd0b321929648195d3d7ced5bd414a4453ed2/ethereum/api/src/main/java/org/hyperledger/besu/ethereum/api/jsonrpc/internal/methods/TraceRawTransaction.java#L48) | `affbd0b32192` |
| Replay | [Block replay](https://github.com/besu-eth/besu/blob/affbd0b321929648195d3d7ced5bd414a4453ed2/ethereum/api/src/main/java/org/hyperledger/besu/ethereum/api/jsonrpc/internal/methods/TraceReplayBlockTransactions.java#L59) | `affbd0b32192` |
| Frames | [Call-frame inclusion](https://github.com/besu-eth/besu/blob/affbd0b321929648195d3d7ced5bd414a4453ed2/ethereum/api/src/main/java/org/hyperledger/besu/ethereum/api/jsonrpc/internal/results/tracing/flat/FlatTraceGenerator.java#L318) | `affbd0b32192` |
| Vm | [VM memory deltas](https://github.com/besu-eth/besu/blob/affbd0b321929648195d3d7ced5bd414a4453ed2/ethereum/api/src/main/java/org/hyperledger/besu/ethereum/api/jsonrpc/internal/results/tracing/vm/VmTraceGenerator.java#L268) | `affbd0b32192` |
| Bounds | [Filter range defaults](https://github.com/besu-eth/besu/blob/affbd0b321929648195d3d7ced5bd414a4453ed2/ethereum/api/src/main/java/org/hyperledger/besu/ethereum/api/jsonrpc/internal/parameters/FilterParameter.java#L106) | `affbd0b32192` |
| Many | [Batched call argument count](https://github.com/besu-eth/besu/blob/affbd0b321929648195d3d7ced5bd414a4453ed2/ethereum/api/src/main/java/org/hyperledger/besu/ethereum/api/jsonrpc/internal/methods/TraceCallMany.java#L98) | `affbd0b32192` |
| Tags | [Filter block-tag resolver](https://github.com/besu-eth/besu/blob/affbd0b321929648195d3d7ced5bd414a4453ed2/ethereum/api/src/main/java/org/hyperledger/besu/ethereum/api/jsonrpc/internal/methods/TraceFilter.java#L359) | `affbd0b32192` |
| State | [State differences](https://github.com/besu-eth/besu/blob/affbd0b321929648195d3d7ced5bd414a4453ed2/ethereum/api/src/main/java/org/hyperledger/besu/ethereum/api/jsonrpc/internal/results/tracing/diff/StateTraceGenerator.java#L148) | `affbd0b32192` |

## Erigon

| Area | Source | Revision |
| --- | --- | --- |
| Lookup | [Trace lookup](https://github.com/erigontech/erigon/blob/b71642373f144808fdebe7deaf4336940618265d/rpc/jsonrpc/trace_filtering.go#L134) | `b71642373f14` |
| Filter | [Address filtering](https://github.com/erigontech/erigon/blob/b71642373f144808fdebe7deaf4336940618265d/rpc/jsonrpc/trace_filtering.go#L301) | `b71642373f14` |
| Call | [Call simulation](https://github.com/erigontech/erigon/blob/b71642373f144808fdebe7deaf4336940618265d/rpc/jsonrpc/trace_adhoc.go#L1330) | `b71642373f14` |
| Raw | [Signed transaction replay](https://github.com/erigontech/erigon/blob/b71642373f144808fdebe7deaf4336940618265d/rpc/jsonrpc/trace_adhoc.go#L1992) | `b71642373f14` |
| Replay | [Replay results](https://github.com/erigontech/erigon/blob/b71642373f144808fdebe7deaf4336940618265d/rpc/jsonrpc/trace_adhoc.go#L1167) | `b71642373f14` |
| Frames | [Call frames and precompiles](https://github.com/erigontech/erigon/blob/b71642373f144808fdebe7deaf4336940618265d/rpc/jsonrpc/trace_adhoc.go#L528) | `b71642373f14` |
| Vm | [VM execution deltas](https://github.com/erigontech/erigon/blob/b71642373f144808fdebe7deaf4336940618265d/rpc/jsonrpc/trace_adhoc.go#L788) | `b71642373f14` |
| State | [State differences](https://github.com/erigontech/erigon/blob/b71642373f144808fdebe7deaf4336940618265d/rpc/jsonrpc/trace_adhoc.go#L1009) | `b71642373f14` |
| Bounds | [Filter range defaults](https://github.com/erigontech/erigon/blob/b71642373f144808fdebe7deaf4336940618265d/rpc/jsonrpc/trace_filtering.go#L327) | `b71642373f14` |
| Many | [Batched call block default](https://github.com/erigontech/erigon/blob/b71642373f144808fdebe7deaf4336940618265d/rpc/jsonrpc/trace_adhoc.go#L1556) | `b71642373f14` |
| Tags | [Filter pending-tag check](https://github.com/erigontech/erigon/blob/b71642373f144808fdebe7deaf4336940618265d/rpc/jsonrpc/trace_filtering.go#L307) | `b71642373f14` |

## Geth

| Area | Source | Revision |
| --- | --- | --- |
| Lookup | [Trace lookup](https://github.com/ethereum/go-ethereum/blob/91bc0a9482cbab7c2f05696eb73dd4b9a0fea5b1/internal/traceapi/api.go#L232) | `91bc0a9482cb` |
| Filter | [Address filtering](https://github.com/ethereum/go-ethereum/blob/91bc0a9482cbab7c2f05696eb73dd4b9a0fea5b1/internal/traceapi/api.go#L265) | `91bc0a9482cb` |
| Call | [Call simulation](https://github.com/ethereum/go-ethereum/blob/91bc0a9482cbab7c2f05696eb73dd4b9a0fea5b1/internal/traceapi/api.go#L119) | `91bc0a9482cb` |
| Raw | [Signed transaction replay](https://github.com/ethereum/go-ethereum/blob/91bc0a9482cbab7c2f05696eb73dd4b9a0fea5b1/internal/traceapi/api.go#L172) | `91bc0a9482cb` |
| Replay | [Replay results](https://github.com/ethereum/go-ethereum/blob/91bc0a9482cbab7c2f05696eb73dd4b9a0fea5b1/internal/traceapi/api.go#L201) | `91bc0a9482cb` |
| Frames | [Call frames and precompiles](https://github.com/ethereum/go-ethereum/blob/91bc0a9482cbab7c2f05696eb73dd4b9a0fea5b1/eth/tracers/parity/tracer.go#L244) | `91bc0a9482cb` |
| Vm | [VM execution deltas](https://github.com/ethereum/go-ethereum/blob/91bc0a9482cbab7c2f05696eb73dd4b9a0fea5b1/eth/tracers/parity/tracer.go#L481) | `91bc0a9482cb` |
| State | [State differences](https://github.com/ethereum/go-ethereum/blob/91bc0a9482cbab7c2f05696eb73dd4b9a0fea5b1/eth/tracers/parity/tracer.go#L444) | `91bc0a9482cb` |

## Nethermind

| Area | Source | Revision |
| --- | --- | --- |
| Lookup | [Trace lookup](https://github.com/NethermindEth/nethermind/blob/7f868247be9f2284992a017705f336fb7a89e4a9/src/Nethermind/Nethermind.JsonRpc/Modules/Trace/TraceRpcModule.cs#L683) | `7f868247be9f` |
| Filter | [Address matching](https://github.com/NethermindEth/nethermind/blob/7f868247be9f2284992a017705f336fb7a89e4a9/src/Nethermind/Nethermind.JsonRpc/Modules/Trace/TxTraceFilter.cs#L67) | `7f868247be9f` |
| Call | [Call simulation](https://github.com/NethermindEth/nethermind/blob/7f868247be9f2284992a017705f336fb7a89e4a9/src/Nethermind/Nethermind.JsonRpc/Modules/Trace/TraceRpcModule.cs#L113) | `7f868247be9f` |
| Raw | [Signed transaction replay](https://github.com/NethermindEth/nethermind/blob/7f868247be9f2284992a017705f336fb7a89e4a9/src/Nethermind/Nethermind.JsonRpc/Modules/Trace/TraceRpcModule.cs#L298) | `7f868247be9f` |
| Replay | [Replay serialization](https://github.com/NethermindEth/nethermind/blob/7f868247be9f2284992a017705f336fb7a89e4a9/src/Nethermind/Nethermind.JsonRpc/Modules/Trace/ParityReplayEnvelopeWriter.cs#L27) | `7f868247be9f` |
| Frames | [Call frames and precompiles](https://github.com/NethermindEth/nethermind/blob/7f868247be9f2284992a017705f336fb7a89e4a9/src/Nethermind/Nethermind.Blockchain/Tracing/ParityStyle/ParityLikeTxTracer.cs#L513) | `7f868247be9f` |
| Vm | [VM step serialization](https://github.com/NethermindEth/nethermind/blob/7f868247be9f2284992a017705f336fb7a89e4a9/src/Nethermind/Nethermind.Blockchain/Tracing/ParityStyle/ParityVmOperationTraceConverter.cs#L181) | `7f868247be9f` |
| State | [Code and nonce state changes](https://github.com/NethermindEth/nethermind/blob/7f868247be9f2284992a017705f336fb7a89e4a9/src/Nethermind/Nethermind.Blockchain/Tracing/ParityStyle/ParityLikeTxTracer.cs#L455) | `7f868247be9f` |
| Bounds | [Filter range defaults](https://github.com/NethermindEth/nethermind/blob/7f868247be9f2284992a017705f336fb7a89e4a9/src/Nethermind/Nethermind.JsonRpc/Modules/Trace/TraceFilterForRpc.cs#L47) | `7f868247be9f` |
| Many | [Batched call block default](https://github.com/NethermindEth/nethermind/blob/7f868247be9f2284992a017705f336fb7a89e4a9/src/Nethermind/Nethermind.JsonRpc/Modules/Trace/TraceRpcModule.cs#L139) | `7f868247be9f` |
| Tags | [Filter tag lookup](https://github.com/NethermindEth/nethermind/blob/7f868247be9f2284992a017705f336fb7a89e4a9/src/Nethermind/Nethermind.JsonRpc/Modules/Trace/TraceRpcModule.cs#L472) | `7f868247be9f` |

## Reth

| Area | Source | Revision |
| --- | --- | --- |
| Lookup | [Trace lookup](https://github.com/paradigmxyz/reth/blob/e8dbfd2f01fdd05ecf721eb48ecb1f5c61280b16/crates/rpc/rpc/src/trace.rs#L246) | `e8dbfd2f01fd` |
| Filter | [Address filtering](https://github.com/paradigmxyz/reth/blob/e8dbfd2f01fdd05ecf721eb48ecb1f5c61280b16/crates/rpc/rpc/src/trace.rs#L393) | `e8dbfd2f01fd` |
| Call | [Call simulation](https://github.com/paradigmxyz/reth/blob/e8dbfd2f01fdd05ecf721eb48ecb1f5c61280b16/crates/rpc/rpc/src/trace.rs#L98) | `e8dbfd2f01fd` |
| Raw | [Signed transaction replay](https://github.com/paradigmxyz/reth/blob/e8dbfd2f01fdd05ecf721eb48ecb1f5c61280b16/crates/rpc/rpc/src/trace.rs#L123) | `e8dbfd2f01fd` |
| Replay | [Replay results](https://github.com/paradigmxyz/reth/blob/e8dbfd2f01fdd05ecf721eb48ecb1f5c61280b16/crates/rpc/rpc/src/trace.rs#L223) | `e8dbfd2f01fd` |
| Vm | [VM trace builder (evm2-inspectors 0.1.0 at 0a8a935c)](https://github.com/alloy-rs/evm2/blob/6ebb43443d0c93853dd94d1b9cfd6a5ee6a97e69/crates/inspectors/src/tracing/builder/parity.rs#L235) | `6ebb43443d0c` |
| State | [State-diff builder (evm2-inspectors 0.1.0 at 0a8a935c)](https://github.com/alloy-rs/evm2/blob/6ebb43443d0c93853dd94d1b9cfd6a5ee6a97e69/crates/inspectors/src/tracing/builder/parity.rs#L558) | `6ebb43443d0c` |
| Frames | [Precompile frame selection (evm2-inspectors 0.1.0 at 0a8a935c)](https://github.com/alloy-rs/evm2/blob/6ebb43443d0c93853dd94d1b9cfd6a5ee6a97e69/crates/inspectors/src/tracing/builder/parity.rs#L375) | `6ebb43443d0c` |
| Bounds | [Filter range defaults](https://github.com/paradigmxyz/reth/blob/e8dbfd2f01fdd05ecf721eb48ecb1f5c61280b16/crates/rpc/rpc/src/trace.rs#L416) | `e8dbfd2f01fd` |
| Many | [Batched call block default](https://github.com/paradigmxyz/reth/blob/e8dbfd2f01fdd05ecf721eb48ecb1f5c61280b16/crates/rpc/rpc/src/trace.rs#L165) | `e8dbfd2f01fd` |
| Tags | [Filter block-selector type](https://github.com/paradigmxyz/reth/blob/e8dbfd2f01fdd05ecf721eb48ecb1f5c61280b16/crates/rpc/rpc/src/trace.rs#L395) | `e8dbfd2f01fd` |

Reth’s and Anvil’s inspector links point into the `revm-inspectors` 0.43.0 dependency. File hashes and anchor text are retained in [the source catalog](../decisions/sources.json).
