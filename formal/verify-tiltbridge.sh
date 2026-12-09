#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-binarytilt.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/BinaryTilt/Uniform.olean"
mkdir -p "$FIXEDRANK_OUT/TiltBridge"
for f in TiltBridge/Prefactor TiltBridge/Source TiltBridge/Identity TiltBridge/Ratio TiltBridge/Test; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true TiltBridge/Audit.lean
