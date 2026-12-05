# Client source guide

Entry points for reviewing the proposed changes. Links are pinned to the tested development revisions (or the experimental Geth fork), so line numbers remain stable. They identify relevant code, not necessarily the full fix.

## Anvil

| Area | Source | Revision |
| --- | --- | --- |
| Lookup | [Trace lookup](https://github.com/foundry-rs/foundry/blob/50d75f19dbd7ac88fba3013c93cf4e220b1aad6c/crates/anvil/src/eth/backend/mem/mod.rs#L4176) | `50d75f19dbd7` |
| Filter | [Address filtering](https://github.com/foundry-rs/foundry/blob/50d75f19dbd7ac88fba3013c93cf4e220b1aad6c/crates/anvil/src/eth/backend/mem/mod.rs#L4556) | `50d75f19dbd7` |
| Call | [Call simulation and trace types](https://github.com/foundry-rs/foundry/blob/50d75f19dbd7ac88fba3013c93cf4e220b1aad6c/crates/anvil/src/eth/api.rs#L1655) | `50d75f19dbd7` |
| Raw | [Signed transaction replay](https://github.com/foundry-rs/foundry/blob/50d75f19dbd7ac88fba3013c93cf4e220b1aad6c/crates/anvil/src/eth/backend/mem/mod.rs#L4327) | `50d75f19dbd7` |
| Replay | [Replay results](https://github.com/foundry-rs/foundry/blob/50d75f19dbd7ac88fba3013c93cf4e220b1aad6c/crates/anvil/src/eth/backend/mem/mod.rs#L4287) | `50d75f19dbd7` |
| Frames | [Mined-trace frame builder](https://github.com/foundry-rs/foundry/blob/5a99f1a851488fe26863505088e80183ad73cf07/crates/anvil/src/eth/backend/mem/storage.rs#L640) | `5a99f1a85148` |
| Vm | [VM trace builder (revm-inspectors 0.43.0)](https://github.com/paradigmxyz/revm-inspectors/blob/453c67d7ccdf51327c9e7687ac6ba0b8651e7f87/src/tracing/builder/parity.rs#L317) | `453c67d7ccdf` |
| State | [State-diff builder (revm-inspectors 0.43.0)](https://github.com/paradigmxyz/revm-inspectors/blob/453c67d7ccdf51327c9e7687ac6ba0b8651e7f87/src/tracing/builder/parity.rs#L509) | `453c67d7ccdf` |
| Bounds | [Filter range defaults](https://github.com/foundry-rs/foundry/blob/5a99f1a851488fe26863505088e80183ad73cf07/crates/anvil/src/eth/backend/mem/mod.rs#L4228) | `5a99f1a85148` |
| Many | [Batched call block default](https://github.com/foundry-rs/foundry/blob/5a99f1a851488fe26863505088e80183ad73cf07/crates/anvil/src/eth/api.rs#L4148) | `5a99f1a85148` |

## Besu

| Area | Source | Revision |
| --- | --- | --- |
| Lookup | [Trace lookup](https://github.com/besu-eth/besu/blob/f58f40e2095db8295b780f75e01aa2108716e5d9/ethereum/api/src/main/java/org/hyperledger/besu/ethereum/api/jsonrpc/internal/methods/TraceGet.java#L37) | `f58f40e2095d` |
| Filter | [Filter execution pipeline](https://github.com/besu-eth/besu/blob/f58f40e2095db8295b780f75e01aa2108716e5d9/ethereum/api/src/main/java/org/hyperledger/besu/ethereum/api/jsonrpc/internal/methods/TraceFilter.java#L209) | `f58f40e2095d` |
| Call | [Call simulation](https://github.com/besu-eth/besu/blob/f58f40e2095db8295b780f75e01aa2108716e5d9/ethereum/api/src/main/java/org/hyperledger/besu/ethereum/api/jsonrpc/internal/methods/AbstractTraceCall.java#L42) | `f58f40e2095d` |
| Raw | [Signed transaction replay](https://github.com/besu-eth/besu/blob/f58f40e2095db8295b780f75e01aa2108716e5d9/ethereum/api/src/main/java/org/hyperledger/besu/ethereum/api/jsonrpc/internal/methods/TraceRawTransaction.java#L48) | `f58f40e2095d` |
| Replay | [Block replay](https://github.com/besu-eth/besu/blob/f58f40e2095db8295b780f75e01aa2108716e5d9/ethereum/api/src/main/java/org/hyperledger/besu/ethereum/api/jsonrpc/internal/methods/TraceReplayBlockTransactions.java#L59) | `f58f40e2095d` |
| Frames | [Call-frame inclusion](https://github.com/besu-eth/besu/blob/f58f40e2095db8295b780f75e01aa2108716e5d9/ethereum/api/src/main/java/org/hyperledger/besu/ethereum/api/jsonrpc/internal/results/tracing/flat/FlatTraceGenerator.java#L318) | `f58f40e2095d` |
| Vm | [VM memory deltas](https://github.com/besu-eth/besu/blob/f58f40e2095db8295b780f75e01aa2108716e5d9/ethereum/api/src/main/java/org/hyperledger/besu/ethereum/api/jsonrpc/internal/results/tracing/vm/VmTraceGenerator.java#L234) | `f58f40e2095d` |
| Bounds | [Filter range defaults](https://github.com/besu-eth/besu/blob/f58f40e2095db8295b780f75e01aa2108716e5d9/ethereum/api/src/main/java/org/hyperledger/besu/ethereum/api/jsonrpc/internal/parameters/FilterParameter.java#L106) | `f58f40e2095d` |
| Many | [Batched call argument count](https://github.com/besu-eth/besu/blob/f9572aa82a2dadb3dd1b218d3ca97101540faf97/ethereum/api/src/main/java/org/hyperledger/besu/ethereum/api/jsonrpc/internal/methods/TraceCallMany.java#L92) | `f9572aa82a2d` |
| Tags | [Filter block-tag resolver](https://github.com/besu-eth/besu/blob/f58f40e2095db8295b780f75e01aa2108716e5d9/ethereum/api/src/main/java/org/hyperledger/besu/ethereum/api/jsonrpc/internal/methods/TraceFilter.java#L359) | `f58f40e2095d` |
| State | [State differences](https://github.com/besu-eth/besu/blob/f58f40e2095db8295b780f75e01aa2108716e5d9/ethereum/api/src/main/java/org/hyperledger/besu/ethereum/api/jsonrpc/internal/results/tracing/diff/StateTraceGenerator.java#L148) | `f58f40e2095d` |

## Erigon

| Area | Source | Revision |
| --- | --- | --- |
| Lookup | [Trace lookup](https://github.com/erigontech/erigon/blob/e26d9bd4056586e004488c31b561fb2663d46019/rpc/jsonrpc/trace_filtering.go#L135) | `e26d9bd40565` |
| Filter | [Address filtering](https://github.com/erigontech/erigon/blob/e26d9bd4056586e004488c31b561fb2663d46019/rpc/jsonrpc/trace_filtering.go#L311) | `e26d9bd40565` |
| Call | [Call simulation](https://github.com/erigontech/erigon/blob/e26d9bd4056586e004488c31b561fb2663d46019/rpc/jsonrpc/trace_adhoc.go#L1096) | `e26d9bd40565` |
| Raw | [Signed transaction replay](https://github.com/erigontech/erigon/blob/e91aca7f9bfd776d4986b770e3914fe0e997f383/rpc/jsonrpc/trace_adhoc.go#L1956) | `e91aca7f9bfd` |
| Replay | [Replay results](https://github.com/erigontech/erigon/blob/e26d9bd4056586e004488c31b561fb2663d46019/rpc/jsonrpc/trace_adhoc.go#L920) | `e26d9bd40565` |
| Frames | [Call frames and precompiles](https://github.com/erigontech/erigon/blob/e91aca7f9bfd776d4986b770e3914fe0e997f383/rpc/jsonrpc/trace_adhoc.go#L461) | `e91aca7f9bfd` |
| Vm | [VM execution deltas](https://github.com/erigontech/erigon/blob/e26d9bd4056586e004488c31b561fb2663d46019/rpc/jsonrpc/trace_adhoc.go#L577) | `e26d9bd40565` |
| State | [State differences](https://github.com/erigontech/erigon/blob/e91aca7f9bfd776d4986b770e3914fe0e997f383/rpc/jsonrpc/trace_adhoc.go#L943) | `e91aca7f9bfd` |
| Bounds | [Filter range defaults](https://github.com/erigontech/erigon/blob/e26d9bd4056586e004488c31b561fb2663d46019/rpc/jsonrpc/trace_filtering.go#L335) | `e26d9bd40565` |
| Many | [Batched call block default](https://github.com/erigontech/erigon/blob/e91aca7f9bfd776d4986b770e3914fe0e997f383/rpc/jsonrpc/trace_adhoc.go#L1521) | `e91aca7f9bfd` |
| Tags | [Filter pending-tag check](https://github.com/erigontech/erigon/blob/e26d9bd4056586e004488c31b561fb2663d46019/rpc/jsonrpc/trace_filtering.go#L312) | `e26d9bd40565` |

## Geth draft fork

| Area | Source | Revision |
| --- | --- | --- |
| Lookup | [Trace lookup](https://github.com/banteg/go-ethereum/blob/fa8ecb9242dda61858c44cf43c70d00548fbd7cd/eth/tracers/trace_namespace.go#L154) | `fa8ecb9242dd` |
| Filter | [Address filtering](https://github.com/banteg/go-ethereum/blob/fa8ecb9242dda61858c44cf43c70d00548fbd7cd/eth/tracers/trace_namespace.go#L187) | `fa8ecb9242dd` |
| Call | [Call simulation](https://github.com/banteg/go-ethereum/blob/fa8ecb9242dda61858c44cf43c70d00548fbd7cd/eth/tracers/trace_namespace.go#L53) | `fa8ecb9242dd` |
| Raw | [Signed transaction replay](https://github.com/banteg/go-ethereum/blob/fa8ecb9242dda61858c44cf43c70d00548fbd7cd/eth/tracers/trace_namespace.go#L98) | `fa8ecb9242dd` |
| Replay | [Replay results](https://github.com/banteg/go-ethereum/blob/fa8ecb9242dda61858c44cf43c70d00548fbd7cd/eth/tracers/trace_namespace.go#L123) | `fa8ecb9242dd` |
| Frames | [Call frames and precompiles](https://github.com/banteg/go-ethereum/blob/fa8ecb9242dda61858c44cf43c70d00548fbd7cd/eth/tracers/trace_capture.go#L123) | `fa8ecb9242dd` |
| Vm | [VM execution deltas](https://github.com/banteg/go-ethereum/blob/fa8ecb9242dda61858c44cf43c70d00548fbd7cd/eth/tracers/trace_capture.go#L264) | `fa8ecb9242dd` |
| State | [State differences](https://github.com/banteg/go-ethereum/blob/fa8ecb9242dda61858c44cf43c70d00548fbd7cd/eth/tracers/trace_capture.go#L233) | `fa8ecb9242dd` |

## Nethermind

| Area | Source | Revision |
| --- | --- | --- |
| Lookup | [Trace lookup](https://github.com/NethermindEth/nethermind/blob/641592d2b96fa1e2fa8e8a0b1761582a1728bd51/src/Nethermind/Nethermind.JsonRpc/Modules/Trace/TraceRpcModule.cs#L433) | `641592d2b96f` |
| Filter | [Address matching](https://github.com/NethermindEth/nethermind/blob/641592d2b96fa1e2fa8e8a0b1761582a1728bd51/src/Nethermind/Nethermind.JsonRpc/Modules/Trace/TxTraceFilter.cs#L56) | `641592d2b96f` |
| Call | [Call simulation](https://github.com/NethermindEth/nethermind/blob/e2f069a658b58798fba678444271ec99ff6ff3c7/src/Nethermind/Nethermind.JsonRpc/Modules/Trace/TraceRpcModule.cs#L113) | `e2f069a658b5` |
| Raw | [Signed transaction replay](https://github.com/NethermindEth/nethermind/blob/e2f069a658b58798fba678444271ec99ff6ff3c7/src/Nethermind/Nethermind.JsonRpc/Modules/Trace/TraceRpcModule.cs#L298) | `e2f069a658b5` |
| Replay | [Replay serialization](https://github.com/NethermindEth/nethermind/blob/e2f069a658b58798fba678444271ec99ff6ff3c7/src/Nethermind/Nethermind.JsonRpc/Modules/Trace/ParityReplayEnvelopeWriter.cs#L27) | `e2f069a658b5` |
| Frames | [Call frames and precompiles](https://github.com/NethermindEth/nethermind/blob/e2f069a658b58798fba678444271ec99ff6ff3c7/src/Nethermind/Nethermind.Blockchain/Tracing/ParityStyle/ParityLikeTxTracer.cs#L513) | `e2f069a658b5` |
| Vm | [VM step serialization](https://github.com/NethermindEth/nethermind/blob/e2f069a658b58798fba678444271ec99ff6ff3c7/src/Nethermind/Nethermind.Blockchain/Tracing/ParityStyle/ParityVmOperationTraceConverter.cs#L181) | `e2f069a658b5` |
| State | [Code and nonce state changes](https://github.com/NethermindEth/nethermind/blob/641592d2b96fa1e2fa8e8a0b1761582a1728bd51/src/Nethermind/Nethermind.Blockchain/Tracing/ParityStyle/ParityLikeTxTracer.cs#L362) | `641592d2b96f` |
| Bounds | [Filter range defaults](https://github.com/NethermindEth/nethermind/blob/641592d2b96fa1e2fa8e8a0b1761582a1728bd51/src/Nethermind/Nethermind.JsonRpc/Modules/Trace/TraceRpcModule.cs#L294) | `641592d2b96f` |
| Many | [Batched call block default](https://github.com/NethermindEth/nethermind/blob/e2f069a658b58798fba678444271ec99ff6ff3c7/src/Nethermind/Nethermind.JsonRpc/Modules/Trace/TraceRpcModule.cs#L139) | `e2f069a658b5` |
| Tags | [Filter tag lookup](https://github.com/NethermindEth/nethermind/blob/e2f069a658b58798fba678444271ec99ff6ff3c7/src/Nethermind/Nethermind.JsonRpc/Modules/Trace/TraceRpcModule.cs#L472) | `e2f069a658b5` |

## Reth

| Area | Source | Revision |
| --- | --- | --- |
| Lookup | [Trace lookup](https://github.com/paradigmxyz/reth/blob/7f5e740cf2e9bf83a4d9a3f48319df15aac5f89c/crates/rpc/rpc/src/trace.rs#L229) | `7f5e740cf2e9` |
| Filter | [Address filtering](https://github.com/paradigmxyz/reth/blob/7f5e740cf2e9bf83a4d9a3f48319df15aac5f89c/crates/rpc/rpc/src/trace.rs#L376) | `7f5e740cf2e9` |
| Call | [Call simulation](https://github.com/paradigmxyz/reth/blob/7f5e740cf2e9bf83a4d9a3f48319df15aac5f89c/crates/rpc/rpc/src/trace.rs#L93) | `7f5e740cf2e9` |
| Raw | [Signed transaction replay](https://github.com/paradigmxyz/reth/blob/7f5e740cf2e9bf83a4d9a3f48319df15aac5f89c/crates/rpc/rpc/src/trace.rs#L118) | `7f5e740cf2e9` |
| Replay | [Replay results](https://github.com/paradigmxyz/reth/blob/7f5e740cf2e9bf83a4d9a3f48319df15aac5f89c/crates/rpc/rpc/src/trace.rs#L206) | `7f5e740cf2e9` |
| Vm | [VM trace builder (revm-inspectors 0.43.0)](https://github.com/paradigmxyz/revm-inspectors/blob/453c67d7ccdf51327c9e7687ac6ba0b8651e7f87/src/tracing/builder/parity.rs#L317) | `453c67d7ccdf` |
| State | [State-diff builder (revm-inspectors 0.43.0)](https://github.com/paradigmxyz/revm-inspectors/blob/453c67d7ccdf51327c9e7687ac6ba0b8651e7f87/src/tracing/builder/parity.rs#L509) | `453c67d7ccdf` |
| Frames | [Precompile frame selection (revm-inspectors 0.43.0)](https://github.com/paradigmxyz/revm-inspectors/blob/453c67d7ccdf51327c9e7687ac6ba0b8651e7f87/src/tracing/mod.rs#L289) | `453c67d7ccdf` |
| Bounds | [Filter range defaults](https://github.com/paradigmxyz/reth/blob/58a51b3ee3f6714ded9207b244a273c8afb592fd/crates/rpc/rpc/src/trace.rs#L377) | `58a51b3ee3f6` |
| Many | [Batched call block default](https://github.com/paradigmxyz/reth/blob/58a51b3ee3f6714ded9207b244a273c8afb592fd/crates/rpc/rpc/src/trace.rs#L155) | `58a51b3ee3f6` |
| Tags | [Filter block-selector type](https://github.com/paradigmxyz/reth/blob/7f5e740cf2e9bf83a4d9a3f48319df15aac5f89c/crates/rpc/rpc/src/trace.rs#L378) | `7f5e740cf2e9` |

Reth’s and Anvil’s inspector links point into the `revm-inspectors` 0.43.0 dependency. File hashes and anchor text are retained in [the source catalog](../decisions/sources.json).
