#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-tiltbridge.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/TiltBridge/Test.olean"
mkdir -p "$FIXEDRANK_OUT/EdgeTarget"
for f in EdgeTarget/Data EdgeTarget/Threshold EdgeTarget/Grouped EdgeTarget/Ordinary EdgeTarget/Dense; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true EdgeTarget/Audit.lean
