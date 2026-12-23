# Many changes of row length

[Proof](Drops.md) · [Strict infinite family](Drops.md#5-an-infinite-family-with-strict-inequality) · [Review](REVIEW.md) · [Three corrections in one shear degree](../binary-triples/README.md)

The proposed comparison covers arbitrary numbers of drops of size one within the lower rows. It also permits drops of two and three under the spacing conditions in [Theorem 1](Drops.md#1-main-results). The underlying bound is $2B\le L(L-2q)$ where $B$ is the second row, $L$ the number of rows and $q\ge3$ the third row. Independent mathematical review is pending.

## Reproducing the calculations

Use Python 3.9 or later, without optimization, from this directory in the repository. The scripts use the standard library and project files.

```sh
set -eo pipefail
for name in separation strict mixed
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
shasum -a 256 -c SHA256SUMS
```

* [separation.py](separation.py) enumerates drop patterns and checks the first-index weight exclusion against all listed shifts. [Output](separation.txt).
* [strict.py](strict.py) checks the shape, the highest weight of the product, a positive centered invariant and the explicit tableau for 127 members of the infinite family. [Output](strict.txt).
* [mixed.py](mixed.py) compares the sum over shear degrees with both actual ordinary multiplicities using [degree-cap extraction](../binary-incidence/Counting.md). [Output](mixed.txt).

Local inputs are [bounds.py](../binary-triples/bounds.py), [two_sites.py](../binary-incidence/two_sites.py), [equations.py](../binary-incidence/equations.py), [terms.py](../binary-pairs/terms.py), [threshold.py](../binary-jets/threshold.py), [increments.py](../binary-tableaux/increments.py), [corners.py](../binary-tableaux/corners.py), [diagonal.py](../binary-diagonal/diagonal.py) and [cluster.py](../common-roots/cluster.py).
