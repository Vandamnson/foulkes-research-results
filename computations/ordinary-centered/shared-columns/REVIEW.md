# Internal review

27 December 2026. This is a self-review of [the comparison](Proof.md) and [the group lemma](Exchange.md). Independent mathematical review and formal verification are pending.

## Source formula

At $D=0$ the list is forced. Removing the full determinant on the labelled positive sites leaves the multilinear weight of the Schur module indexed by the extra boxes. Inserting the determinant twists both permutation actions by sign, transposing the label on the first set and producing an exterior power on the second. The finite realization uses distinct $y_i$ in the low columns. Their corrections are scalar multiples of columns in the same $r$-dimensional span. The [source test](sources.txt) compares this formula to mixed characters, including widths with no spare positions. It uses one direct plethysm check. The maximal first-degree tests there take $p=g$, a variant of the example in Section 5.

## Polarization and the equations

1. The denominator is cleared with common $F$ before polarization. In particular the low columns in different symmetric groups use different $f_i$ but the same $V_x$. Every pair of derivatives against unmarked extra letters gives proportional columns because those slots use one common $f$. Polarizing that common form after the cancellation preserves the identity.
2. The second line of (4) has a correction involving $[fy]$. The contraction against $y$ does not differentiate this term, since its bracket has no negative letter. The first-line and last-line corrections have no unmarked letter. The order-one insertion for this family of equations uses ground factors with no marked letters, so the inserted bracket still dies after possible core contraction.
3. A dual coefficient module for $K$ has been used with at least $\dim K$ sites. Its starting vector is a ground invariant for $H$, preserving every raising from a marked letter to $H$. The final dummy shear only uses unmarked and first-column positions. The order in which these equations are imposed matters.
4. At $d=2$ a power of a single linear functional cannot supply the standalone invariant required by the unmarked slots. The joint polynomial in a linear functional and a cubic uses the determinant of a polar quadratic. The [column tests](columns.txt) include the exponent under binary changes.
5. Exchanges among marked positions cannot be counted by a product of scalars for separate groups. The polarization on the shared argument has multinomial coefficients. The [exchange check](exchange.txt) compares the count of the exchanged assignments to the operator on words. The short words test the algebraic identity at sizes smaller than the groups in the lift. The larger tests check the counts and constant eigenvalue. In the proof the empty subset gives an identity term, the other summands are positive semidefinite, and permutation invariance ensures the inverse preserves every row symmetry.

## Applying the lift

The selection number in (6) is set to zero when a lower estimate for either available count is negative. An initial test asserted $m\le n-x_m$ even when the right side was negative. The test now uses the nonnegative part, consistent with the selection rule. The remaining values $x,y,B,D$ do not change when equal numbers of both types are removed. The [width check](bounds.txt) verifies the two independent site requirements at the remaining count and includes a range of strip lengths and extreme choices of the number of groups.

The sections and summands are fixed on the mixed list before adjoining any pure list. This is needed to cancel the common ground factors before applying injectivity of the pure projection. The proof never commutes that projection with multiplication by the selected output.

The bound retains a dependence on the negative length and on $D$. It does not cover arbitrary diagrams at moved mass $4b/3$, and it gives no injectivity assertion for the canonical map.
