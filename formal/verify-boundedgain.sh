#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-binarygain.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/BinaryGain/Dense.olean"
mkdir -p "$FIXEDRANK_OUT/BoundedGain"
for f in BoundedGain/Layers BoundedGain/Moments BoundedGain/Peak BoundedGain/Saving BoundedGain/Scalar BoundedGain/Short BoundedGain/Bulk; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true BoundedGain/Audit.lean
