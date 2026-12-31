# Internal review

31 December 2026. These are research proposals, reviewed in multiple passes by OpenAI Codex agents. External mathematical review and formal verification remain open. The arguments depend on the cited earlier drafts and standard results, with no claim that all earlier work has been independently verified here.

## Scope of the proof review

* The main comparison uses the earlier growing-excess theorem up to $N=a^{1.041}$. For larger $N$ the review checked the overlap at $2^{40000}$, the comparison with the preceding target rank, the one-zero version of the column covering argument and the small-spread reduction. The height criterion for restriction is used with $b-1$ centered sites. A projection to $a$ sites alone would give a different dimension inequality.
* For the direct transfers we checked the choice of target cap $a$ on both $b$ and $b-1$ sites. The largest old degree $v$ removed in Case C can be strictly below $b$. It must be fixed in each group and used in both degree formulas. The count of possible very high degrees by $2d/a$ keeps the group bound valid even when the low cutoff is small. A second pass checked the small-occupancy replacement from the linear second-row argument.
* For the all-height extension we checked that the Case A map preserves the actual translation kernel. An initial calculation of the projection omitted factors $\binom{R-l}y$. The corrected proof in Angles §3 uses the strictly positive inner product with the highest vector and was reviewed again. The loss estimate is in the factorial norm. Both the ordinary and harmonic small-region comparisons were checked for compatibility with this change. The additional prefix argument and the combined proof received a further review.
* For the quantitative comparison we checked that the source projection permits the restriction to at least one minimum site. In the short marker case the pair separation is postponed to the quotient branch so that the original grouping remains available on the image branch. The audit covered the exterior regrouping, the character twist in complementary degrees, the short-row and donor bounds, the recorded parameters and the weighted count. A second review checked the average over ordered compositions including the correction factors at finite $a$.

The statement at consecutive legal orders alone gives no initial sign if the diagonal label is illegal. The extra quantitative estimate compares increments and is unnecessary for the main monotonicity theorem.

## Computational checks

* The endpoint test uses rational bounds on $\log 2$ for the long-row reductions and the overlap of the exponents.
* Direct monomial enumeration and the Weyl alternant checked 8,413 legal labels with $2\le a\le9$, $a<b\le\min(a+4,11)$, $q\ge b$, and length through three or four as specified in the script. The preceding value is zero by convention on 2,384 labels. In 3,237 examples $\Delta T<S$, so replacing $\Delta S$ by $S$ would change the test.
* For selected smaller ranks, direct highest-vector and derivative equations reproduced 143 minimum-site source increments and 77 capped target increments, in both permutation characters. The rank routine skips matrices above 500 input columns. The transcripts give the exact skip counts. The one-zero check separately tested the necessary dimension comparisons for 1,301 tails, 526 at equality in the height condition.
* The transfer tables, shifts and inverse counts were tested on 10,800 scaled assignments. Binary tests checked 15,503 maximal components, 3,028 norm comparisons and 864 endpoint cases. A separate rank test used 72 two-candidate configurations with summed dimension 172.
* Exterior pair multiplication was injective in 330 small tests within its bound, with rank loss in 84 tests one step beyond. The complementary character test used 1,016 examples, including 364 where omitting the twist changed the value.
* The weighted count tests used 245,140 ordered compositions, 119,549 profile and order pairs, and 78,437 incoming inequalities. They also checked the alternating-sum bound through gap 99.

The checks use small or scaled parameters and can detect algebraic and bookkeeping errors. The general inequalities require the proofs.
