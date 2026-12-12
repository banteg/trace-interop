# Reth call fees

The [parent and PR builds](clients.lock.json) isolate
[#27977](https://github.com/paradigmxyz/reth/pull/27977). The [third build](combined/clients.lock.json)
adds [#28773](https://github.com/paradigmxyz/reth/pull/28773) locally. All three
share the same Cargo lock, build flags and runtime image. Captures started on
December 11 UTC and the final replays finished on December 12.

| H15 checks | [Parent 3d9dbaec](https://github.com/paradigmxyz/reth/commit/3d9dbaec229181bfdab760b527f6ca59f7e2e19a) | [Priced calls 8ba3f508](https://github.com/banteg/reth/commit/8ba3f50846359996228f14f5c474463dd16599aa) | Both changes |
| --- | ---: | ---: | ---: |
| [Transfer and call tree](initial/manifest.json) | 0/2 | 2/2 | [2/2](combined/initial/manifest.json) |
| [Fee policy](fee-policy/manifest.json) | 240/752 | 672/752 | [752/752](combined/fee-policy/manifest.json) |
| [Paired cases, all H15 checks](fee-compat/manifest.json) | 88/256 | 224/256 | [256/256](combined/fee-compat/manifest.json) |
| Same pairs, method agreement alone | 248/256 | 256/256 | 256/256 |

A case passes when every applicable H15 check passes. Control requests are
excluded. No passing fee case regressed. Direct method agreement compares
`trace_call` and `eth_call` on identical arguments. Two methods can return
the same result and both violate the fee policy. Eight parent results lack
a root frame by request and remain inconclusive on the direct comparison.

The parent skips charging the price on a 21,000-gas transfer and a 151,147-gas
tree. The PR settles both. A focused capture now retains the corresponding
trace and VM selections for execution gas and the refund. The remaining
80 policy differences after #27977 concern underpriced legacy calls, mixed
bundles containing them and priority fees without an explicit fee cap.

## Local integration

Merging [e1ef36c5](https://github.com/paradigmxyz/reth/commit/e1ef36c59cdb6e8061435c8e6c58a57326a96a33)
into 8ba3f508 conflicts in `crates/rpc/rpc-convert/src/transaction.rs`. Keep
the #28773 EIP-7702 branch that rejects simultaneous blob hashes. Pass the
requested `max_fee_per_gas` to `TxEip7702` as in #27977. The resulting Git tree
is `494eeec88fa420eca725ae899d9c38cb7c4e3c4c`. This is a local integration
experiment. On this tree `cargo test --locked --lib -p reth-rpc -p reth-rpc-convert`
passed 251 RPC tests and nine conversion tests. Neither PR is counted as merged
or released.

The combined [Prague run](combined/probes-prague/manifest.json) adds 52 exchanges
for authorization lists, blobs and fee fields. Its 13 H14 cases and 10 H15 cases
agree. These counts overlap. The [initial VM trace](combined/initial/observations.json.gz)
still reports a CREATE cost of 32,002 at PC 328 on every build. The omitted
forwarded gas is tracked independently in [evm2 #876](https://github.com/alloy-rs/evm2/pull/876).

## Reproduction

Use the [same non-JIT build procedure](../reth-pending/README.md#build-comparison)
and a fresh local image lock for each comparison. All exchanges completed
with eligible setups. The [regression tests](../../../tests/test_boundaries.py)
recalculate the counts offline. These builds stay outside the [report lock](../../../reports.lock.json).

```sh
uv run trace-interop run --lock runs/fees.lock.json --corpus initial \
  --case '^(call-transfer-stateDiff|call-tree-stateDiff-priced)$' --output runs/initial
uv run trace-interop run --lock runs/fees.lock.json --corpus fee-policy --output runs/fee-policy
uv run trace-interop run --lock runs/fees.lock.json --corpus fee-compat --output runs/fee-compat
uv run trace-interop run --lock runs/combined.lock.json --corpus probes-prague \
  --case '^(field-authorization|combo-auth-|combo-blob-|blob-fee-)' --output runs/probes-prague
```
