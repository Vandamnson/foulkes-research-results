#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-movingscale.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/MovingScale/Data.olean"
mkdir -p "$FIXEDRANK_OUT/ScaleBox"
for f in ScaleBox/Cubic ScaleBox/Gap ScaleBox/Rectangle ScaleBox/Select ScaleBox/Approximation ScaleBox/Loss ScaleBox/Upper ScaleBox/Coercive ScaleBox/Profile; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true ScaleBox/Audit.lean
