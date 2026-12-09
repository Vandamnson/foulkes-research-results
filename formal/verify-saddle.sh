#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-rarecells.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/RareCells/TrueMarginal.olean"
mkdir -p "$FIXEDRANK_OUT/Saddle"
for f in Saddle/Alphabet Saddle/Minimum Saddle/Differential Saddle/Triangle Saddle/Unique Saddle/Existence Saddle/Order Saddle/Radii Saddle/Counterfamily Saddle/Ordinary Saddle/Variance Saddle/MonomialCalibration; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true Saddle/Audit.lean
