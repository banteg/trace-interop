# Trace checks on December 25, 2026

The [revised Amsterdam storage fixture](https://github.com/ethereum/execution-apis/commit/9325ebeff63df851861d93cb7f66f6ad481fee9a) uses a 1M gas budget to avoid assuming a particular gas cap. The generated schema and draft notes are unchanged. [Execution APIs #895](https://github.com/ethereum/execution-apis/pull/895) remains under review.

[Replaying the 26 fixtures](../../docs/usage.md#replay-the-upstream-fixtures) on the ten eligible [December 23 builds](../2026-12-23/eval/clients.lock.json) gave **215 passes in 260 trace checks**. Every build passed and failed the same fixtures as [before](../2026-12-23/fixtures/summary.json). All ten clients launched. The [Hive results](fixtures/summary.json) supersede the previous fixture replay. The [Nethermind PR comparison](../2026-12-24/nethermind-16757/README.md) is a separate source build.

The [Nimbus checks](nimbus/README.md) use the tracker's own scenarios. The [decision matrix](../../reports.lock.json) still measures the December 23 builds.
