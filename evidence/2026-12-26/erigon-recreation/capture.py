"""Capture a custom chain without changing the selected report runs."""

from pathlib import Path
from types import SimpleNamespace
import datetime as dt
import fcntl
import sys

from trace_interop import cli
from trace_interop.cli import read, write, sha, ROOT, HIVE, run

base = Path(__file__).resolve().parent
chain = base / "chain"
out = Path(sys.argv[1]).resolve()
lock = read(base / "clients.lock.json")
assert lock["hive_commit"] == HIVE
head = read(chain / "headblock.json")
setup = read(chain / "setup.json")
template = ROOT / "fixtures/chains/mined-probes"
env = read(template / "forkenv.json")
env.update(HIVE_CANCUN_TIMESTAMP="50", HIVE_PRAGUE_TIMESTAMP="60")
write(chain / "forkenv.json", env)
fcu = read(template / "headfcu.json")
fcu["params"][0] = {key: head["hash"] for key in fcu["params"][0]}
write(chain / "headfcu.json", fcu)
cases = []


def rpc(name, method, params, **extra):
    cases.append(dict(name=name, request=dict(jsonrpc="2.0", id=1, method=method, params=params), **extra))


rpc("_control/head", "eth_getBlockByNumber", [head["number"], False])
rpc("_control/latest", "eth_getBlockByNumber", ["latest", False])
rpc("_control/version", "web3_clientVersion", [])
rpc("_control/block", "eth_getBlockByNumber", ["0x2", False])
target = setup["target"]
for n in [1, 2]:
    rpc(
        "_control/slot-" + str(n),
        "eth_getStorageAt",
        [target, "0x0", hex(n)],
        expected_control="0x" + format(7, "064x"),
    )
rpc("_control/code", "eth_getCode", [target, "0x1"])
for i, r in enumerate(setup["receipts"]):
    tx = r["transactionHash"]
    rpc("_control/receipt/" + str(i), "eth_getTransactionReceipt", [tx])
    rpc("single/" + str(i), "trace_replayTransaction", [tx, ["trace", "stateDiff"]])
for label, types in [("trace", ["trace"]), ("both", ["trace", "stateDiff"]), ("diff", ["stateDiff"])]:
    rpc("block/" + label, "trace_replayBlockTransactions", ["0x2", types])
    calls = []
    for n in range(6):
        msg = {"from": setup["sender"], "to": setup["factory"] if n % 3 == 1 else target, "gas": "0x30d40"}
        if n % 3 == 2:
            msg["data"] = "0x01"
        calls.append([msg, types])
    rpc("many/" + label, "trace_callMany", [calls, "0x1"])
rpc("control/read-before", "trace_callMany", [[calls[2]], "0x1"])
clients = {k: lock["clients"][k] for k in sys.argv[2:]} if len(sys.argv) > 2 else lock["clients"]


def now():
    return dt.datetime.now(dt.timezone.utc).isoformat()


if run("git", "status", "--porcelain", cwd=ROOT, capture=True):
    raise ValueError("Use a clean tracker checkout and keep the scratch directory outside it")
inputs = {p.name: sha(p) for p in chain.iterdir() if p.suffix in [".go", ".json", ".rlp"]}
manifest = dict(
    format=1,
    started_at=now(),
    corpus=None,
    probe="storage-recreation",
    selected_cases=cases,
    head=head,
    clients=clients,
    hive_commit=HIVE,
    source_commit=run("git", "rev-parse", "HEAD", cwd=ROOT, capture=True).strip(),
    source_dirty=False,
    runner_sha256=sha(Path(cli.__file__)),
    driver_sha256=sha(Path(__file__)),
    inputs=inputs,
)
with (ROOT / ".cache/run.lock").open("w") as guard:
    fcntl.flock(guard, fcntl.LOCK_EX | fcntl.LOCK_NB)
    out.mkdir()
    manifest.update(
        cli.capture_hive(
            out,
            SimpleNamespace(corpus="storage-recreation", timeout="15m"),
            {"cases": cases},
            chain,
            cases,
            clients,
            head,
            manifest,
        )
    )
manifest["finished_at"] = now()
write(out / "manifest.json", manifest)
s = cli.collect(out)
print(s["versions"], s["scenario"], s["exchange_count"])
if not s["complete"]:
    raise ValueError("Incomplete Hive run")
