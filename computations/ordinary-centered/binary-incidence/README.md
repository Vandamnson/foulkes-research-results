# Repeated-root incidence and two corrections

[Theorem and proof](Incidence.md) · [Independent coefficient calculation](Counting.md) · [Internal review](REVIEW.md) · [Two-correction argument](../binary-pairs/README.md)

For $b>a$ and $\lambda=(A,B,q^v,(q-2)^{L-2-v})$ of length $4\le L\le a$, with $q\ge3$, $1\le v\le L-2$ and $2B\le L(L-2q)$, this draft proposes the ordinary Foulkes comparison. It removes the extra sufficient condition on $B$ in the earlier argument. The geometric calculation also addresses higher orders of divisibility. The argument and its earlier inputs await independent review.

## Checks

Run from this directory in the repository with Python 3.9 or later and no optimization. Only the standard library and nearby project files are needed.

```sh
set -eo pipefail
for name in equations weights two_sites enumerate_sites
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
shasum -a 256 -c SHA256SUMS
```

* [equations.py](equations.py) computes each full Euler character via the equations of the repeated root, the original divisor complex and the filtration by root assignments. [Transcript](equations.txt).
* [weights.py](weights.py) checks the signed weight formula, the correction from line cohomology and the strict inequality. [Transcript](weights.txt).
* [two_sites.py](two_sites.py) compares the ordinary multiplicities by removing up to two sites above the degree cap, then checks the change in the lower estimate. [Transcript](two_sites.txt).
* [enumerate_sites.py](enumerate_sites.py) tests the two-site formula against a multiset count and a full Weyl alternant. [Transcript](enumerate_sites.txt).

The local inputs are [diagonal.py](../binary-diagonal/diagonal.py), [cluster.py](../common-roots/cluster.py), [terms.py](../binary-pairs/terms.py), [threshold.py](../binary-jets/threshold.py), [corners.py](../binary-tableaux/corners.py) and [increments.py](../binary-tableaux/increments.py).
