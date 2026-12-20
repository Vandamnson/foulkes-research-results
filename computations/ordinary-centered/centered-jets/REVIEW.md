# Internal review of the centered-frame argument

This is an author check, with reproducible calculations. It is separate from independent mathematical review and formal verification, both pending. The proof uses no computed ranks as hypotheses.

## Change of variables

* Signed cofactors all coincide on centered tuples. A relabeling contributes its sign to each cofactor and a letter transformation contributes its determinant. Taking the numerator degree minus the total denominator degree gives the exponent $e$ for both twists.
* Divisibility by each denominator factor follows using a possibly different expression for the same centered polynomial in each ideal. Pairwise coprimality in the independent polynomial ring then permits division by the product. The product-ideal equality in high degrees also follows from the earlier linear-ideal theorem cited in [Section 2](Jets.md#2-recovering-a-polynomial-from-its-centered-restriction).
* For positive $e$, omitting the power of the maximal-minor ideal in the codomain would give an incorrect surjectivity statement. For negative $e$, an entry $m_i+e<0$ forces the entire source to vanish. The inverse uses the same formula with opposite powers of $\Delta$ in these two regimes.
* A transfer differentiates the cofactor omitting its receiver with a minus sign. The reciprocal denominator introduces the positive scalar $m_j$. Positive excess at a zero donor requires care. Formula (5) is stated for $m_i\ge1$. The action on empty donors is extended by zero only in the exact degree $e=0$.
* [The frame checks](frames.txt) compare the nullity of normal Taylor equations with interlacing and the Weyl dimension formula for 21 order and degree choices. A second test checks all six ordered transfers on three sites at each of three excesses by polynomial substitution.

## Symmetry and order

* For the restriction down to $a+1$ sites, the number of sites changes while the original slot degree $b$ stays fixed. At that last restriction the omitted site is the only possible contributor below order $b$. At order $b$ the input determinant power can be symmetric only for even $b$, when all terms have the same sign.
* The model in (2) uses a distinct site for each input argument. It counts differentiations after putting the operator into a sum of polynomial coefficients times derivatives. Allowing free arbitrary substitutions before differentiation would change the lower-bound question.
* The one-row test is necessary because the equivariant map must carry the unique highest line to a nonzero multiple of the corresponding line. The differential bounds give no obstruction for a comparison proof that never constructs an operator of the specified order.
* In the grouping proof the integrality of the donor counts is essential to the chord inequality. An exceptional group keeps the linear part of that inequality, which cancels after summing. [The arithmetic checks](witness.txt) use a direct minimum over group allocations and a rational upper approximation to the asymptotic constant on the tested range.

## Sharpness and its limit

* In the triple lemma the middle coefficients are constrained only up to symmetry. If both boundary coefficients were zero, two relatively prime powers of total degree $2a+2$ would divide a derivative of degree $2a$. Translating back from the last variable equal to zero cannot increase either of the first two exponents. These observations prove the nonzero pairing and the support condition. [The triple calculation](witness.py) constructs the coefficient vector exactly and checks translation, permutation symmetry and all omission patterns through $a=16$.
* [Direct restriction](restriction.py) eliminates a scalar site in monomial symmetric sums for $2\le a\le5$. Adding the balanced column raises the rank for profiles of distance at most $a-2$. At distance $a-1$ the indicated column is exactly $-b$ times the balanced one. Symmetrizing first is valid because the desired column is invariant.
* On the two-coordinate path the averaged coefficient in (11) at order $a-1$ is $-4(1-a)^a/b^2$. The product-rule calculation [reproduces this value](restriction.txt) for $3\le a\le8$. It rules out that extension of (11). It leaves open the minimum order of a map on the whole source.

The principal unresolved issue is the construction of a simultaneous injection with the correct order of vanishing at every site. Neither the injectivity before imposing these orders nor a representation-by-representation spanning statement resolves the comparison.
