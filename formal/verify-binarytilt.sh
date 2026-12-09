#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-edgeordinary.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/EdgeOrdinary/Dense.olean"
mkdir -p "$FIXEDRANK_OUT/BinaryTilt"
for f in BinaryTilt/Budget BinaryTilt/Peak BinaryTilt/Moments BinaryTilt/Separation BinaryTilt/Series BinaryTilt/Padding BinaryTilt/Gap BinaryTilt/Comparison BinaryTilt/Product BinaryTilt/Uniform; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true BinaryTilt/Audit.lean
