#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-binarybridge.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/BinaryBridge/Separate.olean"
mkdir -p "$FIXEDRANK_OUT/AnchorClasses"
for f in AnchorClasses/Slots AnchorClasses/Fibres AnchorClasses/Detect AnchorClasses/Joint AnchorClasses/Dimension AnchorClasses/Words; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true AnchorClasses/Audit.lean
