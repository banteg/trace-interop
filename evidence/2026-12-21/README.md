# Truncated PUSH instructions in vmTrace

The [December 10 Nimbus build](../2026-12-10/eval/clients.lock.json) drops the missing bytes when a PUSH instruction runs out of code. The [development image](nimbus/clients.lock.json) built at [Nimbus #5364](https://github.com/status-im/nimbus-eth1/pull/5364) pads them on the right. The value is observable in the final step’s `ex.push`. Execution ends before another instruction can use the word.

## Results

Each request uses `trace_call` with creation input and all three trace types. The table shows the final pushed word. The first program also executes PUSH0 and a complete PUSH2, which produce `0x0` and `0x1234` on both builds.

| Probe | Bytes after the final opcode | Pinned Nimbus e2f4acfe | Nimbus 06173bae |
| --- | --- | --- | --- |
| [PUSH2](../../reports/cases/probes-prague/vm-push2-short.md) | `12` | `0x12` | `0x1200` |
| [PUSH32](../../reports/cases/probes-prague/vm-push32-short.md) | 31 copies of `aa` | 31 copies of `aa` | 31 copies of `aa`, then `00` |
| [PUSH32](../../reports/cases/probes-prague/vm-push32-empty.md) | None | `0x0` | `0x0` |

The [Prague recapture](recapture/probes-prague/manifest.json) sent 142 requests to each of the 12 pinned builds. All [1,704 replies](recapture/probes-prague/summary.json) arrived and all builds passed setup. The 1,668 parsed responses for existing requests matched the [original capture](../2026-12-10/eval/probes-prague/manifest.json). The other 11 builds returned the expected stack words in all three new cases. Both Besu builds still omit the opcode name, a separate [H21](../../reports/decisions/H21.md) difference.

The [separate Nimbus check](nimbus/probes-prague/manifest.json) received [22 replies](nimbus/probes-prague/summary.json) including controls. It confirms the stack fix on the merge commit. The [report inventory](../../reports.lock.json) uses only the pinned builds. Other [H20](../../reports/decisions/H20.md) differences remain. The pinned upstream Hive fixture adapter does not enable the Nimbus trace namespace.

## Reproduction

Use the [capture environment](../../docs/usage.md#run-the-matrix) with the [harness revision](https://github.com/banteg/trace-interop/tree/101a30e0256928c0bf7691929b78f69b6026de95) and a fresh output directory. The matrix lock includes a locally built Geth image.

```sh
uv run --locked trace-interop run --corpus probes-prague \
  --lock evidence/2026-12-10/eval/clients.lock.json --output runs/prague-pinned
uv run --locked trace-interop run --corpus probes-prague --case '^vm-push' \
  --lock evidence/2026-12-21/nimbus/clients.lock.json --output runs/prague-nimbus
```
