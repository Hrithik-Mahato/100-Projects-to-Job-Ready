#!/usr/bin/env bash
set -euo pipefail
awk 'NF==3 && $3 ~ /^[1-5][0-9][0-9]$/ {print $3}' "$1" | sort | uniq -c | awk '{print $2, $1}'
printf 'FAILED=' 
awk 'NF==3 && $3 ~ /^[45][0-9][0-9]$/ {n++} END {print n+0}' "$1"
