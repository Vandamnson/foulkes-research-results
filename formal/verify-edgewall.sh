#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-edgenormal.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/EdgeNormal/Joint.olean"
mkdir -p "$FIXEDRANK_OUT/EdgeWall"
for f in EdgeWall/Swap EdgeWall/LineGap EdgeWall/SinePair EdgeWall/Quadratic EdgeWall/SineError EdgeWall/Demands EdgeWall/Gap EdgeWall/Grouped; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true EdgeWall/Audit.lean
