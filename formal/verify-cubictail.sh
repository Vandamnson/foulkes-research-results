#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-tailscale.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/TailScale/TotalCost.olean"
mkdir -p "$FIXEDRANK_OUT/CubicTail"
for f in CubicTail/CubicSeed CubicTail/CubicSize CubicTail/CubicWins CubicTail/CubicBand; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true CubicTail/Audit.lean
