#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-manyeuler.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/ManyEuler/Estimate.olean"
mkdir -p "$FIXEDRANK_OUT/TailScale"
for f in TailScale/Absorb TailScale/Balance TailScale/Growth TailScale/Select TailScale/Budget TailScale/TotalCost; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true TailScale/Audit.lean
