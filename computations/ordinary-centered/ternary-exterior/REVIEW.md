# Internal review of the odd-block argument

Reviewed during drafting on 23 December 2026 by the authoring system. External review and formal verification are pending.

## Main checks

1. The odd sign is $(-1)^{k-1}$ on a cycle of length $k$. The polynomial in the exceptional alphabets has finite degree for the coefficient in use. There is no need to expand the unmarked product as an infinite logarithmic series at $z>1$. Removing the sign on cycles using exceptional letters altered 1,519 of 3,322 exact answers.
2. In (5) we use an actual weight before Weyl subtraction. Nonnegative Schur multiplicities follow by the rational Cauchy calculation on the balanced weight in [the mixed identity](../mixed-center/Mixed.md). The half-unit shifts come from the means of the unit squares. Omitting them would invalidate the finite claim, including for the complete triangles.
3. In (6) the coefficient comparison is at the same outer degree $a$ first. Changing the inner degree preserves equality of monomials on a site, and preserves their distinctness as well. A positive exceptional letter supplied by a root can lower the cost in the first two coordinates. It forces at least one more unmarked site. The inequality $c_N\ge\xi$ pays for that change. The diagonal must be legal before multiplication in the outer algebra. Out of the 344 tested instances satisfying the finite criterion, 141 have positive source and 53 also have $B>a$.
4. The proof of (8) needs a uniform bound on the change of the logarithm under one added box. A bound on the entire logarithm alone would give an error too large at small gaps. The shift of a site diagonal uses $zY=O(a/X)$, including when $z$ tends to zero. Both estimates come from [the labelled expansion](../ternary-deviations/Deviation.md#3-a-logarithm-for-the-exceptional-rows) with a sign of modulus one.
5. In (11) the limit of the reduced function at the positive end uses $I(e^h)=h^3/6+O(h+1)$. This gives the threshold $9/2$ for the reciprocal parameter. Strict growth in Proposition 4 requires a fixed margin. The proof does not treat divergence of $w$ at the critical value. Only the target is evaluated at a stationary point. The source uses an absolute upper bound at the same radii.
6. The implications in Section 5 use [the second-row result](../quadratic-second/Second.md), [the height estimate](../tail-prefix/Prefix.md), [the first-row result](../binary-minors/Minors.md) and [redistribution](../redistribution/Comparison.md). Those earlier drafts were treated as inputs. The finite results in Sections 2, 3 and 6 do not use these asymptotic comparisons.
7. The complete triangle in Section 6 includes every point on its boundary. This forces a unique set at minimum cost. With $g$ negative letters and $g$ further sites, every such site uses one letter. The corresponding representation is an exterior power, with exactly one copy of the required column. A partial boundary would require a separate multiplicity calculation.

## Unresolved portion

A sequence approaching the product $2/9$ can still lie above the finite bound (6). The examples demonstrate equality only in their stated family. None of the numerical checks establishes positivity throughout the remaining range.
