#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-weighted.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/Weighted/Replacement.olean"
mkdir -p "$FIXEDRANK_OUT/Moments"
for f in Moments/Transfer Moments/Symmetry Moments/Taylor Moments/Covariance Moments/Quadratic Moments/Center Moments/OneStep; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true Moments/Audit.lean
