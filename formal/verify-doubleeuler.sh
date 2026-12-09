#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-triplechart.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/TripleChart/Exponential.olean"
mkdir -p "$FIXEDRANK_OUT/DoubleEuler"
for f in DoubleEuler/Record DoubleEuler/Rows DoubleEuler/Rectangle DoubleEuler/Cap; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true DoubleEuler/Audit.lean
