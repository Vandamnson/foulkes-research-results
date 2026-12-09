#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-firststrip.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/FirstStrip/Comparison.olean"
mkdir -p "$FIXEDRANK_OUT/WiderStrip"
for f in WiderStrip/Power WiderStrip/WideCost WiderStrip/WideFill WiderStrip/WideSeed WiderStrip/Total WiderStrip/Band; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true WiderStrip/Audit.lean
