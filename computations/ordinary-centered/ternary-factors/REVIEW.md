# Internal review

These notes were developed and checked with OpenAI Codex. The checks include separate argument passes in the same system. Independent mathematical review and formal verification remain pending.

## External inputs

We checked the degree and order conventions against [Peng, Theorem 1.2](https://hexagonmath.org/pdf/2612.00293v2#page=1). Its surjectivity gives injectivity of the transposed canonical map used here. For $n\ge4$ we apply it at order at most $n+2$, so the stated threshold is sufficient. The [end of the proof](https://hexagonmath.org/pdf/2612.00293v2#page=10) also records the small orders, including the seed at $(4,4)$ and propagation. The present checks do not verify that preprint or its formalization. We reviewed the plane specialization and derivative argument of [Liu, Proposition 6.2](https://hexagonmath.org/pdf/2612.05491v1#page=19). The adaptation for a residual form is proved here.

## Three letters

* The divided determinant in (3) is primitive in the derivative variable. The three marks in (4) have equal determinants in cyclic order when their sum is zero. Restoring equal degrees by the binary bracket is necessary before rescaling to general triples in the plane.
* The transfers in Section 2 operate on the fixed plane with three independent **variables** there. The two powers are injective up to their respective initial degree differences. The distinct determinant divisors involve different third marks.
* In Section 3 the order of the diagonal term is common to all pairs by symmetry. The mixed terms of degrees $L,L+1$ suffice for first-order vanishing. The direction in the interpolation stays fixed, while the plane used for (5) can change with the third mark.
* In the polarization step only the still-repeated arguments use the new common product. Each step makes one more argument arbitrary. In the derivative induction, (7) is differentiated in the cofactor, so both occurrences of a retained linear factor undergo the same change. The three-space can be chosen after fixing the two omitted factors and the pure-power direction.

## Additional rows

* In [the first extension](Several.md) the equality case requires the parity of the whole displayed determinant product. This is the only place where the order chosen at an even square needs a separate argument. At an odd square the statement leaves one more copy of the unmarked form.
* In [the profile argument](Cap.md) the outside coefficients may be taken before differentiating inside the selected set of slots. A competing contribution would strictly decrease the minimizing profile cost. The weight bound is applied to a highest vector in the orbit span, which preserves transverse degree. The two integrations use the exact piecewise affine derivative away from finitely many breaks.
* In [the second extension](Many.md), the number of slots of the selected transverse monomial is counted before polarization. The degree of the final repeated form is $b-k_0$. Carrying this subtraction through the final label count and threshold is essential.
* The finite checks use modular ranks for the polynomial tests and exact integer or rational arithmetic for the inequalities. The schedules test 2,716 and 3,040 choices respectively. In the direct evaluation test a full column rank modulo the prime gives a nonzero minor over the integers. A modular computation is not used to justify vanishing of a characteristic-zero determinant.
