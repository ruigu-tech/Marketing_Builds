#!/usr/bin/env bash
# test_all.sh - run every tool's tests and the sample commands that need no input
#
#   ./scripts/test_all.sh            run all test suites
#   ./scripts/test_all.sh -v         show each suite's full output
set -uo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VERBOSE=0
[[ "${1:-}" == "-v" ]] && VERBOSE=1

pass=0; fail=0; failed=()
for dir in "$REPO"/*/; do
  name="$(basename "$dir")"
  [[ -d "$dir/tests" ]] || continue
  if out=$(cd "$dir" && python3 -m unittest discover tests 2>&1); then
    pass=$((pass + 1)); printf "  ok    %s\n" "$name"
  else
    fail=$((fail + 1)); failed+=("$name"); printf "  FAIL  %s\n" "$name"
  fi
  [[ $VERBOSE -eq 1 ]] && echo "$out" | sed 's/^/        /'
done
find "$REPO" -name __pycache__ -type d -prune -exec rm -rf {} +

echo
echo "$pass suites passed, $fail failed."
[[ $fail -eq 0 ]] || { printf 'failed: %s\n' "${failed[@]}"; exit 1; }
