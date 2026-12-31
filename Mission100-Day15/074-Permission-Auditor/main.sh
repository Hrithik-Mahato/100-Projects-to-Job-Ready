#!/usr/bin/env bash
set -euo pipefail
find "$1" -type f -perm -0002 -printf '%m %p\n' | sort
