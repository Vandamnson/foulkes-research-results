#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-arc.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Arc/Phase.olean"
mkdir -p "$FIXEDRANK_OUT/Tilt" "$FIXEDRANK_OUT/ProfileGain" "$FIXEDRANK_OUT/Matched"
for f in Tilt/Block Tilt/Brackets Tilt/Product Tilt/Gaussian Tilt/Mode ProfileGain/Product Matched/Slots Tilt/Lag Tilt/Scale Tilt/Real Tilt/Window ProfileGain/Factor Tilt/Weights Matched/Base Matched/Line ProfileGain/Lower Tilt/Condition Tilt/Odds ProfileGain/Gain Tilt/Decay Matched/Ratio Matched/Separation Matched/Sum; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true Tilt/Audit.lean
