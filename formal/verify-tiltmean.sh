#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-weightedcycles.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/WeightedCycles/Ordinary.olean"
mkdir -p "$FIXEDRANK_OUT/TiltMean"
for f in TiltMean/Order TiltMean/Minimum TiltMean/Differential TiltMean/Calibration; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true TiltMean/Audit.lean
