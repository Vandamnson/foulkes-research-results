# Internal review

This is a model-assisted draft with internal reviews by other model instances. Independent mathematical review and formal verification are pending.

## Character calculation

The two original spaces and the square have cohomology concentrated in degree zero at the stated type. For the square the needed margin follows from $a^2-|\mu|\ge aH-aL\ge B$. The replacement of the differential is made only after passing to the Euler characteristic. The outside sites are spectators. A resolution by full spaces of the specified, possibly different, caps gives vanishing on each summand. In passing to further quotients the relevant segment is $H^j(\text{larger cap})\to H^j(\text{quotient})\to H^{j+1}(\text{smaller cap})$ for $j>0$. Multiplicity extraction and taking the middle permutation invariants are exact.

The exterior letters count toward the total type. The proof of (6) pays for the loss of up to $a$ boxes and for all $g+1$ padded zeros. For (7) we use a contributing source term in degree zero. The two estimates have different roles. The first controls the cost of the interval shifts, the second counts the much smaller set of values near the final destinations. The common sector contains exactly the terms counted at the square, by the same profile sum. All other output profiles used for the estimate have no zero-degree sites.

## Finite bounds

The initial split was first checked with a wider middle interval and a larger constant. The revised version uses $H\ge128L$, splits off the second region $[3H/2,2H)$, and retains at least a quarter of the common lists. Rounding leaves at least $H/2-g$ legal starting values in each initial region. The cohomological margin now uses $s\le2aL/H$ and loses at most $7aL$ after subtracting the residual type. The expected first two jump costs are bounded by $5.1g$ and $5.125g$, respectively. The two failure probabilities sum to at most $3617/5120$. The maximum receiver load before the final transfer is strictly below $0.159a$. Since $g/a\le1/(124\cdot32)$, adding the full last charge still leaves the receiver below $a/2$.

The averaging is over the same list distribution for every input. Summation over the receiver count is separate. At fixed list and count the recorded ranks recover the original degree profile, the marker and the final split, including the receiver order. Unchanged degrees never coincide with newly assigned marked values. The product of the transfers is equivariant for the final stabilizer. A repeated degree may split, and the donor moves within each resulting repeated class are identical.

## Tests and limits

* The finite inequalities were evaluated with rational arithmetic at 12,879 parameter pairs. The explicit positive-source family was tested at 3,024 inputs, including growing numbers of missing rows. The family meets the criterion at $(a,t,H)=(18465,0,577)$.
* The two-letter translation calculation compares 6,865 full and split Euler characteristics. It also finds nonzero higher cohomology outside the checked sufficient bounds. This is why the character decomposition alone would not prove positivity of every summand.
* The interval script checks 1,207,872 individual inversions and 3,370 complete representative profiles with one to nine receivers. The profiles are synthetic tests of the combinatorial rules. They need not occur in a given highest space.
* The transfer matrices have the predicted input rank and final permutation symmetry. In a negative control a receiver ends at the same degree as a donor of a different initial degree. Rank is retained but the output symmetry can fail. The separation and avoidance requirements in Section 3 exclude this case.

The finite argument uses the indicated translation and interval calculations. The asymptotic application additionally invokes the polynomial-gap and second-row drafts. All claims remain subject to review.
