#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-tiltmean.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/TiltMean/Calibration.olean"
mkdir -p "$FIXEDRANK_OUT/TiltGaussian"
for f in TiltGaussian/Taylor TiltGaussian/Bounds TiltGaussian/Center TiltGaussian/Ordinary; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true TiltGaussian/Audit.lean
