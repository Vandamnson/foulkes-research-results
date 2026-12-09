#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-support.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/Support/Bracket.olean"
mkdir -p "$FIXEDRANK_OUT/Separator"
for f in Separator/Balance Separator/Generic Separator/Labels Separator/Rotate Separator/Open Separator/Isolate Separator/Occurrence; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true Separator/Audit.lean
