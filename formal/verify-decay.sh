#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-cycles.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/Cycles/Independent.olean"
mkdir -p "$FIXEDRANK_OUT/Decay"
for f in Decay/Box Decay/Chord Decay/Multiple Decay/Pair Decay/Scale Decay/Constants Decay/Single Decay/Uniform; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true Decay/Audit.lean
