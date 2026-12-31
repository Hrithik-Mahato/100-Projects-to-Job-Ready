#!/usr/bin/env bash
set -euo pipefail
src=$(realpath "$1")
dest=$(realpath -m "$2")
[[ -d "$src" && "$src" != / ]] || { echo 'Invalid source' >&2; exit 2; }
[[ "$dest" != "$src" && "$dest" != "$src/"* ]] || { echo 'Destination inside source' >&2; exit 2; }
mkdir -p "$dest"
tmp=$(mktemp "$dest/.backup.XXXXXX")
trap 'rm -f -- "$tmp"' EXIT
tar -czf "$tmp" -C "$(dirname "$src")" -- "$(basename "$src")"
final=$(mktemp "$dest/backup-XXXXXXXX.tar.gz")
mv -- "$tmp" "$final"
printf '%s\n' "$final"
