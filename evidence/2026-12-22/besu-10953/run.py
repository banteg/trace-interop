import argparse
import hashlib
import http.client
import json
import time
from pathlib import Path

ports = {"main": 18901, "base": 18902, "pr": 18903}
index = {
    int(i): (bh, th, int(g))
    for i, bh, th, g in (l.split() for l in Path("blocks.tsv").read_text().splitlines())
}
windows = {"near": 3097, "far": 97}


def rpc(build, method, params):
    h = http.client.HTTPConnection("127.0.0.1", ports[build], timeout=1850)
    payload = json.dumps(dict(jsonrpc="2.0", method=method, params=params, id=1))
    t = time.perf_counter_ns()
    h.request("POST", "/", payload, {"Content-Type": "application/json"})
    response = h.getresponse()
    body = response.read()
    elapsed = (time.perf_counter_ns() - t) / 1e9
    h.close()
    assert response.status == 200, (response.status, body[:200], elapsed)
    data = json.loads(body)
    assert "result" in data, (data, elapsed)
    return data["result"], elapsed, len(body)


def check(build):
    ver = rpc(build, "web3_clientVersion", [])[0]
    head = rpc(build, "eth_getBlockByNumber", ["latest", False])[0]
    assert int(head["number"], 16) == 4096 and head["hash"] == index[4096][0]
    return ver


def measure(build, start, n):
    r, s, size = rpc(
        build, "trace_filter", [dict(fromBlock=hex(start), toBlock=hex(start + n - 1))]
    )
    rows = r
    r = [t for t in rows if t["type"] != "reward"]
    rewards = [t for t in rows if t["type"] == "reward"]
    assert not rewards or [t["blockHash"] for t in rewards] == [
        index[i][0] for i in range(start, start + n)
    ]
    assert len(r) == n, (len(r), r[:1])
    for height, trace in enumerate(r, start):
        bh, th, gas = index[height]
        assert (
            trace["blockHash"] == bh
            and trace["transactionHash"] == th
            and int(str(trace["blockNumber"]), 0) == height
        ), (height, trace)
        assert (
            trace["type"] == "call"
            and trace["traceAddress"] == []
            and not trace.get("error")
        ), (height, trace)
        assert (
            trace["result"]["output"] == f"0x{height:064x}"
            and int(trace["result"]["gasUsed"], 16) == gas - 21000
        ), (height, trace)
    digest = hashlib.sha256(
        json.dumps(r, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()
    return dict(
        build=build,
        start=start,
        end=start + n - 1,
        seconds=s,
        count=len(r),
        rewards=len(rewards),
        full_sha256=hashlib.sha256(
            json.dumps(rows, sort_keys=True).encode()
        ).hexdigest(),
        size=size,
        sha256=digest,
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("last", type=int)
    parser.add_argument("first", type=int, nargs="?", default=0)
    parser.add_argument("--rolling", action="store_true", help="use rolling instead of base on port 18902")
    args = parser.parse_args()
    if args.rolling:
        ports = {"main": 18901, "rolling": 18902, "pr": 18903}
    versions = {b: check(b) for b in ports}
    print(json.dumps(versions), flush=True)
    for i in range(args.first, args.last + 1):
        order = list(ports)
        for b in order[i % 3 :] + order[: i % 3]:
            for w in ["near", "far"] if i % 2 == 0 else ["far", "near"]:
                print(
                    json.dumps(
                        dict(iteration=i, window=w, **measure(b, windows[w], 1000))
                    ),
                    flush=True,
                )
