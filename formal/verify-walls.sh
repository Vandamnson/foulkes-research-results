#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-conditioned.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/Conditioned/Symmetry.olean"
mkdir -p "$FIXEDRANK_OUT/Walls"
for f in Walls/Gap Walls/Chord Walls/Difference Walls/Select Walls/Expand Walls/Bound Walls/Phase Walls/Estimate; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true Walls/Audit.lean
