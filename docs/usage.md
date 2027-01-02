# Reproduce and review

Requirements: Linux, Docker, Git, Go, and [uv](https://docs.astral.sh/uv/).
The runner downloads Go 1.26.1 for Hive when necessary. Run from a checkout of this
repository. Reports and unit checks also work on macOS without Docker.

```sh
uv sync --locked
uv run trace-interop verify
uv run python -m unittest discover -s tests -v
uv run python scripts/check_schema.py
```

## Check before pushing

`scripts/check.sh` runs the CI check step for step and stops at the first failure: `uv sync
--locked`, `trace-interop verify`, the unit tests, `check_schema.py`, then `build_reports.py`,
failing if the rebuild changes `reports/`, `decisions/README.md` or `docs/client-fixes.md`.
CI calls the same script, so a local pass means the same thing.

`scripts/check.sh --freshness` then runs `scripts/freshness.py`, which warns when `spec.lock.json`
no longer matches the head of `banteg/execution-apis` `feat/trace` (via `git ls-remote`) or when
`decisions/fixes.json` was last checked more than seven days ago (`--max-age` changes this). It is
advisory: CI runs it as a separate step that may fail, so a stale pin or a network error shows as a
warning without failing the check.

Optional [prek](https://github.com/j178/prek) hooks (from `.pre-commit-config.yaml`) run fast
checks on each commit: ruff for syntax errors and undefined names in changed Python, JSON
validity of changed `.json` files, and `trace-interop verify`. The unit tests run before a push.

```sh
uvx prek install
uvx prek install --hook-type pre-push
uvx prek run --all-files   # run the commit hooks once without committing
```

The first command installs both hook types listed in the config; the second makes the pre-push
hook explicit. Report regeneration is left to `scripts/check.sh`.

## Eval announcements

When a push to `main` points `reports.lock.json` at a new matrix, the `Announce eval` workflow
posts the committed `reports/progress.svg`, rendered to PNG, to the working group's Telegram chat.
The caption from `scripts/announce_eval.py` gives the development and stable agreement scores
per client from `reports/progress.json`, each with its gains and losses since the previous matrix,
and links to the reports at that commit. Running the workflow by hand
reposts the current matrix. It needs a bot in the group and the repository secrets
`TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHAT_ID`. Preview the caption with
`uv run python scripts/announce_eval.py --url https://github.com/banteg/trace-interop/blob/main`.

## Tech tree

The [live tech tree](https://trace.banteg.xyz/) draws the merge order toward a merged specification and Hive as a game tech tree,
in the style of Civilization II. [`site/tech-tree/tree.toml`](../site/tech-tree/tree.toml)
holds its layout and wording only. [`scripts/build_tech_tree.py`](../scripts/build_tech_tree.py)
reads builds and harmonization from `reports/progress.json`, PRs and named reviews from
`decisions/fixes.json`, and policy from `decisions/status.json`. Geth and Nimbus master each count once in
the seven-client development total. The pins date comes from the matrix preflight and the date of any
additional runs comes from their manifests. A named review records the commit reviewed.
Consensus needs a linked conclusion for the current PR head.

The fixture milestone checks the draft commit, fixture inventory and client lock against the
selected upstream replay. Missing stable builds stay in the denominator. A client reaches its
milestone once every decision is measured and agrees. `locked_until` records dependencies.
The script uses the standard library and writes `site/dist/index.html`.

```sh
python3 scripts/build_tech_tree.py
```

Cloudflare Workers Builds deploys it on each push to `main`, so the page follows every
`refresh_fixes.py` and `build_reports.py` commit. Its build settings: root directory `site`, build
command `python3 ../scripts/build_tech_tree.py`, deploy command `npx wrangler deploy`, which reads
[`site/wrangler.jsonc`](../site/wrangler.jsonc). The config also declares `trace.banteg.xyz` as its
custom domain, keeping the hostname attached on future deployments.

## Reproduce one disagreement

The committed lock selects immutable client image digests, not moving tags:

```sh
uv run trace-interop run --lock locks/clients-2026-09-21.json \
  --clients reth_release --corpus initial --case '^get-root$' \
  --output runs/reth-root
uv run trace-interop report --run runs/reth-root --output runs/reth-root-report
```

The runner imports a disposable chain, waits for the canonical RPC head, verifies its hash and state/transaction/receipt roots both by number and via `latest`,
and records the response. Read `summary.json` before interpreting results. Client launch
or state-setup failures cannot count as semantic mismatches. Filters and tree-path queries automatically include
the block and transaction references needed for comparison. Focused state-diff runs
retain matching trace selections for gas accounting and, on `trace_call`, VM selections
for refunds. The call parameters, block and overrides must be identical. Case selection
also retains independent setup controls. Each needs a valid, correlated JSON-RPC result
before its value can establish eligibility.

## Run the matrix

```sh
uv run python scripts/run_matrix.py --output runs/current-matrix
```

This is the default command for a new comparison. It discovers the latest published
stable releases of the native clients, Geth, Nimbus and Foundry (for Anvil) through GitHub, pulls the moving development
images, Nimbus's `master` image among them, and builds the current head of upstream Geth's `master` in an isolated
cache. Before any corpus starts, a live preflight checks release references, image
digests and the Geth branch head again. Missing network/registry data and stale
builds stop the suite. No old lock is used as a fallback.

`clients.lock.json` freezes all fourteen builds for the entire matrix. `preflight.json`
records when they were checked. Tags are not refreshed between corpora. Thus results
show the current published builds **as of the preflight**, not a promise that upstream
has stayed unchanged since then. The Geth cache refuses dirty source.

A current development tag can still be older than its client's latest release: Reth
publishes `nightly` once a day (around 01:30 UTC), so a release cut later that day is newer than
the nightly until the next one. The preflight does not fail on this, but records such builds under
`lagging_development` in `preflight.json`, prints a warning, and the reports name them.
Resolve the matrix after the next development build to measure the client's main branch.

For an intentional historical reproduction, supply the combined lock:

```sh
uv run python scripts/run_matrix.py --reproduce-lock runs/current-matrix/clients.lock.json \
  --output runs/reproduction
```

Historical mode is explicit in its preflight artifact and does not claim freshness.
A Geth local image must still exist, or be rebuilt using its recorded source/base
image and the resulting image identity (see below). Single-corpus `run --lock` is
also a frozen-build reproduction tool; use the matrix command for current comparisons.

`initial` covers all nine methods; `a` contains focused semantic discriminators;
`repeat` checks reproducibility and trace-type combinations; `forks` and
`fork-followup` exercise fork boundaries. `precompiles` checks frame inclusion
across root/nested execution, call modes, value and failure. See [scenario setup](scenarios.md) for reorgs
and pruning. A zero-match case selector is an error. A run directory cannot be overwritten.
One runner owns a checkout's Hive build context at a time. Without `--clients`, a run
selects every compatible locked build. [Pruning adapters](scenarios.md#unavailable-historical-state)
include Geth and Nimbus on `pruned-long`. Anvil captures only [replayable chains](#replica-captures).

The [ten boundary corpora](../evidence/2026-12-11/supplement/README.md) are in the default
matrix. To reproduce the supplemental runs on the original builds, select each corpus with
`run --lock evidence/2026-12-10/eval/clients.lock.json`. The separately recorded Reth nightly
has its [own lock and command](../evidence/2026-12-11/reth-followup/README.md).

After the initial forkchoice the Hive simulator waits for the imported head to be visible
through ordinary RPC. In the independent chain A corpus, `run_last` moves a request to
the end for all clients. The [recapture](../evidence/2026-12-11/recapture/README.md)
retains every request and the remaining transport failure. Stateful scenarios have an
explicit phase order and do not use this scheduling rule.

## Replay the upstream fixtures

The matrix measures builds against this repository's cases. The draft also ships its own fixtures,
which Hive's `rpc-compat` simulator replays and compares exactly. To run them against a matrix's
builds:

```sh
uv run python scripts/replay_fixtures.py --lock runs/current-matrix/clients.lock.json \
  --output runs/current-matrix/fixtures
```

The script checks out upstream Hive at the revision pinned in
[`trace_interop/fixtures.py`](../trace_interop/fixtures.py), changes nothing in it, and passes the
pinned draft commit to the simulator, which clones execution-apis there and builds its OpenRPC
document itself. Both Geth builds run the `trace_*` fixtures alongside both builds of Besu,
Erigon, Nethermind and Reth. Anvil has no Engine API. The pinned upstream adapter does
not enable trace on Nimbus, so the replay excludes it until [Hive #1686](https://github.com/ethereum/hive/pull/1686)
or equivalent support reaches the pin. The folder keeps Hive's result, its logs and `summary.json`. Naming the
folder as `fixtures` in `reports.lock.json` publishes it as
`reports/fixtures.md`.

The summary counts against two pins, not against what the run contained: the fixture names that
`scripts/pin_spec.py` records in `spec.lock.json` from the draft's `tests/trace_*`, and the
Hive-hosted builds of the lock. A fixture or a build the suite never ran counts as failed, a
fixture or a build outside the pins is an error, and a channel has reached the suite only when it
has builds and each passes every pinned fixture.

## Replica captures

Anvil has no Engine API, so Hive cannot import a chain into it. Its builds are instead
*replicas*: the run starts the locked Foundry image with the chain's genesis
(`anvil --init` without dev accounts, the one hardfork the chain runs, its chain ID and gas limit, FIFO ordering,
no automatic mining) and mines every fixture block again. Before each block it sets the
fixture's timestamp, base fee, prevrandao, coinbase and parent beacon root, then submits the
block's transactions in order. Builds without `anvil_setNextBlockParentBeaconBlockRoot`
([foundry#17305](https://github.com/foundry-rs/foundry/pull/17305)) answer -32601; the replica then
stops asking and those builds mine the zero root. Type-3 transactions get their sidecars from [`fixtures/blobs.json`](../fixtures/blobs.json),
and withdrawals are credited with `anvil_setBalance` after their block.

Each mined block is compared with the fixture header: transaction hashes and order, gas used
and limit, timestamp, base fee, blob gas, prevrandao, coinbase, transactions and receipts roots,
logs bloom and requests hash, plus the parent beacon root when the build can set it. A build is
eligible only if every block reproduces; otherwise setup verification names the differing blocks
and fields, and its cases are blocked. On a build that mines the zero root, the `mined-probes`
block that reads its own beacon root differs, so that corpus is ineligible. The replica starts
without Anvil's dev accounts (`--accounts 0`), which Anvil otherwise funds at genesis even with
`--init`, so a block can reproduce the fixture's hash and state root. Each block records whether
it did (`same_hash`). Withdrawals are credited outside their block, so a block with withdrawals,
and every block after it, differs; the EIP-2935 system contract then stores the replica's block
hashes (and EIP-4788 the zero roots, where they were not set). The head is therefore verified
without the state root. The manifest's `parent_beacon_roots` records whether the roots were set
(`null` for a chain without them).

Requests are sent with the replica's block hashes, and each parsed `response` maps them back to
the fixture's, with or without a `0x` prefix. `raw_response` keeps the wire bytes. The manifest
records the command, version, per-block comparison and hash map under `replica`. Exchanges and
the container log are retained in `replica/`.

Only single-fork chains with a supported hardfork can be replayed. Engine forkchoice and
pruning scenarios need Hive. The boundary corpora supported by Anvil are `vm-edges`,
`rpc-limits`, `filter-tags` and `transition`. For the last one, the replica applies the withdrawal after
block 2 and verifies both the balance and the subsequent receipts.

`fee-policy` covers H15's legacy/typed fee boundaries, funding, environment and
accounting across every trace selection. `fee-compat` pairs identical `eth_call`
and `trace_call` requests, with opcode and balance witnesses. Both are included
in the default matrix. See [the H15 probe guide](h15-fee-policy.md)
for independent gas models, sequential checks and unresolved-default captures.

## Check or resolve versions

```sh
uv run trace-interop check-versions --lock runs/current-matrix/clients.lock.json
uv run trace-interop resolve --output runs/native-next.lock.json
```

`check-versions` contacts upstream and exits nonzero on drift. `resolve` discovers
and locks current native images; the matrix command also builds Geth. Release and
development remain internal update channels. Reports identify tested builds by their
runtime **version and source commit**, with source and capture dates. A development
build is not another independent client vote.

## Observation and proposal checks

`run` is an observation operation. It uses Hive's request/response logging with deliberate
placeholder expectations. Hive's raw failed-test count is therefore **not a conformance
result**. The command succeeds when all requested observations and scenario controls are
complete, even when clients disagree, return malformed JSON or abort a response they had begun
(the simulator records the status and body bytes that arrived). An exchange that shows no response,
such as a refused connection or a timeout, or failed state setup produces a nonzero exit and
retains the evidence. A response body with a line break is logged as one JSON string on a
`<<quoted` line, so a body of several lines is captured whole.

The harness adds `trace` to the API lists of Hive's Geth and Nimbus adapters, which do not enable
the namespace at the pinned Hive revision.

`report` groups exact observations and separately applies explicitly coded proposed
assertions plus the pinned result schemas. It never adopts a majority response as an
expected answer. JSON key order and RPC IDs are excluded from observation grouping;
null/omitted values, array ordering, numbers, error text and byte strings are preserved.

Schema validity alone cannot establish execution correctness. Assertion matches apply to
the named case and property, not the whole method or decision. Unsupported, malformed,
transport-failed, untested and unresolved states stay separate.

## Artifacts

Each run includes the exact selected requests, chain identity, source revision and runner
hash, base-image lock, Hive binary hash, timestamps, raw logs, parsed observations,
eligibility checks and SHA-256 manifest. Report generation verifies every retained hash.
Keep original run directories unchanged. Reassess them against another draft by producing
a new report; do not rewrite observations. A run with `source_dirty` is explicitly a
development capture and must not be represented as a clean commit reproduction.

Observations are stored as `observations.json.gz`: deterministic gzip (no timestamp) of
compact JSON. Every entry keeps `raw_response`, the exact wire string, so malformed and
truncated replies survive; the parsed `response` is stored only when it differs from what
the capture decoder derives from that string, and loading re-derives it otherwise. Read them
with `trace_interop.cli.load_observations(run_dir)`, or from the shell:

```sh
uv run python scripts/compare_responses.py show evidence/2026-09-24/current-matrix/a transaction-tree --family trace
gzip -dc evidence/2026-09-24/current-matrix/a/observations.json.gz | jq '."transaction-tree"'
```

`gzip -dc` shows the stored compact form, without the derived `response` fields. Runs
captured before this format were converted in place by `scripts/compact_observations.py`.
Their `checksums.json` still lists the original `observations.json` digest, and report
generation checks it against the original indented serialization of the reconstructed
observations, which reproduces the retired file byte for byte. New captures list
`observations.json.gz` itself.

Capture logs (`runner.log` and the Hive client, simulator and details logs) are stored as
`<name>.log.gz`, the same deterministic gzip of the unchanged bytes; read them with
`gzip -dc`. Each run's `checksums.json` keeps the original `<name>.log` digest, which
verification checks against the decompressed bytes. Runs captured earlier were converted
in place by `scripts/compress_logs.py`, which deletes an original only after its archive
decompresses to the checksummed bytes.

## Evidence retention

`reports.lock.json` selects one matrix: `matrix` and its `runs` feed the reports and
`trace-interop verify`, and `previous` names the single earlier matrix that
[changes since the previous matrix](../reports/changes.md) compares against, with `previous_runs` listing the runs that were published for it. Retained evidence is
never rewritten while it stays in the repository. A superseded matrix or one-off capture that
nothing references any more may be moved out of the repository (for example into a release
archive, with its `checksums.json`); keep everything that the lock selects, that a Markdown link
points into (docs, READMEs, reports or another capture's README), or that a tracked file such as a
test, script or ledger entry names. To list the candidates without moving anything:

```sh
uv run python scripts/unreferenced_evidence.py          # lock, links and literal paths
uv run python scripts/unreferenced_evidence.py --tests  # also evidence the unit tests open
```

A capture unit is `evidence/<date>/<name>`, or the whole date directory when it holds a capture's
files itself; a link from a capture's own README does not count. Run `scripts/check.sh` after
moving a unit.

## Change the draft

Edit the execution-apis fork, run its build/tests, commit and push `feat/trace`, then:

```sh
uv run python scripts/pin_spec.py ../execution-apis
uv run python scripts/check_schema.py
uv run python scripts/build_reports.py
```

Pass the actual checkout path. Pinning refuses a dirty spec checkout and checks that its
generated file agrees with a fresh build. The generated trace-only OpenRPC document is an
immutable build artifact; edit YAML in the fork, not this file. Commit the new lock, artifact,
assertion updates and regenerated reports together.

The `spec` chain under `fixtures/chains` is the draft's own test chain at the pinned commit. When a
pin changes that chain, import it again and regenerate the corpus that runs on it:

```sh
uv run python scripts/import_spec_chain.py ../execution-apis
uv run python scripts/build_probe_fixtures.py
uv run python scripts/build_boundary_fixtures.py
uv run python scripts/build_scenario_fixtures.py
```

## Rebuild the boundary chains

Use a clean checkout of Hive at the `hive_commit` in the
[client lock](../evidence/2026-12-10/eval/clients.lock.json). Set `HIVE` to its absolute
path. The generator needs a new output directory and uses only Hive fixture accounts.

```sh
cp fixtures/generators/boundaries_test.go "$HIVE/cmd/hivechain/"
out=$(mktemp -d)/chains
(cd "$HIVE" && TRACE_BOUNDARY_OUTPUT="$out" go test ./cmd/hivechain -run '^TestTraceBoundaries$' -count=1)
for name in history reinclude-a reinclude-b transition; do
  diff -r "fixtures/chains/$name" "$out/$name"
done
uv run --locked python scripts/build_scenario_fixtures.py
uv run --locked python scripts/build_boundary_fixtures.py
uv run --locked python scripts/build_pending_fixtures.py
uv run --locked trace-interop verify
```

The comparison includes the Engine payloads for both replacement heads. Keep this
generator checkout separate from the clean upstream replay checkout.

## Track client fixes

[`decisions/fixes.json`](../decisions/fixes.json) lists related PRs with their client family
(`null` for specification, test-suite and other repositories no measured build consumes) and the
decisions they address. A library PR that reaches several clients has one entry per client, each
with that client’s decisions, cases and uptake. List a decision under `partial` as well when the PR leaves part of that
client’s measured difference unaddressed. `depends_on` lists prerequisite or stacked PRs and
`conflicts_with` PRs that cannot both merge as written (recorded on both sides); both must name
PRs in the file, and dependencies may not form a cycle. `libraries` maps each library repository
to the crates it publishes and the repositories that consume them, so a library PR’s path to its
client (revm → revm-inspectors → Reth, Alloy → Reth) follows from its repository.

Each PR has a stage: open, merged, released (library PRs), in client, in measured build and
verified. [`scripts/refresh_fixes.py`](../scripts/refresh_fixes.py) records the network facts in
each merged PR’s `uptake`: the first release tag carrying it at each library hop, the client
default-branch commit whose `Cargo.lock` first pins those releases, and, for each measured build of
the current reports, whether the build contains it (merge-commit ancestry, or its lockfile for a
library PR). A PR merged into another PR’s branch counts through that PR’s merge. Report generation
stays offline and fails when a measured build has no recorded facts. A PR is verified on a build
that contains it when every decision it covers completely agrees there; a partial PR, or one with no
decisions, needs `verified_cases` (`corpus/case` ids whose checks on its decisions must all match;
never an empty list). A fix that no captured case isolates has none and says so in its note.

Report generation renders [client fixes](client-fixes.md) from it, one section per client with
its stages and a Mermaid diagram of release steps and PR order, and shows 🛠️ Fix submitted for a
differing or partially assessed build while a non-partial tagged PR is open or merged but not yet
in that build; partial PRs are linked without replacing ⚠️ or 🟡. Captured checks and
harmonization milestones are unchanged. The [progress table](../reports/README.md#progress)
groups results by PR and policy status. The chart in `reports/progress.svg` counts agreements shared
with stable, agreements on dev only, differences on dev and unmeasured decisions. Each bar covers
one development build. With no measured release, all agreements count as dev only and stable shows a dash.
The two score columns compare like channels and show gains and losses separately so an equal
number of gains cannot hide a regression. The first capture of a channel establishes its
baseline. `reports/progress.json` holds the same outcomes, plus each development and stable
build's agreements and the decisions it gained and lost since the previous matrix. Refresh PR states and uptake facts from GitHub after each new capture, then regenerate:

```sh
uv run python scripts/refresh_fixes.py
uv run python scripts/build_reports.py
```

## Record client positions

[`decisions/status.json`](../decisions/status.json) keeps each decision's overall policy status
and, separately, what each native client team has said about it:

```json
"positions": {"erigon": {"position": "agree", "note": "Agrees, provided ...",
                         "sources": [{"label": "Erigon’s trace API review", "url": "https://..."}]}}
```

`position` is `agree`, `conditional` or `object`; the note records any conditions, and every
position needs a source. Record only stated positions. A merged, non-partial PR in `fixes.json`
already counts as agreement by implementation for its client and decisions, so it is not repeated
here; a recorded position takes precedence and keeps the PR among its sources. Decision pages and
the [decision index](../decisions/README.md) show the positions, with “no response” for the rest.

## Evaluate Geth

Geth shipped the namespace from [#35791](https://github.com/ethereum/go-ethereum/pull/35791)
in [v1.17.12](https://github.com/ethereum/go-ethereum/releases/tag/v1.17.12).
The matrix resolves the latest stable `ethereum/client-go` image by version and digest
and builds master locally on Linux. The same cases, schemas and assertions apply to both.
Matrices before 2026-12-05 built the draft branch `banteg/go-ethereum`
`feat/trace` instead. The runner adds `trace` to the pinned Hive Geth adapter's
HTTP/WebSocket API lists. It does not change any running node configuration.

```sh
git clone https://github.com/ethereum/go-ethereum ../geth-trace
# For an exact reproduction, check out source.commit from the recorded Geth lock.
uv run python scripts/build_geth.py --source ../geth-trace --ref refs/heads/master \
  --output runs/geth.lock.json
uv run trace-interop run --lock runs/geth.lock.json \
  --corpus initial --output runs/geth-initial
```

The builder copies a source snapshot, compiles with Go 1.26.1 and CGO disabled,
and records the source commit, content hash, binary hash, base-image digest,
recipe and local Docker image ID. Dirty builds require `--allow-dirty` and are
marked as development captures. Published comparison runs use committed source.
No image is pushed to a registry. The runner checks the exact local image ID
before starting Hive.

To reproduce a published binary, check out its clean source commit and pass
`--reference locks/geth-trace.json` to the builder with a fresh `--output` path.
This reuses the recorded base image and checks source and binary hashes. Docker
metadata may give the rebuilt image a new ID; use the newly generated lock for
that run. Retain the original lock and observations unchanged.

`trace_get` assertions compare with the same transaction's `trace_transaction`
response where available. Precompile inclusion can shift sibling indexes, so a
path called “positive” in a frozen corpus is not assumed to exist in every client.
The reference must first contain the frozen transaction roots and the call-tree fixture’s required ordinary calls, creation and self-destruct. A missing or unanchored reference is unassessed. These minimum anchors prevent joint omission from passing; they are not a general proof of full trace correctness.

The [long history scenario](scenarios.md#unavailable-historical-state) verifies
unavailable-history behavior on Geth. Filter results measure correctness only.

## Report inventory and assertion coverage

`reports.lock.json` selects the retained run directories used by both report generation
and `trace-interop verify`. Besides the matrix's runs it may select a focused capture made with
the matrix's own builds (`run_matrix.py --reproduce-lock`): one of a corpus the matrix lacks, or a
recapture that replaces the matrix's run of a corpus, which must resend every request that run sent. Its `previous` field names the matrix that
[changes since the previous matrix](../reports/changes.md) compares against, and `previous_runs` the runs last published for it, focused captures included: report generation
assesses those runs with the same code, ledger and draft, and lists the captured
verdicts that changed per decision and build, plus new, updated and removed builds. Ledger references use `corpus/case` identities and must be
nonempty and present in those runs. Original evidence is checksum verified and never
rewritten. A captured case is assessed with the current corpus definition when its request
is identical, so a corrected expectation in a regenerated corpus reassesses old evidence;
a case whose request has changed keeps the definition it was captured with. Report eligibility is recalculated from the recorded head and independent
scenario controls; `capture_eligible` keeps the old decision for comparison.

Malformed requests are checked against the pinned request schemas. Semantic assertions
and result-schema validation remain separate: valid JSON does not prove correct execution.
A declared topic case without an evaluated assertion is `unassessed`; mixing it with
matching checks yields “Partially assessed”, not agreement. The technical appendix also
counts all selected trace observations, including missing responses and ineligible setup, with no assertion at all. This makes remaining coverage
gaps explicit rather than implying that every ledger recommendation is implemented.


Harmonization requires every declared case on one immutable image per client/channel.
The most recently captured build is selected using capture timestamps across all corpora;
passing cases from earlier builds cannot fill its gaps. Missing build identity or timestamps
prevent a harmonization badge. Historical run completeness is retained separately from
current report eligibility, so stronger setup rules can make an old capture unassessed.

Fixture-specific checks compare known REVERT bytes and gas, signed marker storage and
executed VM opcodes, and retained precompile child identity/value/outcome. Their independent
anchors live in `trace_interop/oracles.py` and the frozen corpora. Regression tests jointly
corrupt references and target responses, remove requested outputs, and preserve schema-valid
shapes so schema validation cannot mask weak semantic assertions.

See [assertion models](assertion-models.md) for independent chain decoding, bounded
VM execution, exact fee/account models, blocked/control dispositions and model
limits. `scripts/run_matrix.py --output runs/coverage-matrix` runs the complete
freshly resolved matrix and retains every incomplete capture for inspection.
