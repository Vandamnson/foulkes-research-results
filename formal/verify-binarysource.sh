#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-tagproduct.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/TagProduct/Combine.olean"
mkdir -p "$FIXEDRANK_OUT/BinarySource"
for f in BinarySource/Compositions BinarySource/Source BinarySource/Margin BinarySource/Cost; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true BinarySource/Audit.lean
