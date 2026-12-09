#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-cubictail.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/CubicTail/CubicBand.olean"
mkdir -p "$FIXEDRANK_OUT/ColumnGrid"
for f in ColumnGrid/Detect ColumnGrid/Support ColumnGrid/Tensor ColumnGrid/Transport; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true ColumnGrid/Audit.lean
