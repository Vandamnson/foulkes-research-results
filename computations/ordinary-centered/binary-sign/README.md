# The sign on negative lines in ordinary Foulkes multiplicities

[Proof draft](Sign.md) · [Sign argument](Sign.md#2-positive-degrees-on-the-invariant-row) · [Formal monotonicity](Sign.md#5-a-formal-monotonicity-statement-at-every-weight) · [Infinite family](Sign.md#7-a-positive-family-on-the-scale-of-the-product-of-height-and-degree) · [Internal review](REVIEW.md)

For $b>a$, $\lambda=(A,B,\nu)\vdash ab$, $4\le L=\ell(\lambda)\le a$, $q=\lambda_3\ge3$, let $r$ be the second column height of $\nu$ and $t$ its number of boxes to the right of that column. Put $p=|\nu|$, $E=t+2(q-2)$ and $P=p+2q$. The draft proposes the ordinary comparison if
$$
     t<r,\qquad E<L,\qquad B+P\le(L-E)(a-E),\qquad 2B+p\le L(2a-L).
$$
This permits $B/L^2$ to be unbounded. The proof uses the sign from permuting degree-one cohomology factors on ordered roots and a Hilbert series of relations on the affine binary chart. The [previous finite test](../binary-distance/Distance.md) treats other tails. The family in Section 7 also falls under [an earlier asymptotic result](../nearly-linear/Margin.md) at sufficiently large degrees. Independent review is pending and the unrestricted conjecture remains open.

## Reproduction

From this directory use Python 3.10 or later with assertions enabled. The checks require only the standard library and repository files.

```sh
set -eo pipefail
for name in signs bounds endpoints ordinary transpose
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [signs.py](signs.py) computes symmetric projection by the cycle index on Schur modules, with and without the sign on negative lines. [Output](signs.txt).
* [bounds.py](bounds.py) tests the finite inequalities, centered vanishing, incidence characters and parameters of the infinite family. [Output](bounds.txt).
* [endpoints.py](endpoints.py) compares the formal and finite series on a model with a single offset, including weights beyond where the two computations agree. [Output](endpoints.txt).
* [ordinary.py](ordinary.py) implements (1) as `test(a,nu,B)` using a tuple for $\nu$, and computes eight ordinary examples with all site caps imposed. [Output](ordinary.txt).
* [transpose.py](transpose.py) tests whole intervals of $B$ independently by transposing the transverse character. [Output](transpose.txt).

These checks use [full.py](../common-roots/full.py), [cluster.py](../common-roots/cluster.py), [equations.py](../binary-incidence/equations.py), [two_sites.py](../binary-incidence/two_sites.py), [diagonal.py](../binary-diagonal/diagonal.py), the transposed calculation [endpoints.py](../binary-diagonal/endpoints.py), [terms.py](../binary-pairs/terms.py), [threshold.py](../binary-jets/threshold.py), [corners.py](../binary-tableaux/corners.py) and [increments.py](../binary-tableaux/increments.py). For the earlier arguments see the [transfer tests](../binary-all-rows/README.md) and the [relation matrices](../binary-syzygies/relations.py).
