# Consecutive changes of row length

[Proof draft](Ties.md) · [First strict family](Ties.md#7-a-surviving-term-and-strict-inequality) · [Second strict family](Ties.md#8-a-strict-family-with-half-the-rows-missing) · [Review](REVIEW.md) · [Previous criterion](../binary-drops/Drops.md)

The draft proposes the ordinary comparison for every $b>a$ and partition $\lambda=(A,B,\nu)$ of $ab$ of length $4\le L\le a$, with $q=\nu_1\ge3$ and $2B\le L(L-2q)$, whenever consecutive parts of $\nu$ differ by at most two. The [local criterion](Ties.md#1-statement) also allows some drops of size three. Independent mathematical review is pending.

## Reproduction

Run from this directory in the repository with Python 3.9 or later and assertions enabled. The scripts use the standard library and local project files.

```sh
set -eo pipefail
for name in layers arrows strict ordinary width
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [layers.py](layers.py) checks the filtration labels, weight inequalities, possible arrows and local conditions. [Output](layers.txt).
* [arrows.py](arrows.py) compares full binary characters of restriction sequences and the changes of kernels and cokernels. It tests the forbidden transvectant on alternating polynomials. [Output](arrows.txt).
* [strict.py](strict.py) checks the weights, Gram determinants and marked partition for the first family. [Output](strict.txt).
* [ordinary.py](ordinary.py) evaluates the two ordinary multiplicities and the contribution from the last drop for five tails. [Output](ordinary.txt).
* [width.py](width.py) compares the explicit Gaussian summand with the marked difference and checks the parameters of the second family. [Output](width.txt).

Project inputs include [maps.py](../binary-triples/maps.py), [bounds.py](../binary-triples/bounds.py), [two_sites.py](../binary-incidence/two_sites.py), [equations.py](../binary-incidence/equations.py), [terms.py](../binary-pairs/terms.py), [threshold.py](../binary-jets/threshold.py), [increments.py](../binary-tableaux/increments.py), [corners.py](../binary-tableaux/corners.py), [diagonal.py](../binary-diagonal/diagonal.py) and [cluster.py](../common-roots/cluster.py).
