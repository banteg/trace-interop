# Besu VM memory comparisons

All four builds ran the same 64 requests. The [client lock](clients.lock.json)
identifies the common parent and each PR head. The last row uses a
[local merge](combined/clients.lock.json) with both changelog lines retained.
The source code merged cleanly. The combined commit exists only in the test checkout.

| Build | Copy cases [#11286](https://github.com/besu-eth/besu/pull/11286) | Call memory [#11350](https://github.com/besu-eth/besu/pull/11350) |
| --- | ---: | ---: |
| [Parent 49b3d006](https://github.com/besu-eth/besu/commit/49b3d0069bec2b70a41fdd8e4779a80ffc16224e) | 2/9 | 4/14 |
| [Copy c5b2e992](https://github.com/banteg/besu/commit/c5b2e992944590d66a56f710f40e9e9f93575bcf) | 9/9 | 4/14 |
| [Call memory 5b9c9b26](https://github.com/banteg/besu/commit/5b9c9b265384a65960469f7bcf47cef2c39bd202) | 2/9 | 14/14 |
| Both, tree `9d723c49` | 9/9 | 14/14 |

The counts are the H20 cases listed for each PR in the [tracker](../../../decisions/fixes.json).
The copy cases cover the MCOPY destination, overlap and zero-length operations
immediately after a call. The other group covers output windows of zero, one and
four bytes, immediate writes by the caller and calls into accounts without code.
The [regression test](../../../tests/test_boundaries.py) verifies each group
against all four sets of replies. All 256 exchanges including controls completed.

| Corpus | Three separate builds | Combined build |
| --- | --- | --- |
| VM edges | [81 exchanges](vm-edges/manifest.json) | [27 exchanges](combined/vm-edges/manifest.json) |
| Chain A | [66 exchanges](a/manifest.json) | [22 exchanges](combined/a/manifest.json) |
| Coverage | [45 exchanges](coverage/manifest.json) | [15 exchanges](combined/coverage/manifest.json) |

## Reproduction

Build each checkout with JDK 25 and `./gradlew :installDist`. To reconstruct
the combined tree, merge the call-memory head into the copy head, keeping the
#11286 entry immediately before #11350 in CHANGELOG.md. Check `git write-tree` against
the combined lock. The library hash is the SHA-256 of the sorted jar inventory
from `build/install/besu/lib`, one line per file with its SHA-256, two spaces,
the filename and a newline. The distribution replaces the entire bin and lib
directories in the pinned December 10 Besu runtime. Check `besu --version`
and record the local image IDs in a fresh lock before replaying on the Hive host.

```sh
uv run trace-interop run --lock runs/besu.lock.json --corpus vm-edges --output runs/vm-edges
uv run trace-interop run --lock runs/besu.lock.json --corpus a --case '^call-mcopy$' --output runs/a
uv run trace-interop run --lock runs/besu.lock.json --corpus coverage \
  --case '^model-mcopy(-zero|-overlap)?$' --output runs/coverage
```

These local builds stay outside the [published matrix](../../../reports.lock.json).
