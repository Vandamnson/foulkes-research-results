#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-edgeerror.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/EdgeError/Comparison.olean"
mkdir -p "$FIXEDRANK_OUT/RealBox"
for f in RealBox/Cube RealBox/Tail RealBox/Gaussian RealBox/Estimate RealBox/Lower RealBox/Comparison; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true RealBox/Audit.lean
