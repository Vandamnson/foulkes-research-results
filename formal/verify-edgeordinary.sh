#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-realbox.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/RealBox/Comparison.olean"
mkdir -p "$FIXEDRANK_OUT/EdgeOrdinary"
for f in EdgeOrdinary/Scalar EdgeOrdinary/Radii EdgeOrdinary/Roots EdgeOrdinary/Phase EdgeOrdinary/Bound EdgeOrdinary/Average EdgeOrdinary/Mass EdgeOrdinary/Comparison EdgeOrdinary/Dense; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true EdgeOrdinary/Audit.lean
