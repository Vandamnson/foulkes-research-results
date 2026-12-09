#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-capture.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Capture/Eventual.olean"
mkdir -p "$FIXEDRANK_OUT/Transition"
for f in Transition/Restriction Transition/Reduction; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true Transition/Check.lean
