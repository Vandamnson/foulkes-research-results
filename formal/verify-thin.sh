#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-boundary.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Reduction/Boundary.olean"
mkdir -p "$FIXEDRANK_OUT/Thin"
for f in Thin/Split Thin/Newton Thin/Rectangle Thin/Product Thin/Toggle Thin/Bounds Thin/Gaussian Thin/Kernel Thin/Fiber Thin/Expansion Thin/Alphabet Thin/Residual Thin/Fractions Thin/Continuity Thin/Principal Thin/MarkedFormula Thin/Ideal Thin/Scalar Thin/Limit Thin/Comparison Thin/Infinite Thin/Reduction; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true Thin/Audit.lean
