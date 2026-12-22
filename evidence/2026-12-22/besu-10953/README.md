# Besu #10953 · 1,000-block `trace_filter` on Bonsai

The [follow-up experiment](rolling/README.md) compares the same PR and main with a
[rolling-state patch](rolling/rolling.patch) using fresh databases and the same two ranges.

On 22 December 2026 we tested the [range replay change](https://github.com/besu-eth/besu/pull/10953#issuecomment-6763134386)
on a 4,096-block synthetic Prague chain. All three builds returned the same traces for each range.
The PR took longer at the median and its timings varied more between requests.

| Inclusive range | Main | Merge base | PR | PR vs main | PR min–max |
| --- | ---: | ---: | ---: | ---: | ---: |
| 3,097–4,096 (at head) | 1.180 s | 1.183 s | 1.789 s | +52% | 0.722–5.321 s |
| 97–1,096 (ends 3,000 blocks behind head) | 1.121 s | 1.116 s | 1.931 s | +72% | 0.899–9.901 s |

Each median covers 12 requests after one warm-up per build and range. Percentages compare
unrounded medians. The gap narrowed on repeat. In rounds 1–6 the PR medians were 2.35× and
2.37× main, respectively. In rounds 7–12 they were 1.08× and 1.34×. The nodes stayed up
and caches were left intact. These timings cannot separate JVM warm-up, caching and host load.

**Scope.** Every block has one empty-input call that stores its height in a fresh slot and
returns it (43,120 receipt gas). This light workload makes per-block overhead visible.
It cannot predict mainnet latency, the cost of transaction-heavy blocks or disk contention
during sync. The calls do not depend on pre-execution or withdrawals. The [system reads and
withdrawal checks](https://github.com/besu-eth/besu/pull/10953#issuecomment-7932928489)
exercise those effects separately.

## Check the measurements

Run from this directory with Python 3. The [raw timings](timings.jsonl) retain three version
headers from consecutive batches (rounds 0–3, 4–6, 7–12). [The summary](results.txt)
includes warm-up-excluded ranges and ratios for both halves and the combined sample.

```sh
python3 analyze.py timings.jsonl | diff -u results.txt -
```

Each of the 78 requests returned 1,000 root calls and 1,000 reward records. The runner checked
each call against the generated block and transaction hashes, height, output and execution gas.
The full JSON result digest, including rewards, matched across builds and repetitions within
each window. Only the inclusive `fromBlock` and `toBlock` parameters were set.
Elapsed time covers a fresh loopback HTTP connection through reading the last response byte.
JSON decoding and validation occur outside the timer. Requests ran serially, rotating the
build order and alternating the window order. One single-block request on main checked the
response format before round zero.

## Reproduce

| Build | Revision | HTTP port |
| --- | --- | ---: |
| main | [46a1f592e0](https://github.com/besu-eth/besu/commit/46a1f592e04010a2531f8cfe4f49ee7f7f794314) | 18901 |
| base | [0627aa6a68](https://github.com/besu-eth/besu/commit/0627aa6a687b1074b9da5dc05480cbbbad157537) | 18902 |
| pr | [3045e7626d](https://github.com/besu-eth/besu/commit/3045e7626d545cf1b0580a9ef58c30889f10eaf4) | 18903 |

The run used Fedora on an Intel Core Ultra 9 185H with NVMe and Temurin 25.0.4.1+1.
Build each revision in its own checkout with JDK 25 and `./gradlew :installDist`.
[launch.sh](launch.sh) gives each JVM 2–8 GiB of heap and six active processors. Each
node uses a separate Bonsai database with peer networking disabled. We raised the history
limit from 512 to 5,000 blocks and disabled trie log pruning so both windows were available.
The HTTP timeout was 1,800 seconds.

From this directory, generate the chain in a fresh directory with Go (tested with 1.27.4),
jq, sha256sum and a clean [Hive checkout](https://github.com/ethereum/hive/tree/43ea47bef5761351e3da7b726050ea80ab362c52)
at `43ea47bef5761351e3da7b726050ea80ab362c52`. The [generator](generate.go) uses Hive's pinned
go-ethereum and the [mined-probes genesis](../../../fixtures/chains/mined-probes/genesis.json).
The preparation script checks the [chain, mapped genesis and transaction index](SHA256SUMS).

```sh
bench=$PWD
work=$(mktemp -d)
cd "$work"
bash "$bench/prepare.sh" /path/to/hive
```

With `JAVA_HOME` set to JDK 25, start the nodes in the same shell. Wait for all three to
finish importing block 4,096 before running the benchmark. The runner verifies the head hash.

```sh
bash "$bench/launch.sh" main /path/to/main >main.log 2>&1 & main_pid=$!
bash "$bench/launch.sh" base /path/to/base >base.log 2>&1 & base_pid=$!
bash "$bench/launch.sh" pr /path/to/pr >pr.log 2>&1 & pr_pid=$!
```

```sh
python3 "$bench/run.py" 12 > new.jsonl
python3 "$bench/analyze.py" new.jsonl
kill "$main_pid" "$base_pid" "$pr_pid"
```
