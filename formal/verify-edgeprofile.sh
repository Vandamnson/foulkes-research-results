#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-edgewall.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/EdgeWall/Grouped.olean"
mkdir -p "$FIXEDRANK_OUT/EdgeProfile"
for f in EdgeProfile/Fourier EdgeProfile/IBP EdgeProfile/Split EdgeProfile/Zero EdgeProfile/Marginal EdgeProfile/Scale EdgeProfile/Main EdgeProfile/Uniform; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true EdgeProfile/Audit.lean
