"""Check the ledger summary and replay assertions on the retained Hive responses."""

import gzip
import json
from pathlib import Path

root = Path(__file__).resolve().parent
assessment = json.loads((root / "assessment.json").read_text())
for topic, count in [("H27", 6), ("H28", 14)]:
    details = assessment[topic]
    assert len(set(details["cases"])) == count
    for case in details["cases"]:
        assert details["results"][case].get("matches")
    for statuses in details["results"].values():
        assert statuses.keys() <= {"control", "matches", "not_applicable"}
    print(topic, count, "ledger cases passed")


def observations(corpus):
    with gzip.open(root / (corpus + ".json.gz")) as f:
        return {k: v["response"]["result"] for k, v in json.load(f).items()}


credit = observations("transition")
assert credit["filter-credit"] == credit["block-2"] + credit["block-3"]
calls = [t for t in credit["block-3"] if t["type"] == "call" and not t["traceAddress"]]
assert [int(t["result"]["output"], 16) for t in calls] == [10**18, 0x0DE0498FFA047FD6]
data = observations("mined-probes")
short = data["block-1"] + data["block-2"]
assert data["system-all"] == sum((data[f"block-{i}"] for i in range(1, 7)), [])
assert data["system-range"] == short
assert data["system-page"] == short[1:3]
assert data["system-to"] == [
    t for t in short if t["action"].get("to") == "0x" + "2935".zfill(40)
]
head = data["header-two"]
for i, (field, name) in enumerate(
    [("parentBeaconBlockRoot", "beacon-root-read"), ("parentHash", "history-read")]
):
    frames = [t for t in short if t.get("transactionHash") == head["transactions"][i]]
    assert [t["traceAddress"] for t in frames] == [[], [0]]
    assert all(
        t["result"]["output"] == head[field] and not t.get("error") for t in frames
    )
    call = data["debug-" + name]
    receipt = data["_control/receipt-" + name]
    assert (
        receipt["status"] == "0x1"
        and call["output"] == call["calls"][0]["output"] == head[field]
    )
    assert (
        data["replay-block-2"][i]["output"]
        == data["replay-" + name]["output"]
        == head[field]
    )
    assert (
        int(receipt["gasUsed"], 16)
        == int(call["gasUsed"], 16)
        == int(frames[0]["result"]["gasUsed"], 16) + 21000
    )
print("Withdrawal, system reads, receipt gas, range, page and recipient checks passed")
