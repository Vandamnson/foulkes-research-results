#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-degreepad.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/DegreePad/Fill.olean"
mkdir -p "$FIXEDRANK_OUT/BinaryLift"
for f in BinaryLift/Basic BinaryLift/Lists BinaryLift/Orbit BinaryLift/Tests BinaryLift/Paths BinaryLift/Assemble BinaryLift/Bound; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true BinaryLift/Audit.lean
