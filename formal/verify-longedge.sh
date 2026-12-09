#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-scaleweyl.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/ScaleWeyl/Dense.olean"
mkdir -p "$FIXEDRANK_OUT/LongEdge"
for f in LongEdge/Target LongEdge/Diagonal LongEdge/Endpoint LongEdge/Extend LongEdge/First LongEdge/Tail LongEdge/Test LongEdge/Strip LongEdge/Ratio LongEdge/Radii LongEdge/Dense LongEdge/Escape; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true LongEdge/Audit.lean
