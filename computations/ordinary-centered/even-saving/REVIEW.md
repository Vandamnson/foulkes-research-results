# Internal review

Self-review of 27 December 2026. Independent review of the argument and its project dependencies, and formal verification, are pending.

## Restriction

The missing-column estimate is used separately for each pivot system. The first set used for scaling has size $l$ and contains as many unused columns as possible. The new unused set is disjoint from it because the entire scaled set is in the new pivots. The second estimate survives taking the lowest power of the first parameter, since only the new pivots appear in the denominators. After selecting a bottom monomial there, an original contribution cannot have acquired any bottom degrees on the unused free columns from eliminating pivot entries. Those entries would have introduced a free negative letter on the same column. This gives both bounds on one profile even if the polynomial is a sum of many profiles.

The test in [switch.py](switch.py) takes $p$ rows and $3p$ columns with two sets of $p-1$ anchors. For either anchor set use its determinant with an active column as coefficient of the corresponding scalar negative entry. The sum of these weighted entries is zero on incidence by determinant expansion. With $n$ active sites take Newton's formula for the elementary function of degree $n+1$ with the first power sum omitted. It vanishes on incidence, has no singleton site, and has the specified derivative there. Fill the active sites to a common difference $n+1$, using a fixed number of bottom entries so the two terms have the same total bottom degree. The pivot and support arguments in Section 3 are local and independent of the numerical relation between the top dimension and site difference used for Foulkes. These tests use this local generality. The finite differences are checks at the displayed sample points only.

## The four copies

The averages use the two classes of occupied and empty sites separately. The order of occupied sites may depend on the product of minors being tested. The averaged polynomials and their Gram matrix are unchanged by this order. At gap two the mixed block uses $s$ sites of each class. The test computes sums over matchings with fixed crossing count, proportional to those averages. Each within-occupied square contributes two powers in the row scaling. Each cross square has nonzero constant term at generic real entries. Their four orders are distinct, and common factors from other blocks can be cancelled in the symmetric algebra on two copies of the space of forms.

The first lower bound uses the mixed model, the first-derivative argument, ground invariants, and the stacked determinant test. The second lower bound uses the four-tensor lemma and the staged corrections from the earlier even-width draft. The pure projection only needs a bound on occupied sites common to the entire second class. Preserving the original pure profile after projection is unnecessary. The projected input is recovered before separating the lists.

## Scope and constants

The division is by $E=M-2k$ for an original profile, where $k$ is its number of parts. The two bounds meet at $l=13g/19$, $E=0$. A maximum of two four-copy bounds covers twice the total without treating the images as disjoint. The numerical coefficient uses $1+19/75=94/75$. The finite statement includes an additive term and makes no claim that a fixed moderate width realizes the limiting ratio. Only the uniform asymptotic deduction uses interpolation and quadratic stabilization at larger gaps.
