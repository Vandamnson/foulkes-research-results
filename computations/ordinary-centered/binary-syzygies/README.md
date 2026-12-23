# Negative starting degrees in the ordinary comparison

[Draft](Syzygies.md) · [Sign identity](Syzygies.md#6-the-sign-of-the-full-sums) · [Example](Syzygies.md#7-an-example-with-both-signs) · [Review](REVIEW.md)

The alternating sum from all layers starting in negative cohomological degree is nondecreasing with site count. The new argument identifies its first difference with a Hilbert series of translation-invariant relations. It removes a lower bound on the starting degree in the [previous method](../binary-ties/Ties.md#6-parameter-bounds-and-the-comparison). The ordinary comparison still assumes the [filtration and numerical bounds](Syzygies.md#2-the-input-and-the-finite-comparison). Independent mathematical review is pending.

## Reproduction

Use Python 3.9 or later with assertions enabled in this directory. The checks use the standard library and project files.

```sh
set -eo pipefail
for name in affine relations ordinary
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [affine.py](affine.py) checks monic division, exterior contraction and the finite incidence estimates. [Output](affine.txt).
* [relations.py](relations.py) compares ranks of actual Koszul differentials with differences of signed sums. [Output](relations.txt).
* [ordinary.py](ordinary.py) checks the signed and marked sectors after refinement and compares the bound with actual ordinary multiplicities. [Output](ordinary.txt).

Project inputs are [weights.py](../binary-incidence/weights.py), [bounds.py](../binary-triples/bounds.py), [two_sites.py](../binary-incidence/two_sites.py), [equations.py](../binary-incidence/equations.py), [terms.py](../binary-pairs/terms.py), [threshold.py](../binary-jets/threshold.py), [increments.py](../binary-tableaux/increments.py), [corners.py](../binary-tableaux/corners.py), [diagonal.py](../binary-diagonal/diagonal.py) and [cluster.py](../common-roots/cluster.py).
