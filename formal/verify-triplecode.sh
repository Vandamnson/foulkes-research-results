#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-widerstrip.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/WiderStrip/Band.olean"
mkdir -p "$FIXEDRANK_OUT/TripleCode"
for f in TripleCode/Labels TripleCode/Odd TripleCode/Extract TripleCode/Detector; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true TripleCode/Audit.lean
