#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-saddle.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/Saddle/MonomialCalibration.olean"
mkdir -p "$FIXEDRANK_OUT/Conditioned"
for f in Conditioned/Cells Conditioned/ComplexChar Conditioned/Contract Conditioned/Recurrence Conditioned/Normalize Conditioned/SignRatio Conditioned/Shift Conditioned/Calibration Conditioned/Relabel Conditioned/Tilted Conditioned/Count Conditioned/Reindex Conditioned/Joint Conditioned/Integral Conditioned/Symmetry; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true Conditioned/Audit.lean
