#!/usr/bin/env bash
set -euo pipefail

while IFS= read -r status; do
    printf '%s\n' "$status" > worker-status.txt
done
