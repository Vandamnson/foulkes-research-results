#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-proxy.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/Proxy/Comparison.olean"
mkdir -p "$FIXEDRANK_OUT/Cycles"
for f in Cycles/Envelope Cycles/Oscillation Cycles/Marks Cycles/Mean Cycles/Size Cycles/Step Cycles/Decay Cycles/Approximation Cycles/Independent; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true Cycles/Audit.lean
