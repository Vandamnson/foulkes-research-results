#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-tiltintegral.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/TiltIntegral/Quadratic.olean"
mkdir -p "$FIXEDRANK_OUT/Separated"
for f in Separated/Weyl Separated/Framework Separated/Bounds Separated/Preparation Separated/Comparison Separated/Schur; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true Separated/Audit.lean
