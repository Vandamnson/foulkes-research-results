#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-source.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/SourceMode/Extra.olean"
test -f "$FIXEDRANK_OUT/Matched/Sum.olean"
mkdir -p "$FIXEDRANK_OUT/Concentration"
for f in Concentration/Box Concentration/Character Concentration/Shrink Concentration/TiltLine Concentration/Binary Concentration/Enumerate Concentration/Fibers Concentration/Large Concentration/Marked Concentration/Origin Concentration/Zero Concentration/Pad Concentration/Profile Concentration/Factors Concentration/ProfileWeight Concentration/Bounds Concentration/Gain Concentration/Monomials Concentration/Retain Concentration/BetaBounds Concentration/Restriction Concentration/Error Concentration/Events Concentration/Transport Concentration/Cut Concentration/Compare Concentration/Lines Concentration/Mass Concentration/Transfer Concentration/LineMass Concentration/Plethysm Concentration/Asymptotic; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true Concentration/Audit.lean
