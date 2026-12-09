#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-orderedcount.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/OrderedCount/Compare.olean"
mkdir -p "$FIXEDRANK_OUT/BinaryLoss"
for f in BinaryLoss/Cost BinaryLoss/Data BinaryLoss/Uniform; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true BinaryLoss/Audit.lean
