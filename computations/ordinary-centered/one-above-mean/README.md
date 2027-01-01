# Ordinary Foulkes one box above mean two

The [proof and guide](Proof.md) propose the ordinary inequality for all $1\le a\le b$ and $\lambda=(A,B,\nu)\vdash ab$ with $|\nu|\le2\ell(\nu)+1$. The proof uses the [previous bound](../mean-two/Proof.md), its dependencies, and the linked calculations in this directory.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in plus_pair binary_cut tiny_six six_layers
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The last script can take several minutes. The scripts import [Gaussian operations](../odd-exterior/gaussian.py), [ranges](../all-occupied/ranges.py), [exceptions](../all-occupied/exceptions.py), the [transverse calculation](../root-contraction/involution.py), [character operations](../common-roots/cluster.py), [strip operations](../common-roots/full.py) and [weight operations](../common-roots/weights.py). The adjacent supplement reads [the exceptional pairs](../adjacent-twists/spectrum.txt). Run the earlier directories' own checks separately to reproduce their results.

- [plus_pair.py](plus_pair.py) checks the finite ranges and the additional products in [PlusPair](PlusPair.md).
- [binary_cut.py](binary_cut.py) checks the small totals and proves the stated polynomial bounds in [BinaryCut](BinaryCut.md). The proof explains the period and the coverage of the unbounded regions.
- [tiny_six.py](tiny_six.py) computes the precise starts, signed coefficients and short comparisons for [SixInitial](SixInitial.md).
- [six_layers.py](six_layers.py) verifies the finite coefficient estimates, exterior products and region certificates in [SixLayers](SixLayers.md), using the two preceding scripts as libraries.
