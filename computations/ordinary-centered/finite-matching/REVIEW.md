# Internal review of the rank-two matching argument

Two Codex workers reviewed the mathematical argument developed by a third. The authoring session checked the revised construction and the numerical bounds and combined the matching result with the earlier [conditional proof](../bounded-matching/Proof.md). These are internal checks. Independent mathematical review and formal verification remain pending.

## Points examined

- The induction in Section 1 uses an ordinary polynomial ideal. Returning from it to signed complementary differentiation requires an invariant, multihomogeneous target. Averaging the multipliers and taking their multidegrees give that implication.
- In Section 3 the two-pivot Gram determinant is reduced at $(xy,y^2)$ by a perturbation in the second pivot by $x^2$. The analogous one-pivot discriminant is reduced at $x^2$. Orders of vanishing are used only at generic smooth points. Polarization gives separate occurrences for the pivot factors.
- The cubic rank difference at C' is one even on a mixed list. At C and D the extra candidate lines really are interchangeable in every clean degree. The mixed cubic used to test a chart direction needs a third index, hence the restriction $g\ge3$.
- Section 4.1 uses a single Newton correction with the spectral parameters held fixed in the partial Jacobian. The projective stationarity statement concerns the corrected tuple. First derivatives with respect to the moving equation coefficients multiply zero residuals.
- In Section 5 the cost of pure probe hits is one half. Each missing designated receiver needs a separate unit. At a full hit on a main label at least $g-1$ contractions vanish initially. The corrected physical tuple is stationary under all squarefree variations. This last fact is needed to obtain the coefficient identity at the prescribed receivers. Individual $G_\gamma$ can vanish. Only one choice needs to be nonzero on the given test.
- In Section 6.2 the projection to the subspace spanned by copies of $f$ is applied after distributing the repeated arguments and fixing their marks. The mixed cubic $xy^2$ suffices in the transition from C to C'.
- In Section 7 the internal donations end at a degree independent of the mark count, enabling cancellation of the remaining common transfers. The cofactor substitution uses a distinct fresh pair for every selected donation. Extra H copies supply these pairs by expansion. No factor is canceled in the ideal.
- In Section 8 a contraction of a cubic argument gives ordinary multiplication by a linear form on a vector power. This permits the substitutions in both families of generators. At C' the step to D needs no pure cubic input. At the final stage permutations of a nonzero multilinear invariant span the corresponding rectangular Specht module.
- Section 9 counts degrees and labels. Clearing denominators over subsets and descending symmetric polynomials avoids counting all orderings in the exponent. The short-list elimination uses at most thirty variables including the auxiliary variable.

## Deterministic checks

| Check | Scope |
|---|---|
| strata | 5,984 projective quadratic triples including zero, 12,246 distinct cubic pairs and 5,024 quadratic-cubic pairs over the field with five elements |
| pivots | 2,688 checks in changed bases through degree 25 and the first thirty transverse powers |
| directions | 376 candidate subsets, 25,680 tangent directions and 1,128 contraction images |
| newton | 55,002 first-order residual tests with moving inputs and coefficients |
| coefficients | 686,024 sign comparisons and 1,890 selections by signed cofactors |
| descent | 97,524 wrong-receiver cost inequalities, 104,364 internal degrees, 346,919 strict donations and 42,536 factorial identities |
| envelope | arithmetic on the exponents of the size bounds, seven iterations and 34,986 comparisons of scalar parameters |

See the [reproduction instructions](README.md). These tests check individual claims and arithmetic. A remaining priority for independent scrutiny is the passage from generic spectral charts to all polarized mark patterns in Sections 4–6.
