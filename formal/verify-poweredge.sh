#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-longscale.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/LongScale/Dense.olean"
mkdir -p "$FIXEDRANK_OUT/PowerEdge"
for f in PowerEdge/Bounds PowerEdge/Target PowerEdge/Dense PowerEdge/Escape; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true PowerEdge/Audit.lean
