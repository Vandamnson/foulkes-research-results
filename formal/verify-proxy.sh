#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-walls.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/Walls/Estimate.olean"
mkdir -p "$FIXEDRANK_OUT/Proxy"
for f in Proxy/Majorant Proxy/Frequency Proxy/Floor Proxy/Kernel Proxy/Factor Proxy/Support Proxy/Transform Proxy/Error Proxy/Relative Proxy/Comparison; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true Proxy/Audit.lean
