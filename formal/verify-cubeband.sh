#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-doubleeuler.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/DoubleEuler/Cap.olean"
mkdir -p "$FIXEDRANK_OUT/CubeBand"
for f in CubeBand/CubeFill CubeBand/CubeMargin CubeBand/CubeScale CubeBand/CubeSeed CubeBand/CubeTotal CubeBand/LinearBand; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true CubeBand/Audit.lean
