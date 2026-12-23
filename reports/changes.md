# Changes since the previous matrix

[All reports](README.md) · [Test status key](technical.md#test-status-key)

Captured check verdicts per decision and build: the current matrix (builds checked at **2026-12-23T14:46:59.056295+00:00**, [preflight](../evidence/2026-12-23/eval/preflight.json)) against the previous one as last published, with the focused captures reported beside it (checked at **2026-12-10T14:35:02.208047+00:00**, [preflight](../evidence/2026-12-10/eval/preflight.json)). The same code, ledger, corpus expectations and pinned draft assess both, so a change comes from the captured builds and evidence, not from a reassessment. Each change names its cause: **client build** when the verdict differs on the cases both matrices captured, **test coverage** when it differs only through cases one of them did not capture, and **same build** when an unchanged build answered a shared case differently. Builds are paired by client and update channel. Submitted-fix markers (🛠️) are not compared; see [client fixes](../docs/client-fixes.md).

## Builds

| Client | Previous | Current | Change |
| --- | --- | --- | --- |
| Anvil stable | 1.10.1 · 7c15a1dd | 1.11.0 · a8548715 | Updated |
| Anvil dev | 1.10.2-nightly · ebcdcce9 | 1.11.0-nightly · e0d6316a | Updated |
| Besu stable | 26.11.3 · 88978bb4 | 26.12.1 · fd5c6b04 | Updated |
| Besu dev | 26.12-develop · af034515 | 26.12-develop · 7c0b3058 | Updated |
| Erigon stable | 3.8.3 · 0c8ba465 | 3.9.0 · f18cfaa3 | Updated |
| Erigon dev | 3.10.0-dev · 6eb5bc7c | 3.10.0-dev · 06e6448f | Updated |
| Geth stable | — | 1.17.12-stable · d3ba1c85 | New |
| Geth master | 1.17.12-unstable · a136837b | 1.17.13-unstable · 9c1288ed | Updated |
| Nethermind stable | 2.3.0 · 8b187c8c | 2.3.0 · 8b187c8c | Unchanged |
| Nethermind dev | 2.4.0-preview · 167b641f | 2.4.0-preview · e891d126 | Updated |
| Nimbus dev | 0.4.5 · e2f4acfe | 0.4.5 · 0ccd0218 | Updated |
| Reth stable | 2.12.1 · 749867fe | 2.12.1 · 749867fe | Unchanged |
| Reth dev | 2.12.1 · 94cda3c9 | 2.12.1 · 9932dde7 | Updated |

## Verdict changes

15 verdicts changed for 6 clients: 14 by client build, 1 by same build.

### [Anvil](clients/anvil.md)

| Decision | Build | Previous | Current | Cause |
| --- | --- | --- | --- | --- |
| [H15 · Unsigned simulation fees and block environment](decisions/H15.md) | Anvil stable | ✅ Checked cases agree | ⚠️ Differs | Client build |
| [H15 · Unsigned simulation fees and block environment](decisions/H15.md) | Anvil dev | ✅ Checked cases agree | ⚠️ Differs | Client build |

### [Besu](clients/besu.md)

| Decision | Build | Previous | Current | Cause |
| --- | --- | --- | --- | --- |
| [H14 · Invalid parameters and rejected calls](decisions/H14.md) | Besu stable | ⚠️ Differs | ✅ Checked cases agree | Client build |
| [H15 · Unsigned simulation fees and block environment](decisions/H15.md) | Besu stable | ⚠️ Differs | ✅ Checked cases agree | Client build |
| [H19 · vmTrace executing bytecode](decisions/H19.md) | Besu stable | ⚠️ Differs | ✅ Checked cases agree | Client build |

### [Erigon](clients/erigon.md)

| Decision | Build | Previous | Current | Cause |
| --- | --- | --- | --- | --- |
| [H06 · Missing transactions and paths](decisions/H06.md) | Erigon stable | ⚠️ Differs | ✅ Checked cases agree | Client build |
| [H10 · Creation result field names](decisions/H10.md) | Erigon stable | ⚠️ Differs | ✅ Checked cases agree | Client build |
| [H14 · Invalid parameters and rejected calls](decisions/H14.md) | Erigon stable | ⚠️ Differs | ✅ Checked cases agree | Client build |
| [H32 · Trace block tags and pending state](decisions/H32.md) | Erigon stable | ⚠️ Differs | ✅ Checked cases agree | Client build |

### [Nethermind](clients/nethermind.md)

| Decision | Build | Previous | Current | Cause |
| --- | --- | --- | --- | --- |
| [H06 · Missing transactions and paths](decisions/H06.md) | Nethermind dev | ⚠️ Differs | ✅ Checked cases agree | Client build |
| [H09 · Failed frame results and error labels](decisions/H09.md) | Nethermind dev | ⚠️ Differs | ✅ Checked cases agree | Client build |
| [H25 · Well-formed errors for rejected raw transactions](decisions/H25.md) | Nethermind dev | ⚠️ Differs | ✅ Checked cases agree | Client build |

### [Nimbus](clients/nimbus.md)

| Decision | Build | Previous | Current | Cause |
| --- | --- | --- | --- | --- |
| [H02 · trace_get selector and return shape](decisions/H02.md) | Nimbus dev | ✅ Checked cases agree | ⚠️ Differs | Client build |

### [Reth](clients/reth.md)

| Decision | Build | Previous | Current | Cause |
| --- | --- | --- | --- | --- |
| [H33 · Single-block hash selection in trace_filter](decisions/H33.md) | Reth stable | ✅ Checked cases agree | ⚠️ Differs | Same build |
| [H13 · Signed transaction execution validity](decisions/H13.md) | Reth dev | ⚠️ Differs | ✅ Checked cases agree | Client build |
