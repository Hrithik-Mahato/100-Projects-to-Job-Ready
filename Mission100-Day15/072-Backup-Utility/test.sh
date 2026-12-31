#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
cp main.sh "$work/"
cd "$work"
mkdir -p fixture/source fixture/out fixture/restore
printf 'hello\n' > fixture/source/note.txt
archive=$(bash main.sh fixture/source fixture/out)
tar -tzf "$archive" | grep -qx 'source/note.txt'
tar -xzf "$archive" -C fixture/restore
cmp fixture/source/note.txt fixture/restore/source/note.txt
if bash main.sh fixture/source fixture/source/out; then exit 1; fi
echo PASS
