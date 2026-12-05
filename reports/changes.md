# Changes since the previous matrix

[All reports](README.md) · [Test status key](technical.md#test-status-key)

Captured check verdicts per decision and build: the current matrix (builds checked at **2026-11-25T15:07:31.009461+00:00**, [preflight](../evidence/2026-11-25/eval/preflight.json)) against the previous one (checked at **2026-11-09T13:27:57.706035+00:00**, [preflight](../evidence/2026-11-09/eval/preflight.json)). The same code, ledger, corpus expectations and pinned draft assess both, so a change comes from the captured builds and evidence, not from a reassessment. Each change names its cause: **client build** when the verdict differs on the cases both matrices captured, **test coverage** when it differs only through cases one of them did not capture, and **same build** when an unchanged build answered a shared case differently. Builds are paired by client and update channel. Submitted-fix markers (🛠️) are not compared; see [client fixes](../docs/client-fixes.md).

## Builds

| Client | Previous | Current | Change |
| --- | --- | --- | --- |
| Anvil stable | 1.9.0 · 6056c584 | 1.10.0 · 083e2299 | Updated |
| Anvil dev | 1.9.1-nightly · 6165f031 | 1.10.1-nightly · 50d75f19 | Updated |
| Besu stable | 26.11.0 · 0e595f9e | 26.11.2 · 09b9e94d | Updated |
| Besu dev | 26.11-develop · 3f41096a | 26.11-develop · f58f40e2 | Updated |
| Erigon stable | 3.8.1 · cf6f1413 | 3.8.2 · 8a3f3b2c | Updated |
| Erigon dev | 3.9.0-dev · cf91acee | 3.9.0-dev · e91aca7f | Updated |
| Geth draft fork | 1.17.11-unstable · e487da1e | 1.17.11-unstable · edbd5f17 | Updated |
| Nethermind stable | 2.2.2 · be201120 | 2.2.2 · be201120 | Unchanged |
| Nethermind dev | 2.3.0-preview · 4079edfa | 2.4.0-preview · e2f069a6 | Updated |
| Reth stable | 2.10.1 · 58ebce14 | 2.11.0 · b9abbcc1 | Updated |
| Reth dev | 2.10.1 · 5efe80f5 | 2.11.0 · 7f5e740c | Updated |

## Verdict changes

50 verdicts changed for 6 clients: 33 by client build, 17 by test coverage.

### [Anvil](clients/anvil.md)

| Decision | Build | Previous | Current | Cause |
| --- | --- | --- | --- | --- |
| [H04 · Empty address lists](decisions/H04.md) | Anvil stable | ⚠️ Differs | ✅ Checked cases agree | Client build |
| [H15 · Unsigned simulation fees and block environment](decisions/H15.md) | Anvil stable | 🟡 Partially assessed | ✅ Checked cases agree | Test coverage |
| [H20 · vmTrace step timing and deltas](decisions/H20.md) | Anvil stable | 🟡 Partially assessed | ⚠️ Differs | Client build |
| [H23 · Special-action address matching](decisions/H23.md) | Anvil stable | ⚠️ Differs | 🟡 Partially assessed | Client build |
| [H26 · Account deletion across Cancun](decisions/H26.md) | Anvil stable | ⚠️ Differs | 🟡 Partially assessed | Client build |
| [H04 · Empty address lists](decisions/H04.md) | Anvil dev | ⚠️ Differs | ✅ Checked cases agree | Client build |
| [H15 · Unsigned simulation fees and block environment](decisions/H15.md) | Anvil dev | 🟡 Partially assessed | ✅ Checked cases agree | Test coverage |
| [H20 · vmTrace step timing and deltas](decisions/H20.md) | Anvil dev | 🟡 Partially assessed | ⚠️ Differs | Client build |
| [H23 · Special-action address matching](decisions/H23.md) | Anvil dev | ⚠️ Differs | 🟡 Partially assessed | Client build |
| [H26 · Account deletion across Cancun](decisions/H26.md) | Anvil dev | ⚠️ Differs | 🟡 Partially assessed | Client build |

### [Besu](clients/besu.md)

| Decision | Build | Previous | Current | Cause |
| --- | --- | --- | --- | --- |
| [H01 · Method coverage](decisions/H01.md) | Besu stable | ⛔ Method unavailable | ✅ Checked cases agree | Client build |
| [H07 · Replay transactionHash field](decisions/H07.md) | Besu stable | 🟡 Partially assessed | ✅ Checked cases agree | Client build |
| [H08 · Empty output and unrequested components](decisions/H08.md) | Besu stable | 🟡 Partially assessed | ✅ Checked cases agree | Client build |
| [H10 · Creation result field names](decisions/H10.md) | Besu stable | ⚠️ Differs | ✅ Checked cases agree | Client build |
| [H13 · Signed transaction execution validity](decisions/H13.md) | Besu stable | ⚠️ Differs | ✅ Checked cases agree | Client build |
| [H15 · Unsigned simulation fees and block environment](decisions/H15.md) | Besu stable | 🟡 Partially assessed | ⚠️ Differs | Test coverage |
| [H17 · New-account stateDiff encoding](decisions/H17.md) | Besu stable | 🟡 Partially assessed | ✅ Checked cases agree | Client build |
| [H18 · EIP-7702 code changes in stateDiff](decisions/H18.md) | Besu stable | 🟡 Partially assessed | ✅ Checked cases agree | Client build |
| [H19 · vmTrace executing bytecode](decisions/H19.md) | Besu stable | 🟡 Partially assessed | ✅ Checked cases agree | Client build |
| [H22 · Precompile return bytes](decisions/H22.md) | Besu stable | ⚠️ Differs | ✅ Checked cases agree | Client build |
| [H24 · Sibling failure isolation](decisions/H24.md) | Besu stable | ⚠️ Differs | ✅ Checked cases agree | Client build |
| [H26 · Account deletion across Cancun](decisions/H26.md) | Besu stable | ⚠️ Differs | ✅ Checked cases agree | Client build |
| [H32 · Trace block tags and pending state](decisions/H32.md) | Besu stable | ⚠️ Differs | ✅ Checked cases agree | Client build |
| [H10 · Creation result field names](decisions/H10.md) | Besu dev | ⚠️ Differs | ✅ Checked cases agree | Client build |
| [H13 · Signed transaction execution validity](decisions/H13.md) | Besu dev | ⚠️ Differs | ✅ Checked cases agree | Client build |
| [H14 · Invalid parameters and rejected calls](decisions/H14.md) | Besu dev | 🟡 Partially assessed | ✅ Checked cases agree | Test coverage |
| [H17 · New-account stateDiff encoding](decisions/H17.md) | Besu dev | 🟡 Partially assessed | ✅ Checked cases agree | Client build |
| [H22 · Precompile return bytes](decisions/H22.md) | Besu dev | ⚠️ Differs | ✅ Checked cases agree | Client build |
| [H24 · Sibling failure isolation](decisions/H24.md) | Besu dev | ⚠️ Differs | ✅ Checked cases agree | Client build |
| [H26 · Account deletion across Cancun](decisions/H26.md) | Besu dev | ⚠️ Differs | ✅ Checked cases agree | Client build |

### [Erigon](clients/erigon.md)

| Decision | Build | Previous | Current | Cause |
| --- | --- | --- | --- | --- |
| [H05 · Post-merge reward records](decisions/H05.md) | Erigon stable | ⚠️ Differs | ✅ Checked cases agree | Client build |
| [H06 · Missing transactions and paths](decisions/H06.md) | Erigon stable | ⚠️ Differs | 🟡 Partially assessed | Client build |
| [H15 · Unsigned simulation fees and block environment](decisions/H15.md) | Erigon stable | 🟡 Partially assessed | ⚠️ Differs | Test coverage |
| [H20 · vmTrace step timing and deltas](decisions/H20.md) | Erigon stable | 🟡 Partially assessed | ✅ Checked cases agree | Test coverage |
| [H21 · vmTrace numeric and optional metadata encoding](decisions/H21.md) | Erigon stable | ⚠️ Differs | ✅ Checked cases agree | Client build |
| [H15 · Unsigned simulation fees and block environment](decisions/H15.md) | Erigon dev | 🟡 Partially assessed | ⚠️ Differs | Test coverage |
| [H20 · vmTrace step timing and deltas](decisions/H20.md) | Erigon dev | 🟡 Partially assessed | ✅ Checked cases agree | Test coverage |

### [Geth draft fork](clients/geth.md)

| Decision | Build | Previous | Current | Cause |
| --- | --- | --- | --- | --- |
| [H14 · Invalid parameters and rejected calls](decisions/H14.md) | Geth draft fork | 🟡 Partially assessed | ✅ Checked cases agree | Test coverage |
| [H15 · Unsigned simulation fees and block environment](decisions/H15.md) | Geth draft fork | 🟡 Partially assessed | ✅ Checked cases agree | Test coverage |
| [H20 · vmTrace step timing and deltas](decisions/H20.md) | Geth draft fork | 🟡 Partially assessed | ✅ Checked cases agree | Test coverage |

### [Nethermind](clients/nethermind.md)

| Decision | Build | Previous | Current | Cause |
| --- | --- | --- | --- | --- |
| [H15 · Unsigned simulation fees and block environment](decisions/H15.md) | Nethermind stable | 🟡 Partially assessed | ✅ Checked cases agree | Test coverage |
| [H20 · vmTrace step timing and deltas](decisions/H20.md) | Nethermind stable | 🟡 Partially assessed | ✅ Checked cases agree | Test coverage |
| [H26 · Account deletion across Cancun](decisions/H26.md) | Nethermind stable | ✅ Checked cases agree | ⚠️ Differs | Test coverage |
| [H14 · Invalid parameters and rejected calls](decisions/H14.md) | Nethermind dev | 🟡 Partially assessed | ⚠️ Differs | Client build |
| [H15 · Unsigned simulation fees and block environment](decisions/H15.md) | Nethermind dev | 🟡 Partially assessed | ✅ Checked cases agree | Test coverage |
| [H20 · vmTrace step timing and deltas](decisions/H20.md) | Nethermind dev | 🟡 Partially assessed | ✅ Checked cases agree | Test coverage |
| [H26 · Account deletion across Cancun](decisions/H26.md) | Nethermind dev | ✅ Checked cases agree | ⚠️ Differs | Test coverage |

### [Reth](clients/reth.md)

| Decision | Build | Previous | Current | Cause |
| --- | --- | --- | --- | --- |
| [H04 · Empty address lists](decisions/H04.md) | Reth dev | ⚠️ Differs | ✅ Checked cases agree | Client build |
| [H23 · Special-action address matching](decisions/H23.md) | Reth dev | 🟡 Partially assessed | ✅ Checked cases agree | Client build |
| [H33 · Single-block hash selection in trace_filter](decisions/H33.md) | Reth dev | ⚠️ Differs | ✅ Checked cases agree | Client build |
