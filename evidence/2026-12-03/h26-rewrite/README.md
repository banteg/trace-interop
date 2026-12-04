# H26 deleted storage — 2026-12-03

A focused recapture of `probes-forks` that adds `many-rewrite-delete-storage`. It runs with the
[2026-11-25 eval](../../2026-11-25/eval/README.md)'s [build lock](../../2026-11-25/eval/clients.lock.json)
(`trace_interop run --lock`), so every build is that matrix's image. It resends every request of that matrix's
`probes-forks` run, so [reports.lock.json](../../../reports.lock.json) selects it in place of that run. Captured
on Fedora from harness commit `2b08a1eb`.

[probes-forks](probes-forks/summary.json) is complete: **666 responses**, and every build passed the setup
controls.

## Probe

execution-apis#895 requires `storage: {}` for a deleted account, since deletion wipes every slot. Its Hive fixture
`trace-call-many-selfdestruct-storage` failed on Nethermind master, which listed a slot as `*` to zero, while
`many-write-delete-storage` passed in every build. The difference is which call wrote the slot:

- `many-write-delete-storage` (unchanged): before Cancun, a `trace_callMany` item deploys a contract, the next item
  writes 42 to slot zero, and the last item self-destructs it.
- `many-rewrite-delete-storage`: the same bundle, but the self-destructing call first writes 7 to slot zero.

## Findings

| Builds | Slot written by an earlier item | Slot rewritten by the deleting call |
| --- | --- | --- |
| Besu, Erigon, Reth (both builds each), Geth draft | `{}` | `{}` |
| Nethermind 2.2.2 and 2.4.0-preview | `{}` | slot zero `*` from `0x2a` to `0x0` |

Nethermind lists the slots the deleting call itself wrote, compared with their value before that call, and so
reports an account that is absent afterwards with a `*` change (NethermindEth/nethermind#16624). H26 now differs
in both Nethermind builds.
