#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-tiltgain.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/TiltGain/Interior.olean"
mkdir -p "$FIXEDRANK_OUT/WeightedCycles"
for f in WeightedCycles/Mean WeightedCycles/Step WeightedCycles/Induction WeightedCycles/Envelope WeightedCycles/Ordinary; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true WeightedCycles/Audit.lean
