"""Compare rolling replay against main and the per-block PR on the same ranges."""

import json
import statistics
import sys
from pathlib import Path

data = [json.loads(l) for l in Path(sys.argv[1]).read_text().splitlines()]
assert len(data) == 79 and set(data[0]) == {"main", "pr", "rolling"}
assert all(r["seconds"] > 0 for r in data[1:])
print(data[0])
for w, start in [("near", 3097), ("far", 97)]:
    group = [r for r in data[1:] if r["window"] == w]
    assert len({r["full_sha256"] for r in group}) == 1
    assert all(
        r["count"] == r["rewards"] == 1000
        and r["start"] == start
        and r["end"] == start + 999
        for r in group
    )
    print(w, group[0]["full_sha256"])
    for lo, hi in ((1, 13), (1, 7), (7, 13)):
        stats = {}
        for b in ["main", "pr", "rolling"]:
            rows = [r for r in group if r["build"] == b]
            assert [r["iteration"] for r in rows] == list(range(13))
            v = [r["seconds"] for r in rows[lo:hi]]
            stats[b] = statistics.median(v)
            print(f"{lo}-{hi - 1} {b}: {stats[b]:.4f} ({min(v):.4f} - {max(v):.4f})")
        for b in ["main", "pr"]:
            print(f"rolling vs {b} {stats['rolling'] / stats[b] - 1:+.2%}")
