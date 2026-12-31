#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
cp main.sh "$work/"
cd "$work"
mkdir -p fixture
: > fixture/safe
: > fixture/open
chmod 644 fixture/safe
chmod 666 fixture/open
[[ $(bash main.sh fixture) == '666 fixture/open' ]]
chmod 644 fixture/open
[[ -z $(bash main.sh fixture) ]]
echo PASS
