#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-tiltgaussian.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/TiltGaussian/Ordinary.olean"
mkdir -p "$FIXEDRANK_OUT/TiltIntegral"
for f in TiltIntegral/Envelope TiltIntegral/Lower TiltIntegral/Product TiltIntegral/Scale TiltIntegral/Error TiltIntegral/Quadratic TiltIntegral/Regular TiltIntegral/Source; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true TiltIntegral/Audit.lean
