#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-decay.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/Decay/Uniform.olean"
mkdir -p "$FIXEDRANK_OUT/Weighted"
for f in Weighted/Angular Weighted/Cauchy Weighted/Polynomial Weighted/Scale Weighted/Integral Weighted/Clipped Weighted/Power Weighted/Replacement; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true Weighted/Audit.lean
