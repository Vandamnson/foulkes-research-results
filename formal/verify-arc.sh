#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-transition.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Transition/Reduction.olean"
mkdir -p "$FIXEDRANK_OUT/Cross" "$FIXEDRANK_OUT/Arc" "$FIXEDRANK_OUT/Bulk"
for f in Cross/First Cross/Strips Cross/Vertical Cross/Monomial Cross/Slice Cross/Vander Arc/Bernoulli Arc/Fourier Bulk/Box Bulk/Off Cross/Weak Cross/Subsets Cross/Profile Cross/Rect Cross/Raw Arc/Sup Arc/Truncate Bulk/Line Cross/Commute Cross/Unsigned Cross/Peel Arc/Center Bulk/Rates Cross/Nonnegative Cross/Head Bulk/Family Bulk/Harmonic Bulk/Third Bulk/Upper Cross/Double Bulk/Count Bulk/Normalized Cross/Extract Cross/Formula Cross/Reciprocal Cross/Equal Cross/Signed Cross/Reflection Arc/Bridge Arc/Phase; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true Arc/Audit.lean
