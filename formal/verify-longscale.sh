#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-longedge.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/LongEdge/Dense.olean"
mkdir -p "$FIXEDRANK_OUT/LongScale"
for f in LongScale/Source LongScale/Gap LongScale/Lower LongScale/Target LongScale/Dense LongScale/Escape; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true LongScale/Audit.lean
