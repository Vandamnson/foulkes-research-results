#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-lowerseed.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/LowerSeed/AnyRank.olean"
mkdir -p "$FIXEDRANK_OUT/LowerCost"
for f in LowerCost/Collapse LowerCost/ExtraPower LowerCost/Fold LowerCost/Residual; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true LowerCost/Audit.lean
