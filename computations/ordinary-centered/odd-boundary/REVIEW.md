# Internal review of the two-column test

25 December 2026. This is a self-review of [the draft](Proof.md). The mathematical proofs here and the earlier project inputs await independent review and formal verification.

## The finite restriction

1. The exterior algebra in (3) is used before transposing either alphabet. Both one-letter factors are exterior powers. At degree $M=0$ the deficit-only one-letter space is zero, and every deficit letter must be counted among the higher sites. Forgetting the kernel equations can only enlarge the available space.
2. The cap is on the largest part of each of the two one-letter alphabet labels. The letters on all higher sites can create boxes beyond those two caps only up to their combined degree. This gives the sum of the two positive excesses in (3). There is no independence assumption on the two alphabet types contributed by the higher sites.
3. The width is $p=b+r$ in the specialization. Using $E_p=H_2+\Delta-rd$ exactly matters for the constant. A count at $c$ using the first two transposed letters alone would lose $2r$ inside the parentheses in (1). The direct character check includes cases of zero slack at positive source.
4. Across the six parameter triples the [ordinary check](ordinary.py) tests (1) on 5,860 eligible shapes, including 26 where its right side is smaller than the left. Their source coefficients are all zero. For (3) there are 71,110 tests counting the choices of width and bottom count separately, including 262 rejections. The calculation sums every source coefficient against its Weyl dimension to check the full dimension at each parameter triple. These finite checks concern the source condition, not the threshold in Theorem 2.

## Comparison and sharpness

1. When $r=2$ the second summand on the left of (1) is exactly $E$. If the first bottom row is at least $c+2$, all counted rows have zero deficit at $c$ by order. Otherwise (1) gives $E=o(a)$ on any counterexample sequence with $(2H_2+\Delta-a)_+=o(a)$. At larger $r$ the proposition controls a different deficit and this step would not give the same conclusion.
2. At fixed $d$ the earlier interval bound on the total number of long rows is not needed on its boundary. There are only two rows in the first matrix. The number of later rows of the second matrix needs to be bounded by $C_r$ here. Its available dimension is $C_d\ge3D_d>3C_r$, so the spare columns and rectangular invariant conditions hold. At growing $d$ the interval theorem itself eventually allows the fixed value $C_r+2$.
3. In the example only two cubics need to be coprime to get injectivity of the derivative map on 58 rows. In checking the rank one may repeat the four pure powers. The commuting multipliers need not be nonzero at this same evaluation. The rank test supplies a nonzero polynomial coefficient and multiplication then uses the domain property.
4. The example has $a=58164$ at $y=5$. Its positive source is established at every stated parameter. The comparison on the family still needs the nonexplicit sufficiently-large condition. The example rules out shifting the upper cutoff in (1) from 58 down to 57 with bounded additive loss at $r=4$. It does not optimize other constants.
