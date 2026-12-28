# Even gaps for every third part at most two

[Proof](Proof.md) · [Transfer](Proof.md#3-one-map-at-all-twists) · [Decomposition](Proof.md#5-a-single-hook-beyond-the-area) · [Internal review](REVIEW.md)

For $b>a$ with **even** $b-a$, this draft proposes the ordinary Foulkes comparison
$$
           [s_\lambda]\,h_b[h_a]\ge [s_\lambda]\,h_a[h_b]
              \qquad(\lambda\vdash ab,\ \lambda_3\le2).
$$
The proof has no asymptotic onset and allows all column heights. It compares the two multiplicities at each individual shape. Independent review and formal verification are pending.

For the binary part of the argument, evaluate degree-$s$ forms on subsets of a set of points. This gives an isomorphism of spaces of polynomial maps. A symplectic contraction turns the isomorphism into a matrix whose entries are homogeneous of degree $b-a$. It gives a comparison on every graded coefficient module generated in the specified degree.

For the ordinary comparison the key identity is (7). It separates the portion where every retained site is occupied by at least one transverse letter from an explicit Schur functor of hook shape. The first piece uses surjectivity and the hook uses injectivity at a lower degree. The latter inequality on its own can fail at odd gaps, with an example in Section 7. The unrestricted conjecture remains open in this work.

## Reproduction

Use Python 3.10 or later with assertions enabled and the standard library. Run the following from this directory in the repository.

```
set -eo pipefail
for name in transfer decomposition generation comparison
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The checks use [collision-interpolation](../collision-interpolation/README.md) and its dependencies [common-roots](../common-roots/README.md), [polarized-quotient](../polarized-quotient/README.md) and [root-contraction](../root-contraction/README.md).

* [Transfer](transfer.txt) builds 29 actual exterior-power matrices using Pfaffian minors and checks full rank modulo $1{,}000{,}003$. These ranks imply full rank in characteristic zero for the tested matrices.
* [Decomposition](decomposition.txt) checks 7,425 binary characters, with 3,211 individual checks by full Weyl alternation.
* [Generation](generation.txt) tests ordered multiplication and the length estimate in the shear cohomology argument. At a square with both minors full the ordered map misses one dimension in the example. The proof handles that case after averaging.
* [Comparison](comparison.txt) separates the summands in 880 choices of orders and column heights, including 500 below the earlier area condition. It covers 60,258 legal second rows and records the odd-gap obstruction before restoring the column factor.

These finite checks do not certify the general proof.
