#!/usr/bin/env bash
# Launch one of the three local builds from the prepared chain directory.
set -euo pipefail
case "${1:-}" in
  main) id=1 ;;
  base|rolling) id=2 ;;
  pr)   id=3 ;;
  *) echo "usage: bash launch.sh main|base|rolling|pr /path/to/besu-checkout" >&2; exit 2 ;;
esac
bin="${2:?provide a built Besu checkout}/build/install/besu/bin/besu"
export BESU_OPTS="-Xms2g -Xmx8g -XX:ActiveProcessorCount=6"
exec "$bin" \
  --data-path="$PWD/db-$1" --genesis-file="$PWD/besu.json" \
  --network-id=3503995874084926 --p2p-enabled=false --sync-mode=FULL \
  --data-storage-format=BONSAI --bonsai-historical-block-limit=5000 \
  --bonsai-limit-trie-logs-enabled=false --rpc-http-enabled \
  --rpc-http-host=127.0.0.1 --rpc-http-port=1890"$id" --engine-rpc-port=1891"$id" \
  --rpc-http-api=ETH,TRACE,WEB3 --Xhttp-timeout-seconds=1800 --color-enabled=false \
  blocks import --from="$PWD/chain.rlp" --skip-pow-validation-enabled --run
