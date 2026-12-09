#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-edgeprofile.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/EdgeProfile/Uniform.olean"
mkdir -p "$FIXEDRANK_OUT/EdgeTransfer"
for f in EdgeTransfer/Continuous EdgeTransfer/Envelope EdgeTransfer/Transverse EdgeTransfer/Pointwise EdgeTransfer/Polynomial EdgeTransfer/Tail EdgeTransfer/Integrate EdgeTransfer/Comparison; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true EdgeTransfer/Audit.lean
