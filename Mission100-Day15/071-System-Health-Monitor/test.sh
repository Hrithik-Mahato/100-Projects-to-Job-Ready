#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
cp main.sh "$work/"
cd "$work"
mkdir -p fixture
printf 'MemTotal: 1000 kB\nMemAvailable: 400 kB\n' > fixture/meminfo
printf '0.25 0.10 0.05 1/100 123\n' > fixture/loadavg
out=$(bash main.sh fixture .)
grep -qx 'RAM_USED=60%' <<< "$out"
grep -qx 'LOAD_1M=0.25' <<< "$out"
grep -Eq '^DISK_USED=[0-9]+%$' <<< "$out"
echo PASS
