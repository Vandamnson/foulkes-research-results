#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-central.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/Central/Signed.olean"
mkdir -p "$FIXEDRANK_OUT/Diagonal"
for f in Diagonal/Scalar Diagonal/Swap Diagonal/Squares Diagonal/SignedSum Diagonal/Tail Diagonal/Box Diagonal/Formula Diagonal/Truncate Diagonal/Product Diagonal/Project Diagonal/Separate Diagonal/Frequency Diagonal/Signed; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true Diagonal/Audit.lean
