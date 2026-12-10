# Client source guide

Entry points for reviewing the proposed changes. Links are pinned to the tested development revisions (master for Geth and Nimbus), so line numbers remain stable. They identify relevant code, not necessarily the full fix.

## Anvil

| Area | Source | Revision |
| --- | --- | --- |
| Lookup | [Trace lookup](https://github.com/foundry-rs/foundry/blob/ebcdcce9ad70e8d9aa62ec99847d4d4d4cb2fd77/crates/anvil/src/eth/backend/mem/mod.rs#L4454) | `ebcdcce9ad70` |
| Filter | [Address filtering](https://github.com/foundry-rs/foundry/blob/ebcdcce9ad70e8d9aa62ec99847d4d4d4cb2fd77/crates/anvil/src/eth/backend/mem/mod.rs#L4870) | `ebcdcce9ad70` |
| Call | [Call simulation and trace types](https://github.com/foundry-rs/foundry/blob/ebcdcce9ad70e8d9aa62ec99847d4d4d4cb2fd77/crates/anvil/src/eth/api.rs#L1669) | `ebcdcce9ad70` |
| Raw | [Signed transaction replay](https://github.com/foundry-rs/foundry/blob/ebcdcce9ad70e8d9aa62ec99847d4d4d4cb2fd77/crates/anvil/src/eth/backend/mem/mod.rs#L4607) | `ebcdcce9ad70` |
| Replay | [Replay results](https://github.com/foundry-rs/foundry/blob/ebcdcce9ad70e8d9aa62ec99847d4d4d4cb2fd77/crates/anvil/src/eth/backend/mem/mod.rs#L4565) | `ebcdcce9ad70` |
| Frames | [Mined-trace frame builder](https://github.com/foundry-rs/foundry/blob/ebcdcce9ad70e8d9aa62ec99847d4d4d4cb2fd77/crates/anvil/src/eth/backend/mem/storage.rs#L687) | `ebcdcce9ad70` |
| Vm | [VM trace builder (evm2-inspectors 0.1.0 at 35aa3280)](https://github.com/alloy-rs/evm2/blob/6ebb43443d0c93853dd94d1b9cfd6a5ee6a97e69/crates/inspectors/src/tracing/builder/parity.rs#L235) | `6ebb43443d0c` |
| State | [State-diff builder (evm2-inspectors 0.1.0 at 35aa3280)](https://github.com/alloy-rs/evm2/blob/6ebb43443d0c93853dd94d1b9cfd6a5ee6a97e69/crates/inspectors/src/tracing/builder/parity.rs#L558) | `6ebb43443d0c` |
| Bounds | [Filter range defaults](https://github.com/foundry-rs/foundry/blob/ebcdcce9ad70e8d9aa62ec99847d4d4d4cb2fd77/crates/anvil/src/eth/backend/mem/mod.rs#L4919) | `ebcdcce9ad70` |
| Many | [Batched call block default](https://github.com/foundry-rs/foundry/blob/ebcdcce9ad70e8d9aa62ec99847d4d4d4cb2fd77/crates/anvil/src/eth/api.rs#L4540) | `ebcdcce9ad70` |

## Besu

| Area | Source | Revision |
| --- | --- | --- |
| Lookup | [Trace lookup](https://github.com/besu-eth/besu/blob/af034515666c69744ad34bdfff7d0adf643ee8b5/ethereum/api/src/main/java/org/hyperledger/besu/ethereum/api/jsonrpc/internal/methods/TraceGet.java#L37) | `af034515666c` |
| Filter | [Filter execution pipeline](https://github.com/besu-eth/besu/blob/af034515666c69744ad34bdfff7d0adf643ee8b5/ethereum/api/src/main/java/org/hyperledger/besu/ethereum/api/jsonrpc/internal/methods/TraceFilter.java#L209) | `af034515666c` |
| Call | [Call simulation](https://github.com/besu-eth/besu/blob/af034515666c69744ad34bdfff7d0adf643ee8b5/ethereum/api/src/main/java/org/hyperledger/besu/ethereum/api/jsonrpc/internal/methods/AbstractTraceCall.java#L42) | `af034515666c` |
| Raw | [Signed transaction replay](https://github.com/besu-eth/besu/blob/af034515666c69744ad34bdfff7d0adf643ee8b5/ethereum/api/src/main/java/org/hyperledger/besu/ethereum/api/jsonrpc/internal/methods/TraceRawTransaction.java#L48) | `af034515666c` |
| Replay | [Block replay](https://github.com/besu-eth/besu/blob/af034515666c69744ad34bdfff7d0adf643ee8b5/ethereum/api/src/main/java/org/hyperledger/besu/ethereum/api/jsonrpc/internal/methods/TraceReplayBlockTransactions.java#L59) | `af034515666c` |
| Frames | [Call-frame inclusion](https://github.com/besu-eth/besu/blob/af034515666c69744ad34bdfff7d0adf643ee8b5/ethereum/api/src/main/java/org/hyperledger/besu/ethereum/api/jsonrpc/internal/results/tracing/flat/FlatTraceGenerator.java#L365) | `af034515666c` |
| Vm | [VM memory deltas](https://github.com/besu-eth/besu/blob/af034515666c69744ad34bdfff7d0adf643ee8b5/ethereum/api/src/main/java/org/hyperledger/besu/ethereum/api/jsonrpc/internal/results/tracing/vm/VmTraceGenerator.java#L268) | `af034515666c` |
| Bounds | [Filter range defaults](https://github.com/besu-eth/besu/blob/af034515666c69744ad34bdfff7d0adf643ee8b5/ethereum/api/src/main/java/org/hyperledger/besu/ethereum/api/jsonrpc/internal/parameters/FilterParameter.java#L106) | `af034515666c` |
| Many | [Batched call argument count](https://github.com/besu-eth/besu/blob/af034515666c69744ad34bdfff7d0adf643ee8b5/ethereum/api/src/main/java/org/hyperledger/besu/ethereum/api/jsonrpc/internal/methods/TraceCallMany.java#L98) | `af034515666c` |
| Tags | [Filter block-tag resolver](https://github.com/besu-eth/besu/blob/af034515666c69744ad34bdfff7d0adf643ee8b5/ethereum/api/src/main/java/org/hyperledger/besu/ethereum/api/jsonrpc/internal/methods/TraceFilter.java#L359) | `af034515666c` |
| State | [State differences](https://github.com/besu-eth/besu/blob/af034515666c69744ad34bdfff7d0adf643ee8b5/ethereum/api/src/main/java/org/hyperledger/besu/ethereum/api/jsonrpc/internal/results/tracing/diff/StateTraceGenerator.java#L148) | `af034515666c` |

## Erigon

| Area | Source | Revision |
| --- | --- | --- |
| Lookup | [Trace lookup](https://github.com/erigontech/erigon/blob/6eb5bc7c15794e0dc2230059f2b03ae5c0e8e8c8/rpc/jsonrpc/trace_filtering.go#L134) | `6eb5bc7c1579` |
| Filter | [Address filtering](https://github.com/erigontech/erigon/blob/6eb5bc7c15794e0dc2230059f2b03ae5c0e8e8c8/rpc/jsonrpc/trace_filtering.go#L303) | `6eb5bc7c1579` |
| Call | [Call simulation](https://github.com/erigontech/erigon/blob/6eb5bc7c15794e0dc2230059f2b03ae5c0e8e8c8/rpc/jsonrpc/trace_adhoc.go#L1341) | `6eb5bc7c1579` |
| Raw | [Signed transaction replay](https://github.com/erigontech/erigon/blob/6eb5bc7c15794e0dc2230059f2b03ae5c0e8e8c8/rpc/jsonrpc/trace_adhoc.go#L2003) | `6eb5bc7c1579` |
| Replay | [Replay results](https://github.com/erigontech/erigon/blob/6eb5bc7c15794e0dc2230059f2b03ae5c0e8e8c8/rpc/jsonrpc/trace_adhoc.go#L1178) | `6eb5bc7c1579` |
| Frames | [Call frames and precompiles](https://github.com/erigontech/erigon/blob/6eb5bc7c15794e0dc2230059f2b03ae5c0e8e8c8/rpc/jsonrpc/trace_adhoc.go#L536) | `6eb5bc7c1579` |
| Vm | [VM execution deltas](https://github.com/erigontech/erigon/blob/6eb5bc7c15794e0dc2230059f2b03ae5c0e8e8c8/rpc/jsonrpc/trace_adhoc.go#L799) | `6eb5bc7c1579` |
| State | [State differences](https://github.com/erigontech/erigon/blob/6eb5bc7c15794e0dc2230059f2b03ae5c0e8e8c8/rpc/jsonrpc/trace_adhoc.go#L1020) | `6eb5bc7c1579` |
| Bounds | [Filter range defaults](https://github.com/erigontech/erigon/blob/6eb5bc7c15794e0dc2230059f2b03ae5c0e8e8c8/rpc/jsonrpc/trace_filtering.go#L329) | `6eb5bc7c1579` |
| Many | [Batched call block default](https://github.com/erigontech/erigon/blob/6eb5bc7c15794e0dc2230059f2b03ae5c0e8e8c8/rpc/jsonrpc/trace_adhoc.go#L1567) | `6eb5bc7c1579` |
| Tags | [Filter pending-tag check](https://github.com/erigontech/erigon/blob/6eb5bc7c15794e0dc2230059f2b03ae5c0e8e8c8/rpc/jsonrpc/trace_filtering.go#L309) | `6eb5bc7c1579` |

## Geth

| Area | Source | Revision |
| --- | --- | --- |
| Lookup | [Trace lookup](https://github.com/ethereum/go-ethereum/blob/a136837b399c6a120d2c36a6d486a33603493ead/internal/traceapi/api.go#L232) | `a136837b399c` |
| Filter | [Address filtering](https://github.com/ethereum/go-ethereum/blob/a136837b399c6a120d2c36a6d486a33603493ead/internal/traceapi/api.go#L265) | `a136837b399c` |
| Call | [Call simulation](https://github.com/ethereum/go-ethereum/blob/a136837b399c6a120d2c36a6d486a33603493ead/internal/traceapi/api.go#L119) | `a136837b399c` |
| Raw | [Signed transaction replay](https://github.com/ethereum/go-ethereum/blob/a136837b399c6a120d2c36a6d486a33603493ead/internal/traceapi/api.go#L172) | `a136837b399c` |
| Replay | [Replay results](https://github.com/ethereum/go-ethereum/blob/a136837b399c6a120d2c36a6d486a33603493ead/internal/traceapi/api.go#L201) | `a136837b399c` |
| Frames | [Call frames and precompiles](https://github.com/ethereum/go-ethereum/blob/a136837b399c6a120d2c36a6d486a33603493ead/eth/tracers/parity/tracer.go#L244) | `a136837b399c` |
| Vm | [VM execution deltas](https://github.com/ethereum/go-ethereum/blob/a136837b399c6a120d2c36a6d486a33603493ead/eth/tracers/parity/tracer.go#L484) | `a136837b399c` |
| State | [State differences](https://github.com/ethereum/go-ethereum/blob/a136837b399c6a120d2c36a6d486a33603493ead/eth/tracers/parity/tracer.go#L447) | `a136837b399c` |

## Nethermind

| Area | Source | Revision |
| --- | --- | --- |
| Lookup | [Trace lookup](https://github.com/NethermindEth/nethermind/blob/167b641fb469d55589d2830b1e15e1a94a9d7e75/src/Nethermind/Nethermind.JsonRpc/Modules/Trace/TraceRpcModule.cs#L683) | `167b641fb469` |
| Filter | [Address matching](https://github.com/NethermindEth/nethermind/blob/167b641fb469d55589d2830b1e15e1a94a9d7e75/src/Nethermind/Nethermind.JsonRpc/Modules/Trace/TxTraceFilter.cs#L67) | `167b641fb469` |
| Call | [Call simulation](https://github.com/NethermindEth/nethermind/blob/167b641fb469d55589d2830b1e15e1a94a9d7e75/src/Nethermind/Nethermind.JsonRpc/Modules/Trace/TraceRpcModule.cs#L113) | `167b641fb469` |
| Raw | [Signed transaction replay](https://github.com/NethermindEth/nethermind/blob/167b641fb469d55589d2830b1e15e1a94a9d7e75/src/Nethermind/Nethermind.JsonRpc/Modules/Trace/TraceRpcModule.cs#L298) | `167b641fb469` |
| Replay | [Replay serialization](https://github.com/NethermindEth/nethermind/blob/167b641fb469d55589d2830b1e15e1a94a9d7e75/src/Nethermind/Nethermind.JsonRpc/Modules/Trace/ParityReplayEnvelopeWriter.cs#L27) | `167b641fb469` |
| Frames | [Call frames and precompiles](https://github.com/NethermindEth/nethermind/blob/167b641fb469d55589d2830b1e15e1a94a9d7e75/src/Nethermind/Nethermind.Blockchain/Tracing/ParityStyle/ParityLikeTxTracer.cs#L513) | `167b641fb469` |
| Vm | [VM step serialization](https://github.com/NethermindEth/nethermind/blob/167b641fb469d55589d2830b1e15e1a94a9d7e75/src/Nethermind/Nethermind.Blockchain/Tracing/ParityStyle/ParityVmOperationTraceConverter.cs#L181) | `167b641fb469` |
| State | [Code and nonce state changes](https://github.com/NethermindEth/nethermind/blob/167b641fb469d55589d2830b1e15e1a94a9d7e75/src/Nethermind/Nethermind.Blockchain/Tracing/ParityStyle/ParityLikeTxTracer.cs#L455) | `167b641fb469` |
| Bounds | [Filter range defaults](https://github.com/NethermindEth/nethermind/blob/167b641fb469d55589d2830b1e15e1a94a9d7e75/src/Nethermind/Nethermind.JsonRpc/Modules/Trace/TraceFilterForRpc.cs#L47) | `167b641fb469` |
| Many | [Batched call block default](https://github.com/NethermindEth/nethermind/blob/167b641fb469d55589d2830b1e15e1a94a9d7e75/src/Nethermind/Nethermind.JsonRpc/Modules/Trace/TraceRpcModule.cs#L139) | `167b641fb469` |
| Tags | [Filter tag lookup](https://github.com/NethermindEth/nethermind/blob/167b641fb469d55589d2830b1e15e1a94a9d7e75/src/Nethermind/Nethermind.JsonRpc/Modules/Trace/TraceRpcModule.cs#L472) | `167b641fb469` |

## Nimbus

| Area | Source | Revision |
| --- | --- | --- |
| Lookup | [Trace lookup](https://github.com/status-im/nimbus-eth1/blob/e2f4acfeb61cd8d995e7a907de9774ea1b5b8f44/execution_chain/rpc/trace.nim#L487) | `e2f4acfeb61c` |
| Filter | [Address filtering](https://github.com/status-im/nimbus-eth1/blob/e2f4acfeb61cd8d995e7a907de9774ea1b5b8f44/execution_chain/rpc/trace.nim#L96) | `e2f4acfeb61c` |
| Call | [Call simulation](https://github.com/status-im/nimbus-eth1/blob/e2f4acfeb61cd8d995e7a907de9774ea1b5b8f44/execution_chain/rpc/trace.nim#L382) | `e2f4acfeb61c` |
| Raw | [Signed transaction replay](https://github.com/status-im/nimbus-eth1/blob/e2f4acfeb61cd8d995e7a907de9774ea1b5b8f44/execution_chain/rpc/trace.nim#L575) | `e2f4acfeb61c` |
| Replay | [Replay results](https://github.com/status-im/nimbus-eth1/blob/e2f4acfeb61cd8d995e7a907de9774ea1b5b8f44/execution_chain/rpc/trace.nim#L304) | `e2f4acfeb61c` |
| Frames | [Call frames and precompiles](https://github.com/status-im/nimbus-eth1/blob/e2f4acfeb61cd8d995e7a907de9774ea1b5b8f44/execution_chain/evm/tracer/parity_tracer.nim#L272) | `e2f4acfeb61c` |
| Vm | [VM execution deltas](https://github.com/status-im/nimbus-eth1/blob/e2f4acfeb61cd8d995e7a907de9774ea1b5b8f44/execution_chain/evm/tracer/parity_tracer.nim#L332) | `e2f4acfeb61c` |
| State | [State differences](https://github.com/status-im/nimbus-eth1/blob/e2f4acfeb61cd8d995e7a907de9774ea1b5b8f44/execution_chain/evm/tracer/parity_tracer.nim#L531) | `e2f4acfeb61c` |

## Reth

| Area | Source | Revision |
| --- | --- | --- |
| Lookup | [Trace lookup](https://github.com/paradigmxyz/reth/blob/94cda3c9c353696cee0f924874681818088a494b/crates/rpc/rpc/src/trace.rs#L246) | `94cda3c9c353` |
| Filter | [Address filtering](https://github.com/paradigmxyz/reth/blob/94cda3c9c353696cee0f924874681818088a494b/crates/rpc/rpc/src/trace.rs#L393) | `94cda3c9c353` |
| Call | [Call simulation](https://github.com/paradigmxyz/reth/blob/94cda3c9c353696cee0f924874681818088a494b/crates/rpc/rpc/src/trace.rs#L98) | `94cda3c9c353` |
| Raw | [Signed transaction replay](https://github.com/paradigmxyz/reth/blob/94cda3c9c353696cee0f924874681818088a494b/crates/rpc/rpc/src/trace.rs#L123) | `94cda3c9c353` |
| Replay | [Replay results](https://github.com/paradigmxyz/reth/blob/94cda3c9c353696cee0f924874681818088a494b/crates/rpc/rpc/src/trace.rs#L223) | `94cda3c9c353` |
| Vm | [VM trace builder (evm2-inspectors 0.1.0 at 0a8a935c)](https://github.com/alloy-rs/evm2/blob/6ebb43443d0c93853dd94d1b9cfd6a5ee6a97e69/crates/inspectors/src/tracing/builder/parity.rs#L235) | `6ebb43443d0c` |
| State | [State-diff builder (evm2-inspectors 0.1.0 at 0a8a935c)](https://github.com/alloy-rs/evm2/blob/6ebb43443d0c93853dd94d1b9cfd6a5ee6a97e69/crates/inspectors/src/tracing/builder/parity.rs#L558) | `6ebb43443d0c` |
| Frames | [Precompile frame selection (evm2-inspectors 0.1.0 at 0a8a935c)](https://github.com/alloy-rs/evm2/blob/6ebb43443d0c93853dd94d1b9cfd6a5ee6a97e69/crates/inspectors/src/tracing/builder/parity.rs#L375) | `6ebb43443d0c` |
| Bounds | [Filter range defaults](https://github.com/paradigmxyz/reth/blob/94cda3c9c353696cee0f924874681818088a494b/crates/rpc/rpc/src/trace.rs#L416) | `94cda3c9c353` |
| Many | [Batched call block default](https://github.com/paradigmxyz/reth/blob/94cda3c9c353696cee0f924874681818088a494b/crates/rpc/rpc/src/trace.rs#L165) | `94cda3c9c353` |
| Tags | [Filter block-selector type](https://github.com/paradigmxyz/reth/blob/94cda3c9c353696cee0f924874681818088a494b/crates/rpc/rpc/src/trace.rs#L395) | `94cda3c9c353` |

Reth’s and Anvil’s inspector links point into the `revm-inspectors` 0.43.0 dependency. File hashes and anchor text are retained in [the source catalog](../decisions/sources.json).
