#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-edgetransfer.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/EdgeTransfer/Comparison.olean"
mkdir -p "$FIXEDRANK_OUT/EdgeError"
for f in EdgeError/Interpolation EdgeError/Decay EdgeError/Average EdgeError/Box EdgeError/Comparison; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true EdgeError/Audit.lean
