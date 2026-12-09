#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-shells.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/Shells/Common.olean"
mkdir -p "$FIXEDRANK_OUT/CompactEdge"
for f in CompactEdge/Lower CompactEdge/Triangle CompactEdge/Slopes CompactEdge/Peak CompactEdge/Transverse CompactEdge/Ties CompactEdge/Means CompactEdge/Uniform CompactEdge/Calibrated; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true CompactEdge/Audit.lean
