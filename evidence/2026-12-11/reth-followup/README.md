# Reth signed gas cap after #29128

The [December 11 nightly](clients.lock.json) identifies itself as
[5c8bdf2a](https://github.com/paradigmxyz/reth/commit/5c8bdf2a08f2020a77ebc4708eebbc760bee24c6).
It includes [#29128](https://github.com/paradigmxyz/reth/pull/29128)
([merge to build](https://github.com/paradigmxyz/reth/compare/8252e1fd7f22bd111d8af1391350c4b127b75e06...5c8bdf2a08f2020a77ebc4708eebbc760bee24c6)).
The [eight exchanges](rpc-limits/summary.json) comprise five probes and three controls.
The [manifest](rpc-limits/manifest.json) records a 2,000,000 gas limit and 1 MiB response limit.
The [wire replies](rpc-limits/observations.json.gz) and [checksums](rpc-limits/checksums.json) are retained.

| Signed gas | Reth 2.12.1 and December 10 nightly | December 11 nightly |
| ---: | --- | --- |
| 1,999,999 | Executes with the signed budget | Executes with the signed budget |
| 2,000,000 | Executes with the signed budget | Executes with the signed budget |
| 2,000,001 | Executes despite the cap | Rejects with -32000, “intrinsic gas too high” |

The new build enforces the cap. The message still makes a server limit sound like a defect in
the transaction. The draft recommends -38026. The 4 KiB control succeeds and the 528 KiB
CODECOPY delta produces a complete -32008 response, as it does on both earlier builds.

This is a focused check with a different image. The [matrix comparison](../supplement/rpc-limits/manifest.json)
and [report selection](../../../reports.lock.json) keep the December 10 pins. Reproduce from
the repository root with a new output directory.

```sh
uv run trace-interop run --corpus rpc-limits \
  --lock evidence/2026-12-11/reth-followup/clients.lock.json \
  --output runs/reth-gas-cap
```
