# Changes since the previous matrix

[All reports](README.md) · [Test status key](technical.md#test-status-key)

Captured check verdicts per decision and build: the current matrix (builds checked at **2026-12-05T19:30:15.031907+00:00**, [preflight](../evidence/2026-12-05/eval/preflight.json)) against the previous one (checked at **2026-11-25T15:07:31.009461+00:00**, [preflight](../evidence/2026-11-25/eval/preflight.json)). The same code, ledger, corpus expectations and pinned draft assess both, so a change comes from the captured builds and evidence, not from a reassessment. Each change names its cause: **client build** when the verdict differs on the cases both matrices captured, **test coverage** when it differs only through cases one of them did not capture, and **same build** when an unchanged build answered a shared case differently. Builds are paired by client and update channel. Submitted-fix markers (🛠️) are not compared; see [client fixes](../docs/client-fixes.md).

## Builds

| Client | Previous | Current | Change |
| --- | --- | --- | --- |
| Anvil stable | 1.10.0 · 083e2299 | 1.10.1 · 7c15a1dd | Updated |
| Anvil dev | 1.10.1-nightly · 50d75f19 | 1.10.2-nightly · ff1ee578 | Updated |
| Besu stable | 26.11.2 · 09b9e94d | 26.11.3 · 88978bb4 | Updated |
| Besu dev | 26.11-develop · f58f40e2 | 26.12-develop · affbd0b3 | Updated |
| Erigon stable | 3.8.2 · 8a3f3b2c | 3.8.3 · 0c8ba465 | Updated |
| Erigon dev | 3.9.0-dev · e91aca7f | 3.10.0-dev · b7164237 | Updated |
| Geth | 1.17.11-unstable · edbd5f17 | 1.17.12-unstable · 91bc0a94 | Updated |
| Nethermind stable | 2.2.2 · be201120 | 2.3.0 · 8b187c8c | Updated |
| Nethermind dev | 2.4.0-preview · e2f069a6 | 2.4.0-preview · 7f868247 | Updated |
| Reth stable | 2.11.0 · b9abbcc1 | 2.11.0 · b9abbcc1 | Unchanged |
| Reth dev | 2.11.0 · 7f5e740c | 2.11.0 · e8dbfd2f | Updated |

## Verdict changes

58 verdicts changed for 6 clients: 9 by client build, 49 by test coverage.

### [Anvil](clients/anvil.md)

| Decision | Build | Previous | Current | Cause |
| --- | --- | --- | --- | --- |
| [H25 · Well-formed errors for rejected raw transactions](decisions/H25.md) | Anvil stable | 🟡 Partially assessed | ✅ Checked cases agree | Test coverage |
| [H33 · Single-block hash selection in trace_filter](decisions/H33.md) | Anvil stable | ⚠️ Differs | 🟡 Partially assessed | Client build |
| [H25 · Well-formed errors for rejected raw transactions](decisions/H25.md) | Anvil dev | 🟡 Partially assessed | ✅ Checked cases agree | Test coverage |
| [H33 · Single-block hash selection in trace_filter](decisions/H33.md) | Anvil dev | ⚠️ Differs | 🟡 Partially assessed | Client build |

### [Besu](clients/besu.md)

| Decision | Build | Previous | Current | Cause |
| --- | --- | --- | --- | --- |
| [H10 · Creation result field names](decisions/H10.md) | Besu stable | 🟡 Partially assessed | ⚠️ Differs | Test coverage |
| [H25 · Well-formed errors for rejected raw transactions](decisions/H25.md) | Besu stable | 🟡 Partially assessed | ✅ Checked cases agree | Test coverage |
| [H32 · Trace block tags and pending state](decisions/H32.md) | Besu stable | 🟡 Partially assessed | ⚠️ Differs | Test coverage |
| [H10 · Creation result field names](decisions/H10.md) | Besu dev | 🟡 Partially assessed | ⚠️ Differs | Test coverage |
| [H25 · Well-formed errors for rejected raw transactions](decisions/H25.md) | Besu dev | 🟡 Partially assessed | ✅ Checked cases agree | Test coverage |
| [H32 · Trace block tags and pending state](decisions/H32.md) | Besu dev | 🟡 Partially assessed | ⚠️ Differs | Test coverage |

### [Erigon](clients/erigon.md)

| Decision | Build | Previous | Current | Cause |
| --- | --- | --- | --- | --- |
| [H06 · Missing transactions and paths](decisions/H06.md) | Erigon stable | 🟡 Partially assessed | ⚠️ Differs | Test coverage |
| [H09 · Failed frame results and error labels](decisions/H09.md) | Erigon stable | 🟡 Partially assessed | ✅ Checked cases agree | Test coverage |
| [H10 · Creation result field names](decisions/H10.md) | Erigon stable | 🟡 Partially assessed | ⚠️ Differs | Test coverage |
| [H15 · Unsigned simulation fees and block environment](decisions/H15.md) | Erigon stable | ⚠️ Differs | ✅ Checked cases agree | Client build |
| [H20 · vmTrace step timing and deltas](decisions/H20.md) | Erigon stable | 🟡 Partially assessed | ✅ Checked cases agree | Test coverage |
| [H21 · vmTrace numeric and optional metadata encoding](decisions/H21.md) | Erigon stable | 🟡 Partially assessed | ✅ Checked cases agree | Test coverage |
| [H25 · Well-formed errors for rejected raw transactions](decisions/H25.md) | Erigon stable | 🟡 Partially assessed | ✅ Checked cases agree | Test coverage |
| [H32 · Trace block tags and pending state](decisions/H32.md) | Erigon stable | 🟡 Partially assessed | ⚠️ Differs | Test coverage |
| [H06 · Missing transactions and paths](decisions/H06.md) | Erigon dev | 🟡 Partially assessed | ✅ Checked cases agree | Test coverage |
| [H09 · Failed frame results and error labels](decisions/H09.md) | Erigon dev | 🟡 Partially assessed | ✅ Checked cases agree | Test coverage |
| [H10 · Creation result field names](decisions/H10.md) | Erigon dev | 🟡 Partially assessed | ⚠️ Differs | Test coverage |
| [H14 · Invalid parameters and rejected calls](decisions/H14.md) | Erigon dev | ⚠️ Differs | ✅ Checked cases agree | Client build |
| [H15 · Unsigned simulation fees and block environment](decisions/H15.md) | Erigon dev | ⚠️ Differs | ✅ Checked cases agree | Client build |
| [H20 · vmTrace step timing and deltas](decisions/H20.md) | Erigon dev | 🟡 Partially assessed | ✅ Checked cases agree | Test coverage |
| [H21 · vmTrace numeric and optional metadata encoding](decisions/H21.md) | Erigon dev | 🟡 Partially assessed | ✅ Checked cases agree | Test coverage |
| [H25 · Well-formed errors for rejected raw transactions](decisions/H25.md) | Erigon dev | 🟡 Partially assessed | ✅ Checked cases agree | Test coverage |
| [H32 · Trace block tags and pending state](decisions/H32.md) | Erigon dev | 🟡 Partially assessed | ✅ Checked cases agree | Test coverage |

### [Geth](clients/geth.md)

| Decision | Build | Previous | Current | Cause |
| --- | --- | --- | --- | --- |
| [H09 · Failed frame results and error labels](decisions/H09.md) | Geth | 🟡 Partially assessed | ✅ Checked cases agree | Test coverage |
| [H10 · Creation result field names](decisions/H10.md) | Geth | 🟡 Partially assessed | ✅ Checked cases agree | Test coverage |
| [H20 · vmTrace step timing and deltas](decisions/H20.md) | Geth | 🟡 Partially assessed | ✅ Checked cases agree | Test coverage |
| [H21 · vmTrace numeric and optional metadata encoding](decisions/H21.md) | Geth | 🟡 Partially assessed | ✅ Checked cases agree | Test coverage |
| [H25 · Well-formed errors for rejected raw transactions](decisions/H25.md) | Geth | 🟡 Partially assessed | ✅ Checked cases agree | Test coverage |
| [H32 · Trace block tags and pending state](decisions/H32.md) | Geth | 🟡 Partially assessed | ✅ Checked cases agree | Test coverage |

### [Nethermind](clients/nethermind.md)

| Decision | Build | Previous | Current | Cause |
| --- | --- | --- | --- | --- |
| [H05 · Post-merge reward records](decisions/H05.md) | Nethermind stable | ⚠️ Differs | ✅ Checked cases agree | Client build |
| [H09 · Failed frame results and error labels](decisions/H09.md) | Nethermind stable | ⚠️ Differs | ✅ Checked cases agree | Client build |
| [H10 · Creation result field names](decisions/H10.md) | Nethermind stable | 🟡 Partially assessed | ⚠️ Differs | Test coverage |
| [H20 · vmTrace step timing and deltas](decisions/H20.md) | Nethermind stable | 🟡 Partially assessed | ⚠️ Differs | Test coverage |
| [H25 · Well-formed errors for rejected raw transactions](decisions/H25.md) | Nethermind stable | 🟡 Partially assessed | ⚠️ Differs | Test coverage |
| [H26 · Account deletion across Cancun](decisions/H26.md) | Nethermind stable | ✅ Checked cases agree | ⚠️ Differs | Test coverage |
| [H32 · Trace block tags and pending state](decisions/H32.md) | Nethermind stable | 🟡 Partially assessed | ✅ Checked cases agree | Test coverage |
| [H33 · Single-block hash selection in trace_filter](decisions/H33.md) | Nethermind stable | ⚠️ Differs | ✅ Checked cases agree | Client build |
| [H06 · Missing transactions and paths](decisions/H06.md) | Nethermind dev | 🟡 Partially assessed | ⚠️ Differs | Test coverage |
| [H09 · Failed frame results and error labels](decisions/H09.md) | Nethermind dev | 🟡 Partially assessed | ✅ Checked cases agree | Test coverage |
| [H10 · Creation result field names](decisions/H10.md) | Nethermind dev | 🟡 Partially assessed | ⚠️ Differs | Test coverage |
| [H20 · vmTrace step timing and deltas](decisions/H20.md) | Nethermind dev | 🟡 Partially assessed | ⚠️ Differs | Test coverage |
| [H21 · vmTrace numeric and optional metadata encoding](decisions/H21.md) | Nethermind dev | 🟡 Partially assessed | ⚠️ Differs | Test coverage |
| [H25 · Well-formed errors for rejected raw transactions](decisions/H25.md) | Nethermind dev | 🟡 Partially assessed | ⚠️ Differs | Test coverage |
| [H26 · Account deletion across Cancun](decisions/H26.md) | Nethermind dev | ✅ Checked cases agree | ⚠️ Differs | Test coverage |
| [H32 · Trace block tags and pending state](decisions/H32.md) | Nethermind dev | 🟡 Partially assessed | ✅ Checked cases agree | Test coverage |

### [Reth](clients/reth.md)

| Decision | Build | Previous | Current | Cause |
| --- | --- | --- | --- | --- |
| [H09 · Failed frame results and error labels](decisions/H09.md) | Reth stable | 🟡 Partially assessed | ✅ Checked cases agree | Test coverage |
| [H10 · Creation result field names](decisions/H10.md) | Reth stable | 🟡 Partially assessed | ⚠️ Differs | Test coverage |
| [H21 · vmTrace numeric and optional metadata encoding](decisions/H21.md) | Reth stable | 🟡 Partially assessed | ⚠️ Differs | Test coverage |
| [H25 · Well-formed errors for rejected raw transactions](decisions/H25.md) | Reth stable | 🟡 Partially assessed | ✅ Checked cases agree | Test coverage |
| [H06 · Missing transactions and paths](decisions/H06.md) | Reth dev | ⚠️ Differs | ✅ Checked cases agree | Client build |
| [H09 · Failed frame results and error labels](decisions/H09.md) | Reth dev | 🟡 Partially assessed | ✅ Checked cases agree | Test coverage |
| [H10 · Creation result field names](decisions/H10.md) | Reth dev | 🟡 Partially assessed | ⚠️ Differs | Test coverage |
| [H21 · vmTrace numeric and optional metadata encoding](decisions/H21.md) | Reth dev | 🟡 Partially assessed | ⚠️ Differs | Test coverage |
| [H25 · Well-formed errors for rejected raw transactions](decisions/H25.md) | Reth dev | 🟡 Partially assessed | ✅ Checked cases agree | Test coverage |
