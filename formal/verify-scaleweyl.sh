#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-scalebox.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/ScaleBox/Profile.olean"
mkdir -p "$FIXEDRANK_OUT/ScaleWeyl"
for f in ScaleWeyl/Threshold ScaleWeyl/Plane ScaleWeyl/Integration ScaleWeyl/Mass ScaleWeyl/Pair ScaleWeyl/Domination ScaleWeyl/Product ScaleWeyl/Roots ScaleWeyl/RealMass ScaleWeyl/Tail ScaleWeyl/Coordinates ScaleWeyl/Box ScaleWeyl/Centered ScaleWeyl/Envelope ScaleWeyl/Factors ScaleWeyl/Control ScaleWeyl/Discrepancy ScaleWeyl/Ordinary ScaleWeyl/Grouped ScaleWeyl/Dense ScaleWeyl/Escape; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true ScaleWeyl/Audit.lean
