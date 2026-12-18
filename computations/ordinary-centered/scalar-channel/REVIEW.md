# Review of the scalar projection argument

Reviewed 17 December 2026. This was an internal proof review and computational replay. The paper remains a research draft. There was no independent referee or Lean check of this argument.

## What changed during review

* The earlier reduction for a small third row invoked a separate distributed shear estimate. Appendix A now gives a proof under the stated bounds. In (A1) a common prefix in a multiplier leaves its remaining parts visible beyond the support of the input scalar exponents. This supplies many independent copies.
* Moving the cutoff from $a/2$ to $a/8$ changes the drop used in the induction on rows. The revised choice is $4m_k/G$. The first sufficient condition is unchanged, since $(a/8)(4/G)^{K-1}\ge a/(2G^{K-1})$ for $K\ge2$. The proof uses the larger determinant cost in (5), the smaller margin in (13) and a revised lower bound in (14).
* The argument now distinguishes an injective projection from the subsequent choice of a single irreducible type. The projection in (9) retains the whole input in a sum of types. Only a dimension estimate is claimed for an individual type in (11).

## Proof checks and points for further scrutiny

1. In (4), projecting away large last-site degrees retains invariance under permutations of the other sites. Interlacing labels on that side occur with one copy in branching. Their sum can exceed the actual cap loss. At $(5,6)$ with $\lambda=(14,8,6,2)$ the bound is $-2$ and the actual difference is $16$.
2. The polynomial separator in Section 4 uses distinct diagonal entries of a real orthogonal projector. Its quadratic factors are extended as polynomials in minors. The degree is $2\binom{k+1}{2}=k(k+1)$. In the recovery step each corrected minor has a single pivot denominator. Even powers and symmetry preserve the top coefficient after summing the ordered blocks.
3. The choice of a particular set of sites in Section 5 uses symmetry after fixing their counts. Extracted coefficients keep a support restriction on active scalar types. Passing to the entire highest space costs the number of types and their dimensions. The extracted coefficients themselves need not be highest vectors.
4. In (8) the complementary residues keep the mean of the new exponent independent of the old remainder. Transfers involving the modified old index leave the support by parity. In (10) the components orthogonal to the one-site image at different sites are orthogonal in the full labeled tensor product. The resulting estimate applies to all linear combinations. The tests check the compression and tensor identity on finite families. They do not compute the full isotypic projection for large parameters.
5. In Sections 8–9 the chosen degree set is avoided by entire scalar submodules. This is needed for the ordered sites to survive symmetrization. The cost of adding $\theta$ is bounded by its size $P$. Only the first-row increase $2r$ is cancelled in (14).
6. In (A3) the positive sites carry binary chains, while the zero-exponent sites carry translation modulo constants and linear terms. The four reserve sites ensure a surjection onto the preceding weight at every stage. In (A4) elimination on a centered locus preserves occupation of the unchanged sites. The final comparison uses both (4) and (A5).

## Interpretation of the computations

For $\lambda=(26,8,8,6,4,2,2)$ at $(7,8)$ the ordinary coefficients are $66$ and $1211$. The independent centered calculation gives $D=1363$, $Z=218$. Thus (4) is sharp there. These small examples test the identities and bounds used in the proof. They are far below the thresholds of the uniform result. The finite checks alone cannot establish the claims over all parameters.
