#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-ranklayer.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/RankLayer/More.olean"
mkdir -p "$FIXEDRANK_OUT/LowerSeed"
for f in LowerSeed/Correction LowerSeed/Reserve LowerSeed/Pay LowerSeed/AnyRank; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true LowerSeed/Audit.lean
