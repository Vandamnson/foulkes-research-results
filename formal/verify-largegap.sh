#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-separator.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/Separator/Occurrence.olean"
mkdir -p "$FIXEDRANK_OUT/LargeGap"
for f in LargeGap/Many LargeGap/Split LargeGap/Support LargeGap/Positive LargeGap/Coincidence LargeGap/Comparison LargeGap/Rectangle; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true LargeGap/Audit.lean
