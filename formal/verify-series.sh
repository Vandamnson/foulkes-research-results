#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-extension.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Quadratic/ShuffleHighest.olean"
mkdir -p "$FIXEDRANK_OUT/Series" "$FIXEDRANK_OUT/Layers"
for f in Series/Threshold Series/Expansion Series/Reciprocal Series/Fibers Series/PieriRule Series/RelabelPair Layers/Core Series/TailKernel Series/Convolution Series/Select Series/Slice Series/Inverse Series/Products Series/Refine Series/PairWeight Series/Branch Layers/Uncharge Layers/Gate Series/ProdChar Layers/Tagged Series/Adjoin Series/SplitBlock Series/PairMap Series/Weight Series/Stable Layers/Formula Series/LinearSlots Layers/PairTags Layers/Clipped Layers/OversizeSplit Series/PairCoefficient Layers/Interior Layers/Oversize Layers/Exceptional Layers/TwoTerms Layers/PairGate Layers/ChargeSum Layers/Gap Layers/Positive Layers/Restriction Layers/Schur; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true Layers/Audit.lean
