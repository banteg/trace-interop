#!/usr/bin/env bash
set -euo pipefail
root=$PWD
sim=hive/simulators/ethereum/rpc-compat
file=trace-call-amsterdam-rejected-value.io
mkdir rejected
cp "$sim/Dockerfile" rejected/Dockerfile.original
trap 'cp rejected/Dockerfile.original "$sim/Dockerfile"; rm -f "$sim/$file"' EXIT
cp "$file" "$sim/"
printf 'FROM trace-interop-local/cap-sim:fafca604\nCOPY %s /source/tests/trace_call/%s\n' "$file" "$file" > "$sim/Dockerfile"
exit_code=0
(cd hive && ./hive --client-file "$root/clients.yaml" --sim ethereum/rpc-compat \
  --sim.limit '/trace_call.trace-call-amsterdam-rejected-value' --sim.parallelism 1 --results-root "$root/rejected/hive") \
  > rejected/runner.log 2>&1 || exit_code=$?
echo "$exit_code" > rejected/runner.exit
tail -6 rejected/runner.log
