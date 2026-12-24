#!/usr/bin/env bash
set -euo pipefail
for name in original candidate rejected; do
  files=("$name"/hive/[0-9]*.json)
  logs=("$name"/hive/details/*.log)
  [[ ${#files[@]} == 1 && ${#logs[@]} == 1 ]]
  cp "${files[0]}" "$name/suite.json"
  gzip -nc "${logs[0]}" > "$name/details.log.gz"
done
