# Internal review

29 December 2026. The arguments here and the earlier project inputs await independent review and formal verification.

## Interpolation

* The character of the extra sign is chosen separately for each parity of the main degree. The tensor twists for the auxiliary arguments total $-p$. Together with the $N$ twists on the list this gives exactly $-(N+p)$.
* The good summand requires a pure power on the receiver. For a different common direction, any positive exponent in the original direction there rules out the good summand. For exponent zero we only ask to kill profiles with another prescribed marked slot pure in the original direction. This condition is essential to the disjointness check.
* Derivatives in the two exceptional positions have respective torus weights $-1$ and $r$. The latter is outside the tangent weights of the orbit for $r\ge2$. For weight $-1$, losing one copy at the receiver leaves the full exponent at a member of $C$. Losing it elsewhere leaves receiver exponent one. Both value conditions occur explicitly.
* Taylor lifting is along a nonzero closed orbit. The normal coefficient prescription on the full normal space vanishes on the two derivative argument spaces for every normal vector. Combining it with the tangent equation gives the full derivative conditions to arbitrarily high order. The Rees calculation then controls the quotient of the value and derivative modules by the image. Scalar invariant multiplication on that image has no extra derivative term, since the scalar derivative has nonzero torus weight.
* For list length uniformity one must permit derivatives at every position. Then the condition is stable under arbitrary linear combinations of the positions, and extension by ignoring extra entries is allowed. Polarization to degree one in each argument preserves all conditions.

## Application

* Regular products need not be repeated powers of a single bracket. The finite-degree generation argument decomposes long ones into sums of products of disjoint bounded regular factors. Passing to a subsequence and dropping factors yields the required fixed repeatable monomial.
* The maximal number of heavy labels is taken among products persisting with that particular monomial. A hit on a separate private group can lose the group. All other groups remain and provide enough extra copies for every exclusion involving the first polynomial. No assertion is needed for a derivative satisfying the transfer equation on its own.
* Losing a heavy label at the receiver is the only case allowing any unmarked main position. It permits one such position only if the new receiver candidate $u$ is marked. If a main label is hit, the remaining main exponents are all one. These are the two first derivatives in Theorem 2.
* Marking degree-zero auxiliary labels only affects the donor count. All slots in the original fixed product are marked. There are $D_0+r-p_0$ slots of degree $D_0$ to transfer and $p_0$ of degree $D_0+r$, all strict in this order.
* The argument proves an implication from long regular products. It does not establish their presence, and it does not bound the number of heavy labels from above. The examples concern the symmetric part of the coefficient theorem only.
