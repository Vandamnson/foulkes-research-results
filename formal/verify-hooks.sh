#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-series.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Layers/Restriction.olean"
mkdir -p "$FIXEDRANK_OUT/Hooks" "$FIXEDRANK_OUT/Reduction"
for f in Hooks/Trinary Hooks/Alternating Hooks/MultiPoly Hooks/Extrapolate Hooks/Rotate Hooks/BinaryTail Hooks/LabelCard Hooks/ChoosePoly Hooks/Peel Hooks/ColumnRec Hooks/Formula Hooks/ColumnSum Hooks/HookZeros Hooks/Palette Hooks/Newton Hooks/PaletteWeight Hooks/Continue Hooks/ProfileSign Hooks/Profile Hooks/Extract Hooks/CleanConfig Hooks/Match Hooks/Finish Hooks/Tighten; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true Hooks/Audit.lean
./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/Reduction/Current.olean" Reduction/Current.lean
