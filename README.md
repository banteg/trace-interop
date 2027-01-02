# trace-interop

Reproducible evidence for a proposed Ethereum `trace_*` specification, with per-client change reports.

[![Development outcomes and stable agreement by client](reports/progress.svg)](reports/README.md#progress)

Each bar shows the decisions a development build agrees on with stable, those it agrees on alone, where it differs and what remains unmeasured. Scores show gains and losses since the previous capture of the same channel. A dash means there is no measured release. See [progress by client](reports/README.md#progress) and [which decisions changed](reports/changes.md).

**[December 23 release check](evidence/2026-12-23/eval/README.md)** · Geth v1.17.12 and Erigon v3.9.0 each agree on all 33 measured decisions and pass all 26 [upstream fixtures](reports/fixtures.md). Geth is the first stable reference build in the tracker. The [draft](https://github.com/ethereum/execution-apis/pull/895) remains under review.

**[December 27 upstream CI](https://github.com/erigontech/erigon/pull/28595)** · Erigon enabled eight trace comparisons against Geth 1.17.12 at the latest block. All eight passed in [the first run](https://github.com/erigontech/erigon/actions/runs/52104395929) and [the repeat](https://github.com/erigontech/erigon/actions/runs/52105071964).

**[December 28 storage replay](evidence/2026-12-26/erigon-recreation/README.md)** · Erigon 3.8.3 and 3.9.0 read stale storage after a contract is destroyed and re-created before Cancun. Both fixes passed and merged into [3.8](https://github.com/erigontech/erigon/pull/28562) and [3.9](https://github.com/erigontech/erigon/pull/28467). This check is outside the scored matrix.

**December 29 follow-ups** · [Nimbus master](evidence/2026-12-29/nimbus/README.md) now replays the beacon root and parent hash reads correctly. The [Reth pending-state PR](evidence/2026-12-29/reth-pending/README.md) also finds a storage key on an access list retry. Both checks use newer builds than the chart.

**[December 30 Nimbus checks](evidence/2026-12-30/nimbus/README.md)** · Master now skips the genesis reward and returns error `4444` on all four traces that need pruned state. The chart still measures December 23.

**December 31 follow-ups** · [Nimbus master](evidence/2026-12-31/nimbus/README.md) now returns `-32001` for seven unknown block requests. Four calls still accept a known noncanonical hash when the caller requires a canonical block. The [Reth pending-state PR](evidence/2026-12-31/reth-pending/README.md) now preserves a successful access list across a failed retry.

**[January 1 Nethermind comparison](evidence/2027-01-01/nethermind/README.md)** · PR #16757 passed 27/27 tracked Amsterdam gas cases, up from 9/27 on its merge base. Both child storage refunds match the model. The chart still measures December 23.

**[January 2 Nimbus release check](evidence/2027-01-02/nimbus/README.md)** · v0.4.6 and master both agree on 22/33 decisions, up from 18/33 on December 23 master. Only the newer master rejects all 32 zero-fee simulations that exceed the sender’s balance by one wei.

## Why this exists

Several Ethereum clients expose the Parity `trace_*` methods, but the same request can mean different things or return different shapes. Tracing tools carry client-specific workarounds, and maintainers have no shared contract to test against.

The [execution-apis standardization discussion (#890)](https://github.com/ethereum/execution-apis/issues/890) needs a concrete proposal and a clear view of its impact on each client. This repository supplies the draft specification, runnable cases on every client, and reports that explain **what would change, why, and where to look in the code**. Observed behavior stays separate from recommended changes, and the draft remains a proposal for review.

Join the [trace working group on Telegram](https://t.me/+2jfwc-YvwkliMzIy) to discuss the proposal and coordinate client work.

## Where to start

**Client maintainers**

1. [Your client's report](reports/README.md): each difference from the draft, with a minimal example, the proposed change and links into your source. 🛠️ marks differences already covered by a submitted fix.
2. [Decision pages](decisions/README.md): the recommendation, rationale and cross-client observations behind each proposed change.
3. [Client fixes](docs/client-fixes.md): each related PR, the decisions it addresses and how far it has reached toward a verified measured build.
4. [Changes since the previous matrix](reports/changes.md): verdicts that changed for each client build since the last capture.

**Specification reviewers**

- [Draft specification PR #895](https://github.com/ethereum/execution-apis/pull/895) and its [source branch](https://github.com/banteg/execution-apis/tree/feat/trace), which this repository pins rather than duplicating.
- [Decision ledger](decisions/README.md): every open question, its policy status and per-client verdicts.
- [Source review](docs/source-review/README.md): the draft compared with Parity, current client source and the sibling `eth_*` methods; its recommendations are adopted in the ledger and draft.
- [Upstream acceptance](docs/upstream-acceptance.md): what execution-apis requires to accept the proposal, and lessons from recent reviews.
- [Geth implementation](docs/geth.md) covers the reference client, its upstream merge and the first stable release.

**Contributors**

- [Reproduce and review](docs/usage.md): builds, frozen chains, captures, report generation and evidence storage.
- [Reviewing a proposed rule](docs/review.md): how to separate API decisions from execution defects and record a disagreement.
- [Amsterdam storage gas](evidence/2026-12-24/nethermind-16757/README.md) shows why the same 30M `trace_call` starts with different gas balances on Geth, Erigon and Nethermind, and why all three agree at 1M.
- [Boundary checks](evidence/2026-12-11/supplement/README.md) cover signed Amsterdam gas, VM effects, re-inclusion, pruning, withdrawals, fork activation, RPC limits, pending state and range tags.
- Local builds check proposed [Besu memory fixes](evidence/2026-12-11/besu-vm/README.md), [Reth pending state](evidence/2026-12-11/reth-pending/README.md) and [Reth fees](evidence/2026-12-11/reth-fees/README.md) against their parents.
- [Coverage backlog](docs/coverage-backlog.md) lists remaining gaps, excluded runs and what would settle each one.

## How it works

1. **Fixtures.** Frozen generated chains ([`fixtures/chains`](fixtures/chains)) and request corpora ([`fixtures/corpora`](fixtures/corpora)) define each case, its setup controls and its independent expectations.
2. **Capture.** After a freshness check, Hive runs the corpora against the latest release and development builds of Besu, Erigon, Geth, Nethermind, Nimbus and Reth. Foundry's Anvil, which has no Engine API, is captured on the same chains by [replaying them block by block](docs/usage.md#replica-captures). [Stateful scenarios](docs/scenarios.md) cover reorg restoration and pruned history.
3. **Evidence.** Each run keeps its requests, raw responses, client logs and build lock under [`evidence/`](evidence), checksummed and never rewritten.
4. **Assessment.** Responses are checked against the pinned draft schemas and against independent models of execution, gas, fees and state. [Assertion models](docs/assertion-models.md) explain what each status means and what remains unassessed. [Consistency laws](reports/laws.md) compare each client with itself across methods that project one execution, and [decision tables](reports/spec-tables.md) enumerate the draft's clauses to find cases it leaves undecided or decides twice.
5. **Reports.** [`scripts/build_reports.py`](scripts/build_reports.py) regenerates the client reports, decision pages and verdict matrix from the evidence selected by [`reports.lock.json`](reports.lock.json).

## Run it

```sh
uv sync --locked
uv run trace-interop verify
uv run python scripts/check_schema.py
uv run python scripts/build_reports.py
```

`scripts/check.sh` runs the whole CI check; see [usage](docs/usage.md#check-before-pushing) for optional prek hooks.

On Linux with Docker, capture a current comparison of the latest stable releases, development images and Geth's master:

```sh
uv run python scripts/run_matrix.py --output runs/current-matrix
```

## Scope and boundaries

All nine traditional methods are covered: `trace_call`, `trace_callMany`, `trace_rawTransaction`, `trace_replayTransaction`, `trace_replayBlockTransactions`, `trace_block`, `trace_transaction`, `trace_get` and `trace_filter`, with the call-trace, `stateDiff` and `vmTrace` output families.

Geth shipped all nine methods in [v1.17.12](https://github.com/ethereum/go-ethereum/releases/tag/v1.17.12) after merging [#35791](https://github.com/ethereum/go-ethereum/pull/35791). The [Geth report](reports/clients/geth.md) compares the official stable image (`go-ethereum_release`) with a source build of master (`go-ethereum_trace`). Hive counts the release in its [fixture results](reports/fixtures.md). Geth follows the draft and stays outside the policy vote. Matrices before 2026-12-05 measured [the draft branch](https://github.com/banteg/go-ethereum/tree/feat/trace).

Nimbus shipped the nine methods in [v0.4.6](https://github.com/status-im/nimbus-eth1/releases/tag/v0.4.6) behind `--rpc-api:trace`. The December 23 chart measures [master](reports/clients/nimbus.md) only. The [January 2 comparison](evidence/2027-01-02/nimbus/README.md) covers both images. Future matrices capture both channels. Both Nimbus and Geth follow the draft and stay outside the policy vote.

This is not a public testnet, performance benchmark, general EVM fuzzer or client ranking. Tests use disposable generated chains, and no mainnet synchronization is required.

## Support

<a href="https://research.lido.fi/t/11959">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/supporters/lido-white.svg">
    <img alt="Lido" src="docs/assets/supporters/lido-black.svg" height="36">
  </picture>
</a>

Supported by a [Lido Ecosystem Grants Organization grant](https://research.lido.fi/t/11959).

Supporters fund the work; spec decisions stay public.

## Documentation index

**Methodology:** [reproduce and review](docs/usage.md) · [stateful scenarios](docs/scenarios.md) · [assertion models](docs/assertion-models.md) · [consistency laws and decision tables](docs/assertion-models.md#consistency-laws-and-decision-tables) · [reviewing a proposed rule](docs/review.md)

**Decision studies:** [H13 signed transaction validation](docs/h13-validation.md) · [mined transaction probes](docs/mined-probes.md) · [H15 unsigned simulation fees](docs/h15-fee-policy.md) · [Nethermind truncated validation responses](docs/nethermind-streamed-errors.md)

**Reviews and audits:** [source review](docs/source-review/README.md) · [divergent decisions review](docs/reviews/2026-09-26-divergent-decisions/README.md) · historical records: [harness assertion audit](docs/harness-audit.md) · [H17 assessment audit](docs/h17-assessment-audit.md) · [measurement and draft review corrections](docs/review-corrections.md)

**Upstream work:** [client fixes](docs/client-fixes.md) · [upstream acceptance](docs/upstream-acceptance.md) · [Geth implementation](docs/geth.md) · [tech tree](https://trace.banteg.xyz/)
