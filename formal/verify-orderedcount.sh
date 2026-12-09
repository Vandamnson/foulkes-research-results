#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-binarylift.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/BinaryLift/Bound.olean"
mkdir -p "$FIXEDRANK_OUT/OrderedCount"
for f in OrderedCount/Box OrderedCount/Decrement OrderedCount/Stair OrderedCount/BoxWord OrderedCount/Transfer OrderedCount/Compare; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true OrderedCount/Audit.lean
