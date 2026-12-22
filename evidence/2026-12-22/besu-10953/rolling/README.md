# One rolling state for Besu trace_filter

[Download the patch](rolling.patch) · [Review request on Besu #10953](https://github.com/besu-eth/besu/pull/10953#issuecomment-6763134386) · [Raw timings](timings.jsonl) · [Summary](results.txt)

The prototype applies to [3045e7626d](https://github.com/besu-eth/besu/commit/3045e7626d545cf1b0580a9ef58c30889f10eaf4).
It opens the first parent state once and uses one ordered execution pipeline for the range.
Each block gets its own fork rules and pre-execution, including empty blocks. Transaction
updates commit to the disposable state. Before the next block, the execution stage applies
withdrawals, execution requests and rewards. It checks parent links and never persists the
replayed state. The tests cover using only the first parent when later snapshots are unavailable.

## Measurements on 22 December 2026

Median time per 1,000-block request after one warm-up per range and build, with 12 measured
requests per cell. Percentages compare unrounded medians.

| Inclusive range | Main 46a1f592e0 | PR 3045e7626d | PR + patch | Patch vs main | Patch vs PR |
| --- | ---: | ---: | ---: | ---: | ---: |
| 3,097–4,096 (at head) | 1.158 s | 0.881 s | 1.122 s | −3.1% | +27.5% |
| 97–1,096 (ends 3,000 blocks behind head) | 1.116 s | 1.971 s | 1.130 s | +1.3% | −42.7% |

All 78 responses matched the [first benchmark](../README.md) by range, including 1,000 calls
and 1,000 reward records each. The new comparison used fresh databases. The PR was fastest
near the head in this run. Its near-head median was 1.789 s in the first run and 0.881 s here.
The older range took 0.933–27.469 s on the PR and 1.112–1.169 s with the patch. In the last
six rounds the older-range medians were 1.471 s and 1.117 s respectively.

The light, synthetic Prague chain has one storage-writing transaction per block. These
numbers do not predict mainnet latency. The patch changes both pipeline lifetime and state
access, so the comparison cannot attribute the time difference to trie log rollback alone.
Nonempty request queues, ommer rewards and transaction-heavy blocks warrant further testing.

## Correctness

The [Hive assessment](assessment.json) covers all 6 [H27](../../../../reports/decisions/H27.md)
and 14 [H28](../../../../reports/decisions/H28.md) ledger cases. There were 22 matching H27
assertions and 62 matching H28 assertions across seven corpora, plus five controls.
The [focused Java tests](java-tests.txt) had 1,334 passes and one skipped Forest HTTP test.

The [transition exchanges](transition.json.gz) check a 1 ETH withdrawal and a spend in the
following block. The [mined-probes exchanges](mined-probes.json.gz) check the parent beacon
root, parent hash, receipt gas, pagination and recipient filtering. All 25 records in the
six-block filter matched the concatenated individual block traces. These files contain the
requests and decoded RPC responses for the additional checks. The assessment records counts
for the broader tracker run.

Run these checks here with Python 3. They verify the stored ledger summary and replay
the extra assertions, then recompute the timings.

```sh
python3 check.py
python3 analyze.py timings.jsonl | diff -u results.txt -
```

## Apply and rerun

In a clean Besu checkout at 3045e7626d, set `patch` to the downloaded patch path and run
the following with JDK 25.

```sh
git apply --check "$patch"
git apply "$patch"
./gradlew :installDist :ethereum:api:test --tests '*TraceFilterTest' --tests '*TracerTest' --tests '*TraceJsonRpcHttpBySpecTest'
```

Use the [same chain preparation, host settings and two unmodified builds](../README.md#reproduce).
From a fresh prepared directory, launch main and pr as before. Use the following command
in a separate terminal for the third node on port 18902 in place of the merge base.
Here `bench` is the absolute path to the directory containing `prepare.sh`.

```sh
bash "$bench/launch.sh" rolling /path/to/patched-besu
```

Wait for all nodes to reach block 4,096, then run the commands below from the prepared
directory. Stop the three nodes when done. Requests run serially, rotating build order
and alternating range order. The test nodes stayed up throughout the run. A three-block
smoke request on each node before and after the benchmark also matched.

```sh
python3 "$bench/run.py" --rolling 12 > new.jsonl
python3 "$bench/rolling/analyze.py" new.jsonl
```

The patched working tree was built before its local commit, so its version string matches
the PR. We verified the Ethereum API JARs on the running JVM classpaths. Only the patched
JAR contained RollingTraceStep.

| Build | Ethereum API JAR SHA-256 |
| --- | --- |
| Main | `7a0ffb872bd9e60ca610e7a48ca75e76fc951d26818d6a50cc94af5486b811a2` |
| PR | `eeace32aff696b0a7a4c7a4076f2c67389490e03ddb7ad42f437b8c45cb6f91e` |
| PR + patch | `dae07c09505f0e166e2b06a8d38e8fc23bd1ab100e6c216c659fc48719d762a4` |
