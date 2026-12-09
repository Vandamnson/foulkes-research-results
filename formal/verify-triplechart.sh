#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-triplecode.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/TripleCode/Detector.olean"
mkdir -p "$FIXEDRANK_OUT/TripleChart"
for f in TripleChart/Flip TripleChart/Realize TripleChart/Signed TripleChart/Frame TripleChart/Anchors TripleChart/OrbitEval TripleChart/Stable TripleChart/UniformForm TripleChart/Coordinates TripleChart/PureTerm TripleChart/Motion TripleChart/Survivors TripleChart/Invisible TripleChart/OrbitTest TripleChart/Exponential; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true TripleChart/Audit.lean
