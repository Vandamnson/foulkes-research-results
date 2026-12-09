#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-widerank.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/WideRank/RankBand.olean"
mkdir -p "$FIXEDRANK_OUT/ManyEuler"
for f in ManyEuler/Encode ManyEuler/Geometric ManyEuler/Telescope ManyEuler/Estimate; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true ManyEuler/Audit.lean
