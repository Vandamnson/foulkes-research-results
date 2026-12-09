#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-boundary.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Reduction/Boundary.olean"
mkdir -p "$FIXEDRANK_OUT/Errors"
for f in Errors/Control Errors/Distinct Errors/Uncapped Errors/Local Errors/Minor Errors/Peel Errors/PieriExpansion Errors/Universe Errors/ScalarDrop Errors/Slack Errors/Repeated Errors/OneMinor Errors/PieriInduction Errors/Remainder Errors/ScalarBudget Errors/TwoMinor Errors/Uniform Errors/Gap Errors/Support; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true Errors/Audit.lean
