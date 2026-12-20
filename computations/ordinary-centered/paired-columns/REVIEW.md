# Internal review of the paired-column manuscript

[Paper](output/pdf/Paired-columns.pdf) · [Manuscript](Comparison.md) · [Guide](README.md)

This review was made during the same AI-assisted authoring process on 20 December 2026. It is an internal check. The general arguments, the analytic estimates and the earlier research dependencies await independent mathematical review. There is no Lean verification of these statements.

## Dependencies and scope

* The [full-column theorem](../disjoint-transfer/Surplus.md) supplies $\lambda_a\ge13q$ with $q=b-a$. This uses its Theorem 2 only. Its asymptotic corollary is unnecessary.
* For fixed gap, the [bounded-exception theorem](../reverse-growth/Theorem.md) applies to a common length $b+1$ or $b+2$ in Section 9. The required case is the one above $b$ in that draft. Its proof is not repeated here.
* [Interpolation, Theorem A](../slot-interpolation/main.tex) applies at $N_b=\sum_i\min(\lambda_i,b)$. We used $N_b\ge a(b-2)$ after restricting to source length at most $a$, and $a q\ge b\min(a,q)/2$. This gives (36). The earlier [review of interpolation](../slot-interpolation/Review.md) discusses the support and dimension estimates. This paper checks the use of the implication and does not certify its proof.
* At odd width Section 14 uses the [mixed formula](../mixed-center/Mixed.md) after reversing the two site weights and the [harmonic character argument](../harmonic-products/Algebra.md#1-harmonic-realization). The letters counted for the dimension restriction are the strictly nonzero deviations from the even reference width. The contractions are derivations on the algebra of brackets, with the indicated second derivative inside one bracket. Applying a second derivative to the whole polynomial would change the kernel.
* The [earlier balanced-form calculation](../reverse-growth/Balanced.md) motivates Section 3. The fixed-height rectangles in Sections 3 and 9 use the [discriminant argument](../harmonic-products/Algebra.md#4-a-multiplier-at-any-fixed-dge2). At growing heights Section 12 gives the complementary-subset construction explicitly. The separate multiplicity result in Theorem 2 uses neither interpolation nor the full-column and bounded-exception comparisons.

## Points to check in the proofs

1. Complementation carries the sign of the **width**, so the odd case has an exterior outer power. In Section 14 the second twist is at the even width $b+1$. The degree difference then equals $q+1$ and the negative labels form a column. Equations (33) and (34) have different roles. The first gives multiplicity at most one, the second controls the number of auxiliary letters.
2. The proof of Lemma 5 needs a balanced subspace in every dimension. A sum of individual monomials need not have this property. Whole cyclic orbits have constant total weight. The Fourier vectors on pure powers can be used individually because $m\ge2$. The stabilizer of the Plücker line can have positive dimension. The integration takes place on its quotient after killing the finite phase.
3. Equation (9) is an injection for the core group by multiplication in an auxiliary polynomial algebra. It uses highest spaces for the row group. Only the remaining factor is changed by the moving basis. Applying the basis to the fixed rectangular multiplier as well would incur an uncontrolled cost.
4. Before clearing denominators the coefficient independence is over the fraction field of the ground ring. The first-layer projection and the triangular higher layers give a free polynomial algebra. The $W$-type is formed before applying (13). Independence includes every vector in each possible linear core factor and persists across distinct Cauchy summands. This permits the full tensor multiplication in Section 7.
5. The two terms in the maximum of (16) charge disjoint boxes of $\beta$. The Cartan component for the dual of the remaining symmetric power subtracts from the **last** part. Its size is divisible by $D$ because the original and constructed polynomials both count complete brackets. At $p=2$, the ground degree and the second part are close to $n/2$, allowing the direct binary calculation.
6. In Lemma 8 the infinitesimal bound alone does not exclude a finite stabilizer. The perturbation has distinct coefficients on the normal monomials. A near maximum of the matrix coefficient forces closeness first to a monomial matrix, then to a scalar by normal projection. The perturbation exponent $M$ is fixed before the degree exponent $A$. The volume bound involves $2r^2$ real coordinates in the matrix space. The tensor slot count bounds the action near the identity even when the dimension of the coefficient module is much larger. The estimates around (25)–(29) are a priority for outside review.
7. Corollary 9 uses a common rectangular width $DL$ for every height below $r$. On removing those columns the remaining degree is still integral, the residue size is bounded by $r^2 DL$, and the original last part is retained. No common multiple over a growing set of unrelated widths is needed.
8. In Section 13, at a dominant height of one the order of the remaining core and tail can fail after removal of groups. Equation (32) requires the explicit restoration step. At a dominant larger height the restored rectangle has two or more rows of unbounded length and supplies the inequality directly. The estimate in the large-tail alternative uses $T_0=p^{10}$ and $L>B+40$ in that order.
9. Section 14 applies evaluation surjectivity to the **whole** coefficient space tensored with the dual of the small prescribed weight. It would be insufficient to get a nonzero tensor before projection without controlling its value at the balanced form. There is one denominator per layer factor, and the extra $l$ in (35) is essential.

## Exact and modular tests

| Program and log | Coverage |
|---|---|
| [Coefficient extraction](coefficients.py) · [log](coefficients.txt) | 62 source and 34 target complement comparisons, five mixed odd targets, the small table in Section 15 and paired targets below any asserted onset |
| [Balanced planes](planes.py) · [log](planes.txt) | 24,258 dimensions checked by integer diagonal traces, normal supports in four dimensions of the core parameter and 1,700 Weyl product inequalities |
| [Shears](shears.py) · [log](shears.txt) | Simultaneous shifts, ranks and parameter degrees in core dimensions 2, 3 and 5 modulo 1,000,003 |
| [Binary counts](binary.py) · [log](binary.txt) | 30,300 differences from geometric series and 465 evaluations of (33) |
| [Column assembly](assembly.py) · [log](assembly.txt) | 1,560 rescaled trials, 16 large-integer tests and four instances needing order repair |
| [Mixed projections](mixed_layers.py) · [log](mixed_layers.txt) | Both right inverse identities modulo 1,000,003 and 95,886 central and core degree checks |

For example the weight $(4,4,2,2)$ is absent in four cubic brackets. The tall-pair construction cannot simply be used at all heights. In the assembly script the model exponent 100 tests the arithmetic with large integers. It is not a value claimed for $B$. The finite tests do not check the quantitative integral estimates, determine a numerical onset or prove the unrestricted conjecture.
