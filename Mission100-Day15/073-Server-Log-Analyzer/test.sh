#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
cp main.sh "$work/"
cd "$work"
printf 'GET / 200\nGET /missing 404\nPOST /api 500\nGET / 200\nbad line\n' > fixture.log
out=$(bash main.sh fixture.log)
[[ "$out" == $'200 2\n404 1\n500 1\nFAILED=2' ]]
: > empty.log
[[ $(bash main.sh empty.log) == 'FAILED=0' ]]
echo PASS
