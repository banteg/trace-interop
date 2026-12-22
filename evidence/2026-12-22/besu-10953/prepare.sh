#!/usr/bin/env bash
# Run in an empty directory. Use Hive's pinned go-ethereum module and genesis mapper.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
hive=$(cd "${1:?provide a Hive checkout}" && pwd)
test "$(git -C "$hive" rev-parse HEAD)" = 43ea47bef5761351e3da7b726050ea80ab362c52
source_chain="$here/../../../fixtures/chains/mined-probes"
out=$PWD
(cd "$hive" && go build -o "$out/generate" "$here/generate.go")
cp "$source_chain/genesis.json" .
./generate
env $(jq -r 'to_entries[]|.key+"="+.value' "$source_chain/forkenv.json") \
  jq -f "$hive/clients/besu/mapper.jq" raw.json > besu.json
sha256sum -c "$here/SHA256SUMS"
