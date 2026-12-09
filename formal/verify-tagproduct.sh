#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-binaryloss.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/BinaryLoss/Uniform.olean"
mkdir -p "$FIXEDRANK_OUT/TagProduct"
for f in TagProduct/Chop TagProduct/Filtration TagProduct/Tags TagProduct/Observe TagProduct/Product TagProduct/Combine; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true TagProduct/Audit.lean
