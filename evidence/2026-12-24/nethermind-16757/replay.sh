#!/usr/bin/env bash
# Run from a scratch directory with the checkouts and images in reproduction.md.
set -euo pipefail
root=$PWD
sim=hive/simulators/ethereum/rpc-compat
fixture=tests/trace_call/trace-call-amsterdam-state-gas.io
base=trace-interop-local/cap-sim:fafca604
while read -r tag image; do
  docker tag "sha256:$tag" "$image:$tag"
done < <(jq -r '.[]|select(.client!="nethermind")|.build_args|[.tag,.baseimage]|@tsv' clients.yaml)
cp "$sim/Dockerfile" Dockerfile.original
trap 'cp Dockerfile.original "$sim/Dockerfile"; rm -f "$sim/candidate.io"' EXIT
for name in original candidate; do
  mkdir "$name"
  echo "FROM $base" > "$sim/Dockerfile"
  if [[ $name = candidate ]]; then
    cp "api/$fixture" "$sim/candidate.io"
    echo "COPY candidate.io /source/$fixture" >> "$sim/Dockerfile"
  fi
  exit_code=0
  (cd hive && ./hive --client-file "$root/clients.yaml" --sim ethereum/rpc-compat \
    --sim.limit '/(testing_|trace_)' --sim.parallelism 1 --results-root "$root/$name/hive") \
    > "$name/runner.log" 2>&1 || exit_code=$?
  echo "$exit_code" > "$name/runner.exit"
  tail -6 "$name/runner.log"
  test -d "$name/hive/details"
  docker run --rm --entrypoint sh hive/simulators/ethereum/rpc-compat:latest \
    -c 'sha256sum rpc-compat refs-openrpc.json tests/trace*/*.io' > "$name/images.sha256" || exit 1
done
