# Nethermind Amsterdam gas · January 1, 2027

[Nethermind #16757](https://github.com/NethermindEth/nethermind/pull/16757) passed **27 of 27** tracked cases for H10, H20 and H21. The merge base passed only the nine pre-fork controls. The [case list](../../../decisions/fixes.json) and requests were unchanged from the December 23 evaluation.

| Source build | [Across activation](amsterdam/summary.json) | [Signed transactions](amsterdam-signed/summary.json) | Total |
| --- | ---: | ---: | ---: |
| [Merge base c53abeaf](https://github.com/NethermindEth/nethermind/commit/c53abeaf17c18e16d3fcb19d8d1a3ebc3d5fa878) | 9/20 | 0/7 | 9/27 |
| [PR caafffa4](https://github.com/NethermindEth/nethermind/commit/caafffa464b201faf7d65237db01e72f59594f83) | 20/20 | 7/7 | 27/27 |

Each build returned 51 eligible results. The table counts the 27 cases scoped to the PR once each, even when several checks apply. The other requests cover 20 setup checks and four CREATE prechecks outside that scope.

## When the child clears the parent's slot

The parent creates a helper and writes a fresh slot. The helper clears that slot through DELEGATECALL. In the [signed replies](amsterdam-signed/observations.json.gz), the child at trace address `[1]` reports `stateGasUsed = -0x17e80` in both cases. That credits the full 97,920 state gas charged for the slot. The merge base omits the field.

* With 30 million gas, `delegate-refill` starts with a nonzero reservoir.
* With 1 million gas, `delegate-spill` starts with an empty reservoir. The credit first repays execution gas spent on state.

Both parent frames report `gasUsed = 0x5f3b` and `stateGasUsed = 0x2f10c`, matching the [independent model](../../../trace_interop/state_gas.py).

## Scope and reproduction

This compares the full PR branch, including its earlier dependency changes, against its merge base. As of January 1, it awaits [#16743](https://github.com/NethermindEth/nethermind/pull/16743). We did not separately test that dependency's latest revision. The [December 24 Hive result](../../2026-12-24/nethermind-16757/README.md) covered 26 upstream fixtures on a different revision. Neither run changes the stable or development scores.

We built both sources on Fedora (Linux amd64) with their identical upstream Dockerfiles. The [lock](clients.lock.json) records the archive and Dockerfile SHA-256 digests, image IDs, client versions and Hive revision.

```sh
for rev in c53abeaf17c18e16d3fcb19d8d1a3ebc3d5fa878 caafffa464b201faf7d65237db01e72f59594f83; do
  curl -fsSL "https://codeload.github.com/NethermindEth/nethermind/tar.gz/$rev" -o "$rev.tar.gz"
  mkdir "$rev"
  tar -xzf "$rev.tar.gz" -C "$rev" --strip-components=1
  image="trace-interop-local/nethermind:amsterdam-$(printf '%.12s' "$rev")"
  docker build --build-arg COMMIT_HASH="$rev" -t "$image" "$rev"
  docker run --rm "$image" --version
done
```

Check the full commits in the version output. In a copy of the lock, record the local image IDs and creation times from `docker image inspect` and the version output for each build. Set `LOCK` to that file's absolute path and `OUT` to a fresh output directory. From the clean [harness checkout](https://github.com/banteg/trace-interop/tree/6296aeabdc409806b82869d5ed8918e9f27bd939), run both corpora against the same lock.

```sh
for corpus in amsterdam amsterdam-signed; do
  uv run --locked trace-interop run --corpus "$corpus" --lock "$LOCK" --output "$OUT/$corpus"
done
```
