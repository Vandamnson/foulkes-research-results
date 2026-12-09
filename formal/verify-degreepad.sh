#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-anchorclasses.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/AnchorClasses/Words.olean"
mkdir -p "$FIXEDRANK_OUT/DegreePad"
for f in DegreePad/Spread DegreePad/Match DegreePad/Balance DegreePad/Degrees DegreePad/Fill; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true DegreePad/Audit.lean
