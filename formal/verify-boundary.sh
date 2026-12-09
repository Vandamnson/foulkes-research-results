#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-hooks.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Reduction/Current.olean"
mkdir -p "$FIXEDRANK_OUT/Square" "$FIXEDRANK_OUT/Boundary"
for f in Square/Base Square/BranchUnique Square/SliceBranch Square/Pieri Square/Fibers Square/Reflect Square/Split Square/Rows Square/Triangle Boundary/Parameters Boundary/Perm Boundary/Support Boundary/Erase Boundary/Profile Square/Restrict Square/Slack Boundary/Correction Boundary/Equations Boundary/Family Square/Decomposition Boundary/Term Boundary/Pay Boundary/Gap Boundary/Compare Boundary/Exclusion; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true Boundary/Audit.lean
./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/Reduction/Boundary.olean" Reduction/Boundary.lean
