#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-boundedgain.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/BoundedGain/Bulk.olean"
mkdir -p "$FIXEDRANK_OUT/CapSlice"
for f in CapSlice/Slice CapSlice/Factor CapSlice/Detect CapSlice/Probe CapSlice/Recover CapSlice/Cut CapSlice/Divide CapSlice/Rank CapSlice/Restore CapSlice/Exact CapSlice/Sum CapSlice/Compare; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true CapSlice/Audit.lean
