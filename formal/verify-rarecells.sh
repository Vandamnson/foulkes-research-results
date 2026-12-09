#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-extraction.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/Extraction/MixedSign.olean"
mkdir -p "$FIXEDRANK_OUT/RareCells"
for f in RareCells/Deletion RareCells/Labels RareCells/Reweight RareCells/Composite RareCells/Restore RareCells/Witness RareCells/Moments RareCells/SingleMass RareCells/Geometry RareCells/Marginal RareCells/RateApprox RareCells/Calibrated RareCells/LongLine RareCells/TrueMarginal; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true RareCells/Audit.lean
