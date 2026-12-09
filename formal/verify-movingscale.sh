#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-wideedge.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/WideEdge/Dense.olean"
mkdir -p "$FIXEDRANK_OUT/MovingScale"
for f in MovingScale/Count MovingScale/Geometric MovingScale/Moments MovingScale/Small MovingScale/Diagonal MovingScale/Weight MovingScale/Multiplier MovingScale/Gap MovingScale/Data; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true MovingScale/Audit.lean
