# A drop of arbitrary size from row three to row four

[Statement](Boundary.md#1-a-drop-of-arbitrary-size) · [Alternating lift](Boundary.md#3-an-alternating-lift) · [Degree change](Boundary.md#5-changing-the-degree-using-only-the-first-relations) · [Strict family](Boundary.md#6-the-comparison-and-a-strict-family) · [Review](REVIEW.md)

The draft gives a proposed ordinary Foulkes comparison for $b>a$ and $\lambda=(A,B,q,r^{L-3})$ of length $4\le L\le a$ with $q\ge3$, $1\le r\le q$ and $2B\le L(L-2q)$. It allows arbitrarily many interacting offsets in shear degree one. It compares second syzygies at a fixed auxiliary site degree, then changes the degree by counting marked parts. Independent mathematical review of the argument and its earlier inputs is pending.

## Reproduction

Use Python 3.9 or later with assertions enabled, from this directory. The scripts use only the standard library and the project inputs below.

```sh
set -eo pipefail
for name in lift incidence cap ordinary
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [lift.py](lift.py) expands the alternating lift into binary transvectants and computes exact ranks for modules on two successive site counts. [Output](lift.txt).
* [incidence.py](incidence.py) tests the weight exclusion and compares three computations of the incidence Euler characters. [Output](incidence.txt).
* [cap.py](cap.py) evaluates the alternating tails on model modules using complete binary characters, then compares the change in site degree with marked partitions. [Output](cap.txt).
* [ordinary.py](ordinary.py) uses capped Weyl coefficients for the actual two ordinary multiplicities, with the rank-free lower bound from (20). [Output](ordinary.txt).

The models isolate algebraic steps of the argument. The ordinary check uses the given full shapes and includes examples with the cap active. None of the finite tests constitutes verification of the general proof.

The shared inputs are [relations.py](../binary-syzygies/relations.py), [two_sites.py](../binary-incidence/two_sites.py), [equations.py](../binary-incidence/equations.py), [diagonal.py](../binary-diagonal/diagonal.py), [terms.py](../binary-pairs/terms.py), [threshold.py](../binary-jets/threshold.py), [corners.py](../binary-tableaux/corners.py), [increments.py](../binary-tableaux/increments.py) and [cluster.py](../common-roots/cluster.py).
