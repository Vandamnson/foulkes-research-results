#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-freelayer.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/FreeLayer/Blocks.olean"
mkdir -p "$FIXEDRANK_OUT/FirstStrip"
for f in FirstStrip/Axis FirstStrip/Geometric FirstStrip/Fill FirstStrip/Four FirstStrip/Euler FirstStrip/Small FirstStrip/Partition FirstStrip/Seed FirstStrip/Comparison; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true FirstStrip/Audit.lean
