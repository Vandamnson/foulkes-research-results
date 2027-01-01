# Binary flags and the second transvectant

These research drafts concern the ordinary Foulkes comparison in characteristic zero. See the [internal review](REVIEW.md). The unrestricted conjecture remains open. Independent review and formal verification are pending.

* [Flags](Proof.md) defines successive binary differences $F_j^X$ and $G_j=F_j^T-F_j^S$. It gives their source expansion and a stable comparison.
* [Geometry](Geometry.md) identifies the highest quotients on both sides. The canonical map on the quotients is surjective under either of two finite estimates. Section 4 gives a recurrence for its rank defect. Only the target computation of Flags is needed for the geometric proof of the stable comparison.
* [Paired lifts](Paired.md) give the second estimate by explicit contractions. The coefficient of the area far below the second row is $1/2$ in this bound.
* [The first gap boundary](Second.md) gives an exact kernel for the induced second transvectant and an infinite family where $G_2$ decreases in its direction. The loss is quadratic and equals a balanced ordinary multiplicity difference.
* [The first transverse width boundary](Wall.md) computes a different correction. The sign can obstruct higher differences even for adjacent orders with every shifted label dominant.
* [Recurrences](Recurrences.md) records how the binary differences sum back to ordinary multiplicities.

The binary operators are those of the project's [centered-raising draft](../centered-raising/Proof.md). The notation $Z_j$ and the scalar filtration comparison refer to Section 2 of [Mixed differences](../mixed-layers/Proof.md). The proofs of the highest quotient results use [Kostant's theorem](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/05B04F7EE47628E3EFFD49B04DD152AA/S0010437X0200074Xa.pdf/div-class-title-local-intersection-cohomology-of-baily-borel-compactifications-div.pdf#page=11) for the cohomology of the nilradical of a parabolic subalgebra. The notes make no claim of priority.

## Finite checks

The local scripts use only the Python standard library. Run with Python 3.10 or later, assertions enabled, from the directory containing this file.

```sh
set -eo pipefail
for t in frame quotients second strip wall formula recurrence primitive difference
do
    python3 -B "$t.py" | diff -u "$t.txt" -
    echo "verified $t"
done
shasum -a 256 -c SHA256SUMS
```

* [Frame](frame.txt) tests 6,345 shear identities and 150 leading terms in one transverse letter over the finite field of size 1,000,003.
* [Quotients](quotients.txt) constructs the two raising matrices and the actual canonical map after imposing the binary flag, over the same finite field. The tests compare 16 highest-space dimensions in each orientation with the expected values. At $(a,b,j)=(5,10,2)$ and $\lambda=(27,21,2)$ they distinguish the actual dimensions $(3,5)$ from the difference values $(4,7)$ in [Second](second.txt). Four further computations give the ranks of multiplication by $Q_2$ on these highest quotients. At the first gap boundary in order five the ranks are three and five, both isomorphisms on the genuine quotients. The modular ranks are checks of examples.
* [Second](second.txt) verifies the partial fractions and balanced formula at even orders up to 1,000. Four examples independently use full plethysm coefficients.
* [Strip](strip.txt) checks 60 labels in the first-gap strip, including 52 with a nonzero missing kernel on at least one side and 36 comparisons to the stabilized expressions.
* [Wall](wall.txt) checks 244 signed corrections, including repeated top transverse rows. The binary residuals for the infinite family use a separate bounded-partition count.
* [Formula](formula.txt) checks 2,925 source expansions and 1,810 stable target formulas, including 545 source expansions with nonzero later terms. It uses cycle traces in the coinvariant algebras and a free-alphabet count.
* [Recurrence](recurrence.txt) checks the summation identities at 5,865 labels. Its negative values identify failed stronger inequalities.
* [Primitive](primitive.txt) tests gap-restricted differences in orders one through six. Entries labeled failed indicate failure of the unrestricted comparison of differences, beyond the asserted ranges.
* [Difference](difference.txt) tests the original two-box shift on both orientations at 20,150 labels. There are no decreases of the ordinary difference in this sample along that shift. This sample does not establish monotonicity.

The exact Schur coefficient routines are in [binary_counts.py](binary_counts.py), based on the [first-row branching test](../minimum-sites/branch.py). The scripts are finite checks and do not establish the general proofs.
