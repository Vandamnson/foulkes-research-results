#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-variation.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/Variation/Comparison.olean"
mkdir -p "$FIXEDRANK_OUT/EdgeEnergy"
for f in EdgeEnergy/Arithmetic EdgeEnergy/Contraction EdgeEnergy/Cosine EdgeEnergy/Global EdgeEnergy/Lines EdgeEnergy/Joint; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true EdgeEnergy/Audit.lean
