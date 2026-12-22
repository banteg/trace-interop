import json
import statistics
import sys
from pathlib import Path

records = [
    json.loads(line)
    for name in sys.argv[1:]
    for line in Path(name).read_text().splitlines()
]
builds = [row for row in records if "iteration" not in row]
assert builds and all(b == builds[0] for b in builds)
assert all(
    rev in builds[0][key]
    for key, rev in [("main", "46a1f59"), ("base", "0627aa6"), ("pr", "3045e76")]
)
samples = [row for row in records if "iteration" in row]
assert len(samples) == 78
for window, start in [("near", 3097), ("far", 97)]:
    group = [r for r in samples if r["window"] == window]
    assert len({r["full_sha256"] for r in group}) == 1
    assert all(
        r["count"] == r["rewards"] == 1000
        and r["start"] == start
        and r["end"] == start + 999
        for r in group
    )
    print(window, group[0]["full_sha256"])
    for lo, hi in [(1, 13), (1, 7), (7, 13)]:
        med = {}
        print(f"Rounds {lo} to {hi - 1}")
        for b in ["main", "base", "pr"]:
            rows = [r for r in group if r["build"] == b]
            assert [r["iteration"] for r in rows] == list(range(13))
            values = [r["seconds"] for r in rows[lo:hi]]
            med[b] = statistics.median(values)
            print(
                b,
                "median",
                round(med[b], 4),
                "min",
                round(min(values), 4),
                "max",
                round(max(values), 4),
            )
        for b in ["main", "base"]:
            print("PR vs", b, round(med["pr"] / med[b], 3))
