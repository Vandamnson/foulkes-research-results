#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-cubeband.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/CubeBand/LinearBand.olean"
mkdir -p "$FIXEDRANK_OUT/RankLayer"
for f in RankLayer/Parts RankLayer/Project RankLayer/Range RankLayer/Lift RankLayer/Slots RankLayer/More; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true RankLayer/Audit.lean
