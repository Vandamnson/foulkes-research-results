# Internal review of the fixed-rank argument

One Codex worker developed the matching proof, and another worked on the extension to arbitrary shared labels. They reviewed each other's arguments. The authoring session combined them, checked the interface and supplied further tests. These are internal reviews. The proof is a research draft and awaits independent mathematical review and formal verification.

## Main points checked

- Each equation on the infinite product involves finitely many entries. Polarizing equations after independent list substitutions recovers the stable closed set from the ordinary column ideal. Increasing substitutions of columns act by finite permutations on each fixed polynomial.
- The argument needs a fixed strict decrease in Section 9. The generic single-column Hilbert function is preserved on one open set by a finite Gröbner basis calculation. The enlarged rank comparisons reduce to fixed old data by the block decomposition and the exactness test. Varying charts and powers at different points of the open is allowed. A different closed exceptional set at each gap would not suffice.
- The componentwise frequency argument can discard lower-degree slots when improving the frequency at the top cutoff. The row capacities bound the new total frequency at that degree by $r/D_0$. The direct sums used to encode all basis choices have fixed dimension in that argument.
- The Haar estimate needs uniformity over balanced unit tuples. The approximation argument allows finitely many exponents. The stabilizer phase is controlled in the fixed blocks of dimension at most $2r$. The Taylor error after powering is $O(g^{-13j-7})$ and the absolute tail is exponentially smaller than the guaranteed volume near identity.
- The local pivot argument clears a power of the same fixed polynomial by induction on vanishing order. It does not assume equality of ordinary and symbolic powers.
- The condition on $\ell\partial_v$ alone is insufficient to recognize splitting. The exactness test in each generator degree and the separate rank test with the normalization row are both used. The multiplication-matrix gcd convention admits a polynomial that vanishes identically.
- A first-order correction controls wrong receivers, including pure probe hits with half weight. At the prescribed receivers the physical tuple is stationary under all squarefree perturbations. The product carrying $f$ uses the same arguments in every subset factor before polarization. The individual old degree bound for its nonvanishing choice is $D+r$.
- The base of (7) requires $2q$ untouched copies of $B$, accounting for other components as well as fresh determinants. Equation (10) retains these copies separately at each list weight. A full center leaves residual edges whose intersections with the core are all proper. The cofactor allowance is independent of the number of $H$ copies.
- At the endpoint the unused positions and the centers are common donors. The staircase has $B+g-1$ occupied slots, including its $g$ designated receivers. The repeated cofactor with omitted set $C$ still separates all internal donors.
- The injectivity claim is for $g\ge3$. The two smaller gaps invoke the older ordinary result and are subject to review of its dependencies.

## Checks

| Script | Recorded scope |
|---|---|
| splitting | 368 monomial quotient tests through rank four, including up to four extra square-zero variables |
| roots | 525 filters with simple and repeated roots, including zero residual polynomials |
| occupancy | 331 exact occupancy distributions in 80 balanced tuples and 1,000 exponent checks |
| lifts | 19,112 direct integer determinant signs, including 19,067 nonzero examples |
| charts | 3,600 identities for rank-one pivot charts in matrix sizes 3 through 11 |
| families | 66,752 simple uniform hypergraphs, testing both the spectator and distinct-edge bounds |
| counts | 840 zero-petal schedules and 11,760 positive-petal recurrences |

The [reproduction instructions](README.md) cover these concrete checks. They do not provide an effective threshold, prove termination by computation or certify the asymptotic Haar argument. Particularly important items for external review are uniformity in Sections 3, 5 and 9 and the passage from componentwise tests to the simultaneous ideals in Section 10.

## Clarification of equation (6), 1 January 2027

A fresh review found an ambiguity in §7. The tensor variables in (6) must be indexed by **positions** of $f$. For example, $f(v_1,v_2)=\det(v_1,v_2)$ has the same degree in both variables and vanishes if they are identified. With separate tensors the test for each subset is a nonzero polynomial on a common product of spaces. Each position is shared across the subset factors and then polarized, as required for the physical subset to give a disjoint copy of $f$. The degree counts already count all positions. This clarification changes no exponent or stated threshold.
