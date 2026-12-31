#!/usr/bin/env bash
set -euo pipefail
url=$1
[[ "$url" == http://127.0.0.1:* || "$url" == http://localhost:* ]] || { echo 'Use local HTTP URL' >&2; exit 2; }
if code=$(curl --noproxy '*' --proto '=http' -sS -o /dev/null -w '%{http_code}' --max-time 3 "$url" 2>/dev/null); then
  printf 'HTTP=%s\n' "$code"
  [[ "$code" == 2* ]]
else
  echo 'UNREACHABLE'
  exit 1
fi
