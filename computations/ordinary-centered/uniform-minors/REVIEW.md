# Internal review

These are self-review notes. The arguments await independent review and formal verification.

## 1. Common kernel

The [proof](Minors.md) needs alternation of single positions from distinct blocks. In the symmetric power, after fixing the remaining positions in those blocks, the signed sum is a determinant of derivatives. If two column lists coincide the determinant is zero automatically. Nesting of alternating projections allows us to choose a maximal nonzero set $B$.

The transposition step uses all positions of the untouched blocks. It does not require the projected vector to stay alternating in the blocks meeting $B$. Only the positions in $B$ from those blocks enter the restricted symmetric group. On the other positions of the touched blocks we use just the total number of tensor factors. This distinction gives the bound on the tail and the determinant factor in the rectangle. The even sharpness example is in degree $m+1$, below the order of the derivatives.

## 2. Passage to the comparison

In [the application](Proof.md) the first count uses the fact that degree-one sites have odd parity, even when the reference width is odd. An occurrence of a later letter charged to a degree-one site is disjoint from the later letters used to bound higher degrees. The full row alphabet is retained in the minor test. Thus the relevant part of the row label equals the number of rows reaching $b$.

The strict inequalities imply $p>\delta+E$ and at least $2E+6$ sites of degree at least two. These are the hypotheses for the core label and the [separation argument](../fixed-intervals/Separation.md). The [map](../exterior-minors/Proof.md#2-shifting-the-site-sizes) and the [extraction](../fixed-intervals/Proof.md#3-what-a-kernel-forces) use a finite alphabet for each input. All growth estimates for these steps are supplied by the explicit inequalities here. No regular-moment or asymptotic interpolation estimate is used in the injection.

The finite tests check individual statements and the example arithmetic. They do not directly compute plethysm coefficients at the large parameters of the example. Positivity there uses the signed comparison and the earlier squared flag minor argument. The comparison still has size and shape restrictions.
