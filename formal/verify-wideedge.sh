#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-edgetarget.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/EdgeTarget/Dense.olean"
mkdir -p "$FIXEDRANK_OUT/WideEdge"
for f in WideEdge/Average WideEdge/Peak WideEdge/Slopes WideEdge/Transverse WideEdge/Ordinary WideEdge/Uniform WideEdge/Data WideEdge/Dense; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true WideEdge/Audit.lean
