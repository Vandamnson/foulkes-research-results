# Internal review

This is a model-assisted internal review of the research draft. Two additional model instances checked the new arguments. Independent mathematical review and formal verification are pending.

## Reduction

The [earlier logarithmic window](../logarithmic-window/Proof.md) and [polynomial-gap corollary](../corner-response/Proof.md) are inputs. The first gives bounds on $g,M,e,k$. The second gives a median asymptotic to $a$. Neither is taken to give the stronger median estimate proved here. The area calculation gives a margin strictly larger than $a$ at the auxiliary target.

At $q=a$ and maximal residual degree, the [marked expansion](../double-power/Cap.md) has no free singleton slot. The usual exchange at that degree would be invalid. Instead the degree requirement at the marked coordinate directly forces an occurrence in every nonsingleton column. Subtraction of the generators leaves smaller residual degrees, which have a free singleton. The row generators use the full positive-degree ideal of the remaining centered coordinates. The missing-label test is on the sum, with the two labels present when the residual degree is positive. At degree zero the number of singleton slots is positive. These observations give the same $Z(K)$ bound as below the endpoint.

The abandoned shortcut of normalizing both binary columns in a covariant with one free output does not enter this draft. It gives the range $[B-b,A-b]$ for the remaining second powers, which does not give the required upper bound $B-b$ for general $A$.

## Weights and caps

* In the many-class calculation the actual scalar total can start at $K$. The quadratic saving from moving high classes suffices for the two fresh exponents. The total increase of ordinary weights is bounded by the color sum and the terminal degree.
* For few classes a single joint class can supply the selected labels, even when their compressed exponent must be positive. The chosen interval is unoccupied before transfer. At fixed record, the resulting joint orbit determines the earlier orbit and the subset of weights used. The new stabilizer fixes the selected labels separately. This gives the stated dimension comparison without a factorial charge for naming them.
* The interval shifts are common to weights with the same record. The first jump is bounded by $16r$ for an initial region of length $r$. All active regions are at distance at least $H/2$ from the median effective degree. Their occupancy bound gives $O(aT(1+M)/H)=o(a)$ cost. No extra labels merge when the ordinary exponents are held fixed.
* The affine complementary degree bound is applied before restriction. After restriction the projection is triangular in the donor weight. The two scalar exponents force the correct marks. The common derivative respects the combined degree cap, and a symmetric scalar multiplier spends at most the reserved degree.

## Test corrections

The first minor test missed the sign from moving the constant row past the contracted covectors. A separate graph check added individual upper bounds in place of the homogeneous total. Both checks were corrected before publication. The exterior construction uses the determinant twist, and the graph estimates use twice the edge count for total degree and twice each vertex degree for the individual bound. The arguments in the draft use those conventions.

See [the finite checks](README.md). The proof relies on the linked earlier estimates. The finite dimension checks at $q=a$ are separate tests of the reduction, without a claim that the asymptotic comparison applies at those ranks.
