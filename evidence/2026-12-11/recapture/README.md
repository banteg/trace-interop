# Chain A recapture

The [original run](../../2026-12-10/eval/a/summary.json) recorded 36 transport failures on
Nimbus. The [new run](a/summary.json) uses the same 12 images and the same 94 requests
per image. The simulator waits for the RPC head after initial forkchoice and runs the
interrupted check last on every build. This keeps an interruption from hiding unrelated
results. No request is omitted or retried in the run.

All 1,092 previously answered exchanges returned the same parsed response. Nimbus
returned 22 more results and 13 more RPC errors. One exchange still failed at the
transport layer. The [manifest](a/manifest.json) and [wire observations](a/observations.json.gz)
retain it. The run stays marked incomplete. The [report selection](../../../reports.lock.json)
uses the entire recapture for this corpus. The original run remains intact.

Reproduce on the [prepared host](../../../docs/usage.md#run-the-matrix) with a fresh output
directory. The command exits nonzero for an incomplete capture and retains its evidence.

```sh
uv run trace-interop run --lock evidence/2026-12-10/eval/clients.lock.json \
  --corpus a --output runs/chain-a
```
