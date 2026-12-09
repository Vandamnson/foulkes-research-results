#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-tilt.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Matched/Sum.olean"
mkdir -p "$FIXEDRANK_OUT/SourceMode"
for f in SourceMode/Basic SourceMode/Concavity SourceMode/Mode SourceMode/Size SourceMode/Truncated SourceMode/Conditioning SourceMode/Prefix SourceMode/Extra; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true SourceMode/Audit.lean
