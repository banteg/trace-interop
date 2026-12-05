# Eval: published client matrix — 2026-12-05

The twenty-corpus suite captured **20,651 RPC exchanges** against eleven immutable builds. Its [live freshness preflight](preflight.json) passed at **2026-12-05T19:30:15Z**. Every lock entry matched its published image, and the Geth build matched the head of upstream `master`.

All captures ran on Fedora from harness commit `4f859061`, the first to build Geth from upstream instead of the draft branch. The matrix wrote its output under the clone's ignored `runs/` folder, so every manifest records `source_dirty: false`.

## Builds

**Geth is now upstream.** go-ethereum merged the namespace as [#35791](https://github.com/ethereum/go-ethereum/pull/35791) on 2026-12-03 and has not released it, so the matrix builds `master` at `91bc0a94` from source. Earlier matrices built the draft branch `banteg/go-ethereum` `feat/trace`, whose trace code master carries unchanged.

Four stable releases are new:

- **Nethermind 2.3.0** · `8b187c8c` replaces 2.2.2. It ships the call-field policy (#14212), the lone blob fee cap rejection (#14663), the forms the draft pinned for exact fixtures (#14888) and -32001 for a noncanonical trace_filter `blockHash` (#15017).
- **Erigon 3.8.3** · `0c8ba465` replaces 3.8.2. It carries positional state overrides as #26957, the release-branch backport of #26785.
- **Foundry 1.10.1** · `7c15a1dd` replaces 1.10.0. Its trace_filter selects the block the `blockHash` member names (#17360, by figtracer).
- **Besu 26.11.3** · `88978bb4` replaces 26.11.2, with no trace change.

Reth 2.11.0 is unchanged. The development builds moved:

- **Erigon** main `b7164237` (3.10.0-dev) applies the override map (#26785).
- **Reth** nightly `e8dbfd2f` reports pruned history from inside block execution as 4444 (#27378) and applies trace_callMany's positional overrides (#28774).
- **Besu** develop `affbd0b3` (26.12-develop) adds the vmTrace fixes #11352 and #11353.
- **Nethermind** master `7f868247` and **Anvil** nightly `ff1ee578`, which has #17360 as 1.10.1 does.

Uptake is recorded in the generated [fix catalog](../../../docs/client-fixes.md), and every build's source revision in [locks/source-revisions.json](../../../locks/source-revisions.json).

## Capture completeness

All 20 corpora are complete.

## Measurement changes since the previous eval

The previous eval was published as 141 of 165. Three changes to the harness, made between the two evals and applied to both matrices by the [changes page](../../../reports/changes.md), account for most of the distance to this one:

- **A declared case a build never ran holds its decision back** (2026-12-05). Anvil is not captured on the fork-transition, reorg and pruned chains, and the pruned-history scenario has a Reth adapter only, so ten Anvil decisions and H06 for Erigon and Nethermind are partially assessed where their captured cases agree. They were counted as agreement before.
- **A deleting call's own storage write** (`probes-forks/many-rewrite-delete-storage`, 2026-12-03) shows Nethermind listing the slot (H26, #16624).
- **Besu's EIP-3607 rejection** ("sender has deployed code") is recognised (2026-12-05), so H13 agrees for both Besu builds.

Assessed the same way, the previous matrix agrees on 128 of 165.

## Measured changes

18 verdicts change for five clients ([changes since the previous matrix](../../../reports/changes.md)): 11 from client builds and 7 from cases the previous matrix did not capture. Across the five development builds, **132 of 165** decisions agree, up from 128.

**Nethermind 2.3.0 goes from 26 to 30 agreements.** The release gains H05, H09, H21 and H33 from #14888 and #15017, and H20 from the `vm-return` probes added after the previous eval. H06 moves from differs to partially assessed. H26 now differs on the new deletion probe, as it does on master, and both run a trace_call whose `data` and `input` disagree (H14). Master stays at 30.

**Erigon main goes from 29 to 32, and the release from 29 to 31.** Both apply positional overrides (H15) and gain H20 from the new probes. Main also rejects a pre-Cancun empty blob list for the field combination (H14); 3.8.3 still answers it as an inactive blob feature. H06 is the only decision main does not agree on, and it is partially assessed.

**Reth's nightly goes from 28 to 29.** #27378 makes H06 agree. 2.11.0 stays at 25.

**Foundry 1.10.1 and the nightly stay at 20.** Both select the hashed trace_filter block (#17360), so every captured H33 case agrees; the decision stays partially assessed because the reorg cases are not captured for Anvil.

**Besu stays at 20 on 26.11.3 and 21 on develop.**

**Geth agrees on 32 decisions.** H06 is partially assessed for it too.

| Release | Agrees on | Previous release |
| --- | --- | --- |
| Erigon 3.8.3 | 31 | 29 |
| Nethermind 2.3.0 | 30 | 26 |
| Reth 2.11.0 | 25 | 25 |
| Besu 26.11.3 | 20 | 20 |
| Foundry 1.10.1 | 20 | 20 |

Previous-release counts are the previous matrix assessed as this one is.

## Upstream fixtures

The [fixture replay](fixtures/summary.json) ran the draft's own 25 `trace_*` fixtures (execution-apis `06461c88`) through unmodified Hive `3d79c094` against the nine Hive-hosted builds of this matrix, from harness commit `16462979`. Hive compares each response exactly. The results are published as [reports/fixtures.md](../../../reports/fixtures.md).

| Build | Passed | Fails |
| --- | --- | --- |
| Geth master | 25 | |
| Erigon 3.8.3, main | 23 | the Amsterdam state gas call and the raw transfer |
| Nethermind 2.3.0, master | 22 | those two and the self-destruct storage bundle (#16624) |
| Reth nightly | 22 | those two and the creation vmTrace (evm2 #876) |
| Reth 2.11.0 | 21 | those three and the trace_filter `blockHash` (Alloy 2.6.0 is not pinned) |
| Besu 26.11.3, develop | 11 | fourteen fixtures |

## Reproduction and validation

On Linux with Docker, from capture source commit `4f859061`:

```sh
uv run python scripts/run_matrix.py --reproduce-lock evidence/2026-12-05/eval/clients.lock.json --output runs/reproduction
uv run python scripts/replay_fixtures.py --lock evidence/2026-12-05/eval/clients.lock.json --output runs/reproduction-fixtures
```

If the local Geth image is missing, rebuild it from its recorded clean source following [the usage guide](../../../docs/usage.md).

[validation.json](validation.json) records the checks run against the selected evidence and the generated assessment. [Cleanup verification](cleanup.json) records what was removed:
- the task clone and its two logs;
- the dangling images, including the November 25 eval's superseded images;
- build cache older than a day;
- eight anonymous volumes left by the manual Hive replay of 2026-12-03.

Tagged `trace-interop/*` source builds were kept.
