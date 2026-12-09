#!/bin/sh
# Supply the build directory printed by a successful core run.
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Set FIXEDRANK_OUT to the checked core build directory}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/FixedRank.olean"
mkdir -p "$FIXEDRANK_OUT/Library" "$FIXEDRANK_OUT/Quadratic"
for f in Library/Available Library/PartitionSeries Quadratic/Shuffle Quadratic/ShuffleHighest Quadratic/Frontier Quadratic/Descend Quadratic/Proof; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true Quadratic/Audit.lean
