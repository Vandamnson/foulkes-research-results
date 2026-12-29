# Internal review of the ternary degree argument

This is an internal check of a proposed proof. Independent mathematical review is pending.

## What is quantified

The test begins with any nonzero monomial of a given order, then optimizes over **all** nonzero monomials at that order. A bound on the degree is assumed only for a selected optimizer along a contradictory sequence. Every competing coefficient is compared before transfer. In particular a competitor of degree $L+1$ is eligible. The conclusion allows monomials with small degrees to coexist with others of large degree.

The [earlier result on balanced products](../ternary-balance/Proof.md) and the [decomposition at bounded degree](../ternary-tetrahedron/Proof.md) supply the excess estimate. The argument does not claim that a concentrated product has this excess. The [cofactor compression](../singleton-blocks/Proof.md) requires at least two positions of zero tail degree in the singleton set after taking a component. Three tail rows and at least five singletons suffice. This does not assume a bound on the total tail weight.

## Coefficient conditions

* The positive receiver direction has weight $d$ and the negative directions number strictly less than $d$. Hence no nonempty subset has weight zero. This is needed for linearity over the larger invariant ring. A generic mixed derivative of weights $+1,-1$ would fail this check.
* At the boundary $\tau=-3$, separating the marked singleton and the unmarked two into the coefficient argument allows a swap of their roles to be killed by a value condition. This avoids introducing a pair of opposite weights in the derivative data.
* The one negative tangent correction is used only at receiver degree at least three. After losing a letter there, its weight is still at least two, hence normal. Lowering the exponent at the new position instead leaves a full receiver to exclude the other common lines.
* A single positive tangent raises the exponent one at the new position by at most one. A second such tangent can reach the full cubic. The two-direction clause uses a different argument, by placing the ordinary directions in a normal complement on the jointly spanning locus. The proof justifies this locus when the unmarked twos are numerous by counting brackets entirely on marked positions.
* The two bad loci in the extension argument each give an ideal-power condition. The proof uses Artin–Rees to pass from the intersection of the two high powers to a power of their product. Finiteness over the larger invariant ring and uniqueness over closed points are the inputs that let those powers act on the obstruction.
* When using many brackets on marked positions to vanish to high order, one selects disjoint label sets first. Each alternating contraction then has entries in the full ideal of the deficient locus. The symmetric tensor at an individual label need not be a pure power.

## Checks on selection

The local enumeration includes all types of receiver, a missing marked singleton, marks at previously unmarked twos, losses of singleton labels and the boundary at $\tau=-4$. The missing main labels of degree at least three have the same effect on the counts, so the script represents each by degree three. It allows local patterns regardless of whether a global bracket monomial realizes them.

The equality case of the last transfer needs one singleton outside the donor set. This is available in the all-singleton donor branch. At $\tau=-3$ with all repeated positions marked, it would fail. The extra degree-two donor there instead makes every transfer strict. The finite trace check includes the failure with a single determinant slot.

No finite computation here proves the algebraic extension steps or resolves the remaining case of unbounded label degrees.
