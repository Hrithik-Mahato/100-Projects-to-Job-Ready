#!/usr/bin/env bash
set -euo pipefail
mem=$(awk '/^MemTotal:/ {t=$2} /^MemAvailable:/ {a=$2} END {if(t>0) printf "%.0f",100*(t-a)/t; else exit 1}' "$1/meminfo")
read -r load rest < "$1/loadavg"
disk=$(df -P "$2" | awk 'NR==2 {print $5}')
printf 'RAM_USED=%s%%\nLOAD_1M=%s\nDISK_USED=%s\n' "$mem" "$load" "$disk"
