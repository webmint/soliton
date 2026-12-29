#!/usr/bin/env bash
# Development checks: run before every commit and by the Orca setup hook. Exit 0 = green.
set -uo pipefail
cd "$(git rev-parse --show-toplevel)"

fail=0
step() {
  local name="$1"; shift
  local out
  if out="$("$@" 2>&1)"; then
    echo "ok    $name"
  else
    echo "FAIL  $name"
    printf '%s\n' "$out" | sed 's/^/      /'
    fail=1
  fi
}

step "plugin manifest"      claude plugin validate --strict plugin
step "marketplace manifest" claude plugin validate --strict .
step "reference snapshots"  bash -c 'cd reference && for forge in forge-1.73.1 forge-1.81.2 forge-1.85.0; do
  shasum -a 256 --check --quiet "$forge.sha256" && [ "$(find "$forge" -type f ! -name .DS_Store | wc -l)" -eq "$(wc -l < "$forge.sha256")" ] || exit 1
done'
step "shell syntax"         bash -c 'for f in scripts/dev/*.sh scripts/orca/*.sh; do bash -n "$f" || exit 1; done'
exec 3>&1  # step() holds back the output; the line that the tests wait for another run goes here, seen at once
step "tests"                env NOTICE_FD=3 python3 scripts/dev/run_tests.py

exit "$fail"
