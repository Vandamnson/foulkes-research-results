#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-edgeenergy.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/EdgeEnergy/Joint.olean"
mkdir -p "$FIXEDRANK_OUT/EdgeNormal"
for f in EdgeNormal/Cells EdgeNormal/Taylor EdgeNormal/Product EdgeNormal/Uniform EdgeNormal/Joint; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true EdgeNormal/Audit.lean
