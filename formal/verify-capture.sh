#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-placement.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Placement/Comparison.olean"
mkdir -p "$FIXEDRANK_OUT/Allocation" "$FIXEDRANK_OUT/Capture"
for f in Allocation/Blocks Allocation/Positive Capture/Payment Capture/SmallCode Capture/Cutoff Capture/LogBound Capture/Variance Allocation/ProdBlock Allocation/Trivial Allocation/Evaluate Capture/VarianceFailure Allocation/Character Allocation/Peak Allocation/Degree Allocation/Extras Allocation/Refinement Allocation/Detach Allocation/LinearPair Allocation/SplitLinear Capture/Pairs Allocation/LowTags Allocation/Relabel Allocation/Reserve Capture/Gain Allocation/Move Capture/Profile Allocation/Cost Allocation/Recover Allocation/Size Capture/Realize Allocation/Assignment Capture/Targets Capture/Count Capture/Polynomial Capture/Separation Capture/Inject Capture/Bound Capture/Short Capture/Eventual; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true Capture/Audit.lean
