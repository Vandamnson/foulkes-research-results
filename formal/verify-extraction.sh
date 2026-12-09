#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-concentration.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Concentration/Asymptotic.olean"
test -f "$FIXEDRANK_OUT/Arc/Fourier.olean"
mkdir -p "$FIXEDRANK_OUT/Extraction"
for f in Extraction/Full Extraction/Torus Extraction/Denominator Extraction/Upper Extraction/Falling Extraction/GaussianBounds Extraction/Rare Extraction/Weights Extraction/AverageBounds Extraction/RealDenom Extraction/Poisson Extraction/GeometricLaw Extraction/Perturb Extraction/RareBlock Extraction/Alternating Extraction/Gaussian Extraction/PoissonMass Extraction/ApproxBlock Extraction/Density Extraction/Integral Extraction/GaussianModel Extraction/PoissonFourier Extraction/Comparison Extraction/Anchor Extraction/Factor Extraction/RareSign Extraction/Threshold Extraction/Signed Extraction/Sparse Extraction/MixedSign; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true Extraction/Audit.lean
