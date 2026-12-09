#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-rarecells.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/RareCells/TrueMarginal.olean"
mkdir -p "$FIXEDRANK_OUT/Coupling"
for f in Coupling/External Coupling/Transverse Coupling/Reality Coupling/Converge Coupling/Nested Coupling/WeylIntegral Coupling/Central Coupling/TargetLimit Coupling/ComplexError Coupling/AdjacentMarginal; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true Coupling/Audit.lean
