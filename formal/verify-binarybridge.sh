#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-poweredge.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/PowerEdge/Dense.olean"
mkdir -p "$FIXEDRANK_OUT/BinaryBridge"
for f in BinaryBridge/Path BinaryBridge/Interpolation BinaryBridge/Edges BinaryBridge/Tower BinaryBridge/Leading BinaryBridge/Ratio BinaryBridge/Separate; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true BinaryBridge/Audit.lean
