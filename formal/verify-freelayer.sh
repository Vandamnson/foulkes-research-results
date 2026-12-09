#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-capslice.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/CapSlice/Compare.olean"
mkdir -p "$FIXEDRANK_OUT/FreeLayer"
for f in FreeLayer/Decompose FreeLayer/Dominance FreeLayer/View FreeLayer/Kernel FreeLayer/Transport FreeLayer/Blocks; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true FreeLayer/Audit.lean
