# Two distinct lengths below row two

[Draft](Creation.md) · [Insertion](Creation.md#3-a-polynomial-which-inserts-a-free-argument) · [Filtration](Creation.md#5-a-filtration-on-the-affine-chart) · [Strict family](Creation.md#9-a-strict-family-with-both-parameters-growing) · [Internal review](REVIEW.md)

For $\lambda=(A,B,q^v,r^{L-2-v})$, the draft proposes the ordinary comparison at $b>a$, $4\le L\le a$, $q\ge3$, $1\le r<q$, $1\le v\le L-3$ and $2B\le L(L-2q)$. Both $v$ and $q-r$ can grow. It extends the [first-relations calculation](../binary-boundary/Boundary.md) to arbitrary exterior orders at a single shear degree. A separate condition in Theorem 2 permits other shear degrees when their weights can be excluded. The unrestricted problem remains open. Independent mathematical review is pending.

## Reproduction

Run from this directory with Python 3.9 or later, using enabled assertions. The programs use the standard library and project files.

```sh
set -eo pipefail
for name in triangular cutoff signed bounds ordinary
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [triangular.py](triangular.py) expands the insertion matrix before contraction and checks every triangular entry and the exact rank. [Output](triangular.txt).
* [cutoff.py](cutoff.py) computes the homology of test modules at successive cutoffs by exact elimination. [Output](cutoff.txt).
* [signed.py](signed.py) compares direct alternating tails of these modules with the marked expression. [Output](signed.txt).
* [bounds.py](bounds.py) checks the endpoint and incidence inequalities and compares three full character formulas. [Output](bounds.txt).
* [ordinary.py](ordinary.py) computes ordinary multiplicities with the site degree enforced. It includes a separate test of the bound in Corollary 7. [Output](ordinary.txt).

Project inputs include [relations.py](../binary-syzygies/relations.py), [equations.py](../binary-incidence/equations.py), [two_sites.py](../binary-incidence/two_sites.py), [diagonal.py](../binary-diagonal/diagonal.py), [cluster.py](../common-roots/cluster.py), [terms.py](../binary-pairs/terms.py), [threshold.py](../binary-jets/threshold.py), [corners.py](../binary-tableaux/corners.py), and [increments.py](../binary-tableaux/increments.py).
