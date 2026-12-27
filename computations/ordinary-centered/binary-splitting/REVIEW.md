# Internal review of the binary restriction

Independent mathematical review and formal checking are pending. This review concerns [the proof](Proof.md).

## Sign and normalization

1. The orientation is target minus source. The weights of a site using $r$ letters of $X$ are $0,\ldots,j-r$. Increasing $j$ adds one level to each such degree and introduces the entirely transverse site. This last site is needed at the endpoint $p=a+1$ of the adjacent result.
2. In (3) the denominator cancels exactly one factor $[j+1]$ of the auxiliary character. The identity of rational functions holds for all transverse degrees. The proof of the sign uses $s+k\le s+d\le P$ and the convention for $u=0$. It does not assume positivity of every interpolating weight outside that range.
3. At fixed $d$ every marked count from 1 through $d$ has one specified copy of $X_d$. Polarization followed by multiplication gives the identity even on the all-linear component. Thus grouping these copies leaves a genuine complement. Terms with $k\ge2$ have second exponent greater than the first under the bound $d\le j+1$.
4. The index $t=d-k$ gives $q^{i-d}$ times the fraction in (7). Its constant shift is nonnegative, including when $i=d$. The degree of the whole step is $ab+N-p$, as required by the two endpoints.

## Bundle and cohomology

The quotient of Section 4 is by all multiples of the relations up to the indicated degree. Merely quotienting by the top-degree relations can change the ranks. In a local splitting the graded space of relations at $t$ is exactly $K_t$, by closure under multiplication. This gives a vector bundle and a global surjection from a constant bundle. After tensoring with $\mathcal O(-1)$ the vanishing needed is $H^1$ of the quotient. There is no requirement that the graded pieces of its filtration be acyclic. In the Euler characteristic the factor $q$ comes from the extra copy of the tautological line. Division by it is a determinant twist.

For Section 5 the system of sections has no base point since the product of binary forms is nonzero on the product of projective spaces. At Koszul order $k$ the required cohomological degree is $k-1$. When the last $u$ twists are all at most $-2$ their only possible total degree is $u$, strictly below $k-1$. The first twist is at least $-a$ even at the final Koszul order. The case $u=0$ with possibly negative $c$ uses ordinary multiplication directly.

## What was checked

The checks use exact arithmetic. The [binary calculation](strings.txt) tests 6,804 groups. [Direct enumeration](steps.txt) compares 365 entire weight polynomials from 24 pairs and tests 508 intermediate binary characters after transverse Schur extraction. The [rank calculation](brackets.txt) uses a prime modulus. A full rank minor modulo that prime is a nonzero integer minor, proving full rank over the rationals for the matrices tested. The count of numerical index tests is separate.

The [four-letter calculation](charts.txt) compares 6,436 coefficients. The code computes both plethysms directly, multiplies by an ordinary Schur expression and alternates all four letters. On the other side it alternates each block of two letters separately. This tests the effect of the cross terms and the determinant shift. Section 7 uses the full series division at zero for a single group. The two ordinary multiplicities are computed separately so that their zero difference is checked.

The finite checks support the formulas. They do not verify the abstract vector bundle argument, extend the bound on $p$ or remove the auxiliary character for individual ordinary multiplicities.
