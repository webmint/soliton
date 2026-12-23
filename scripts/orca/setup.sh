#!/usr/bin/env bash
# Orca setup hook: check that a new worktree has the tools and starts green.
# Changes nothing; a failure leaves Orca's setup terminal open with the reason.
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
TREE="$(pwd -P)"

missing=0
for tool in python3 claude git orca claude-budget; do
  if ! command -v "$tool" >/dev/null 2>&1; then
    echo "orca setup: $tool not found on PATH" >&2
    missing=1
  fi
done
[ "$missing" -eq 0 ] || exit 1

if ! bash scripts/dev/check.sh; then
  echo "orca setup: $TREE does not start green (scripts/dev/check.sh); tell the coordinator before any work" >&2
  exit 1
fi
echo "orca setup: $TREE ready"
