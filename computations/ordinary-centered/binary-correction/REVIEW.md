# Review record

Internal review of [Absorbing the finite correction at adjacent odd widths](Comparison.md), 19 December 2026. The proof has not received independent mathematical certification or formal verification.

## Inputs and limitations

* [The binary calculation](../binary-stability/Comparison.md) supplies the equality $S=A$ for $b\ge w+1$, the injection avoiding bidegree $(1,1)$ and the signed correction for $w\le b$. In the new range with $L\ge0$, both $h,v$ exceed $2L$, so these hypotheses hold. For $L<0$ the comparison follows directly from the earlier formula.
* The size identity $2v=w+2-e$ gives $v\ge2L+11$ exactly when $4b\ge7w+16+e$. The [transfer estimate](../disjoint-transfer/Surplus.md) is used for $e\ge3$ in Corollary 2. The estimate $w\le6K+6+3e$ for $e\le2$ needs a positive source, which may be assumed.
* All conclusions concern the ordinary comparison. The argument does not prove a rank statement for the original canonical map.

## Sensitive steps

1. Removing the free rows needs $\sigma_1,\theta_1\ge L$ in addition to the degree bound. If $\tau>L$ the correction vanishes by Pieri. Otherwise $h,v\ge2L$ ensure both inequalities. This justifies the two first-letter substitutions on the residual character.
2. The scalar factor from the cost-one $X$ generator combines with the signed denominator to give $1/(1-z^2)$. During checking, the initial inventory omitted the five copies at $(0,2)$. The test at $L=2,e=0$ for one-row partitions then gave two instead of three. Restoring costs two through six corrects the formula. Their absolute bias is at most four and their total $X$ degree plus primed count is at most four, so (6) and (7) still hold with the original constants.
3. The scalar shift includes every equal-degree scalar mode starting at $(1,1)$. Shifting only the first pair would collide with existing modes at $(2,2)$. The primed group decomposition is taken before assigning the padding powers, so all choices are constant on each relevant highest subspace.
4. Formula (8) pairs two formal positions inside a bracket and introduces one external quadratic generator. Its four terms cancel the shear substitutions. With a bracket $[Z_i Z_j]$ the general formula gives twice the stated special replacement. Formula (9) has bias zero. Equation (12) counts signs in (10) and in unused scalar factors together, after the extra factor in (9) has been subtracted. Parity in (12) uses $e=2+h-v$ and $p\equiv h-S_0$ modulo two.
5. Specialization (13) kills the entire swapped summand because $p>0$. Each surviving correction from (8) or (10) strictly increases the count of primed quadratic or primed cubic factors used in Section 7. The least count therefore detects an input even if other multidegrees occur in the same linear combination. The auxiliary exponent and the total cost together determine both summand indices of (5).
6. The example with growing tails uses a determinant of a symmetric matrix of independent generators. Its congruence character gives the rectangular type with two boxes in each row. The source determinant uses bidegree $(2,1)$, which survives the source deletions. The other source bracket has exponent $m+4$ in the single core letter.

## Computations

The [positive extraction](reduced.py) agrees with the [signed product](../binary-stability/correction.py) on the recorded grid. This checks the complete formula, including the scalar factors and the two smaller Weyl differences. The [lift check](lift.py) expands the polynomials at the degree threshold through $L=8$ with one primed letter per alphabet. It tests both raising operators, total degrees, core balance, removal of the swapped terms and uniqueness of the least-count coefficient. It sums over sign placements instead of dividing by their number, retaining the explicit nonzero binomial scalar. It does not test arbitrary primed dimensions.

The [finite check](finite.py) computes the original mixed numerator and symmetric ground factor before any cost reduction. For the limiting target it counts balanced monomials and swap-fixed monomials separately. The packed polynomial coefficients cannot carry between fields because every monomial uses at most $w$ generators, and the base of each field is greater than the total number of such multisets. At the four larger widths the measured losses agree with the reduced series. See [the complete records and commands](README.md#reproduction).
