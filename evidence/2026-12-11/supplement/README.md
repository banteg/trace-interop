# December 11 boundary checks

These ten runs reuse the [December 10 client lock](../../2026-12-10/eval/clients.lock.json)
and Hive `43ea47be` on Linux amd64. Each directory contains its own manifest, raw replies,
logs, checksums and summary. The [report lock](../../../reports.lock.json) combines them with
the original matrix. The numbers below include setup and control requests.

| Corpus | Builds | Exchanges | Independent check |
| --- | ---: | ---: | --- |
| [vm-edges](vm-edges/manifest.json) | 12 | 324 | Output windows, empty copies, repeated failed children, root precompiles and signed GASLIMIT |
| [rpc-limits](rpc-limits/manifest.json) | 12 | 96 | Signed GAS below, at and above a configured cap, and a 528 KiB CODECOPY delta |
| [pruned-long](pruned-long/manifest.json) | 9 | 135 | Old state unavailable at block 2, receipts retained, head 160 executable |
| [reinclude](reinclude/manifest.json) | 10 | 210 | Same transactions in two heads with different timestamps, then restoration |
| [amsterdam-signed](amsterdam-signed/manifest.json) | 10 | 240 | Seven signed executions with frame and step arithmetic |
| [transition](transition/manifest.json) | 12 | 240 | Withdrawal-funded spend, delegation, static calls and precompile failure |
| [activation](activation/manifest.json) | 10 | 70 | PUSH0 and Cancun precompile visibility across activation |
| [activation-osaka](activation-osaka/manifest.json) | 10 | 50 | Osaka precompile visibility and sibling paths |
| [pending-state](pending-state/manifest.json) | 10 | 150 | NUMBER and the pending transfer recipient’s balance in the same execution |
| [filter-tags](filter-tags/manifest.json) | 12 | 168 | Four permitted range tags against independent headers and transaction locations |
| Total | | 1,683 | |

All 1,683 exchanges were captured. The [chain A recapture](../recapture/README.md)
is counted separately. Nine builds completed the re-inclusion scenario. Nimbus
accepted restoration but still reported head B after 30 seconds. Its [run](reinclude/summary.json)
is excluded from verdicts. On the other builds both moving requests overlapped a forkchoice
write in all 18 trials. Six replies finished after the new head had also been observed.
These are timings at the simulator, with no instrumentation inside the client.

The largest new discrepancies have small reproductions.

- On both Besu builds, [block 3 alone](../../../reports/cases/transition/block-3.md) reads
  the 1 ETH credited in block 2. The [filter over 2–3](../../../reports/cases/transition/filter-credit.md)
  reads zero and the following spend loses its output.
- Both Nethermind builds report “Out of gas” for the [one-byte BLS call](../../../reports/cases/transition/builtin-halt.md)
  where the draft expects “Built-in failed”.
- Both pinned Reth builds execute [one gas over the configured cap](../../../reports/cases/rpc-limits/signed-above.md).
  The [separate follow-up](../reth-followup/README.md) checks the later nightly with #29128.
  Only Reth was configured with a 1 MiB response limit. Both Reth builds return a complete
  -32008 error. Nethermind also has the signed gas cap and rejects with -38026.
- In [pending calls](../../../reports/cases/pending-state/simulate/call.md) and
  [bundles](../../../reports/cases/pending-state/simulate/many.md) both Reth pins return
  NUMBER 49 with the old balance, even though both surrounding pending headers include
  the transfer. Geth returns 49 and 1 wei. Nimbus returns 48 and zero. Besu, Erigon
  and Nethermind reject pending, which the draft allows when it is unavailable.
  [Reth #27593 against its parent](../reth-pending/README.md) changes the balance
  from zero to 1 wei in all three simulation methods.
- Reth and Anvil reject all four permitted range tags. The other eight builds resolve
  them to the expected transaction inventories. [Finalized](../../../reports/cases/filter-tags/filter-finalized.md)
  is block 28 on the Hive clients and genesis on the Anvil replicas.

Reproduce a corpus on the [prepared Hive host](../../../docs/usage.md#run-the-matrix) in a new directory.

```sh
uv run trace-interop run --lock evidence/2026-12-10/eval/clients.lock.json \
  --corpus transition --output runs/transition
```
