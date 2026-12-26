# Using a cubic pair for the replacements

Keep [the notation of the comparison](Proof.md#2-reduction-to-a-linear-form-and-higher-forms). On the target (2) write $e$ for the commuting linear empty form, $\theta$ for the exterior pure initial singles and $q$ for the commuting cubic pairs on the initial rows. At the first equality use just $yZ$ for $q$. Write $\mathcal P$ for the retained polynomial algebra. Its generators are $e,q$ at that equality and all even pure initial sectors in the interior.

## 1. The leading component

Use the [leading module](../paired-sites/Slice.md#1-the-leading-space) with the core type left free and no auxiliary. The order is the number of factors from $\theta$. In the interior choose order zero or one. At the first equality use the recorded order $u$ of the free source residual. The row additions are from $U$ to later indices, also from $y$ to $Z$ at the first equality when $l\ge2$. For $l=1$ keep the two-row highest type on the residual instead. We keep the later highest types throughout.

In the solutions of order at least $u$ take the image $I$ at exact order $u$. Use the subspace of those $v\in I$ for which $\mathcal P v\subset I$. By the ambient monomial basis it is torsion-free over $\mathcal P$, and the solution and order conditions give equivariant lifts in every finite degree. We construct $N$ members independent over the field of $\mathcal P$ in a common homogeneous subrepresentation of combined degree $o(a)$.

## 2. Normalizing before using deficits

First use the core contractions $B$ to set $f$ single coordinates to zero per row of $U,V$, using the same columns in every row. These pivots involve no deficit letter. Translation has rank $f$ by multiplication of a linear form by $e\ne0$. The parameters are linear in that row's exterior singles over rational functions of $e$. The remaining row changes preserve these zero coordinates. In particular this first normalization commutes with row changes. The other operators $A,C$ involving deficits leave the chosen pivots fixed.

Use the resulting pure coordinates for the row additions.

* In the interior set $k$ mixed pair positions per later row to zero, using two alternating forms with jointly injective contractions as in [the even interior argument](../fixed-window/Even.md#1-the-interior). This only requires an open rank condition on the cubic coordinates.
* At the first equality use [the original row operations](../paired-sites/Slice.md#3-the-row-equations). At $l\ge2$ make an $l$-column pivot of $q$ the identity by a change of $Z$ frame. Kill $l$ positions of the pairs on $Z$ by the additions from $y$. Then kill $l+1$ mixed pair positions per later index by additions from $U$. At $l=1$ kill the same column in both mixed pairs, retaining the entire two-row group. In particular the row degree difference is unchanged by clearing the $q$ determinant. Under rescaling $y$ by $c$, the normalized $Z$ rows at $l\ge2$ scale by $c^{-1}$.

Denote one chosen pure pair of initial rows by $ij$. In the two-matrix construction take $y$ and the first $Z$ row, in the normalized frame when $l\ge2$. Require the associated cubic to have independent first derivatives. For unconstrained pairs this is a nonempty open condition, as shown by the sum of the pure cubes, hence it can be imposed simultaneously with the preceding nonempty open rank conditions. For the normalized frame choose all pure cubes among the support of the first row and only one of them in the pivot columns. Indeed one may take the first pivot to be a pure cube and the remaining $l-1$ pivots mixed monomials, since $l\le\binom f2$ and $\binom{f+2}3-f\ge\binom f2-1$. Complete the first cubic to the given identity pivot. For $l=1$ the pair is acted on by the determinant of the two-row group.

## 3. The simultaneous system

The remaining equations are the even replacements $A$ from $W$ to the core and odd contractions $C$ between $W$ and each row. An order of normalization with $B$ first is valid since $[B,A]$ is central in the contraction and replacement algebra, in the span of $C$. Row changes preserve these operator spaces. All pivots above are unchanged by $A,C$ since they have no deficit letters.

For each $w$ in $W$ use the following additional pivots.

1. Choose $f$ coordinates with row pair $ij$, one $w$ and two core letters. Translation under $A$ evaluates the chosen cubic on a core direction times a quadratic monomial. This is the first derivative matrix up to nonzero normalization factors. Translation under $C$ uses pure initial singles.
2. Choose one coordinate per row with one $w$ and one core letter, using a nonzero entry of $e$. Translation under $C$ is diagonal with this nonzero entry up to sign. Translation under $A$ uses pure singles on that row.

All these coordinates contain just one deficit letter. Their shifts are linear in the parameters, and $A,C$ supercommute. Solve the second system for the $C$ parameters first and insert it in the first. The first system's square matrix is the invertible cubic minor plus terms quadratic in the pure initial singles. Indeed only the two rows $i,j$ feed back into that system. Its inverse is a finite geometric expansion about the invertible minor since the initial singles are exterior variables in fixed dimension. In particular there is a bound on denominator costs independent of the number of later rows. Solve for the remaining $C$ parameters by the second system. At $l=1$ these zero conditions are equivariant under the two-row group by the determinant and full row choices. At $l\ge2$ they are preserved under the $y,Z$ rescaling in Section 2.

As in [ordered normalization](../paired-sites/Slice.md#2-the-contraction-and-replacement-equations), these substitutions on all sites return the unique normalized coordinates, with the frame change included where specified. Applying another generating operation before normalizing yields the same result by uniqueness. This works with independent odd parameters, hence gives the odd kernel equations too. The only additional terms on commuting replacements past core contractions are among the imposed deficit contractions. All choices are the same on copies of later indices, retaining their group actions. After normalization all unselected coordinates on the locus are free, using the normalized basis for the $Z$ indices when applicable.

## 4. Room and polynomial lifts

In addition to the old residual coordinates, the required room for the new pivots is as follows.

| Type | Loss | Available difference |
| --- | --- | --- |
| Pure singles | $f$ per row | $\binom{f+1}2-(f-1)\ge f$ |
| Pure pairs on $Z$ at $l\ge2$ | $l$ total | $\binom l2\nabla_2\ge l$ |
| One initial and one later row | $k$ per later row | $k\nabla_2\ge k$ |
| Pair $ij$ and one deficit | $f$ per deficit | $\binom{f+1}2-(f-1)\ge f$ |
| One row and one deficit | one per row and deficit | $f-1\ge1$ |

At $l=1$ use the chosen pair as a determinant and the one-row copies as full two-row spaces. At untouched types multiply within the core monomial by one fixed letter. In the interior the optional additional initial single is free since $\binom{f+1}2>f$. These injections preserve the initial letter counts on the normalized locus and the later actions.

Substitute the normalized coordinates and clear denominators in reverse order. In the last system the ordinary denominators are powers of the selected entry of $e$ and the derivative minor of the selected pure pair. The latter uses an initial pair fixed by the additions, in the chosen frame. At $l\ge2$ its normalized entries are invariant under changes of the original $Z$ frame and under rescaling $y$. Clearing this minor can be done before clearing the original frame determinant. At $l=1$ it transforms by a determinant power. Then clear the row and frame denominators, and finally the $B$ minor in $e$. All factors at each stage are invariant under the equations already solved, using the preceding normalized coordinates. The resulting expressions are polynomial solutions.

The cost is $O(M+1)$ for residual cost $M=o(a)$ in sites and letters. Indeed the inverse expansion in Section 3 has bounded length even for arbitrarily many later indices. Each parameter is obtained on coordinates with at most three noncore letters by a bounded number of systems with the same denominators. A row substitution costs bounded powers per letter. Each remaining operator lowers the number of noncore letters. The scalar gradings are preserved by uniqueness up to the frame change and the common clearing factors. At $l\ge2$ each normalized $Z$ letter removes one unit of $y$ weight and has zero original $Z$ degree before the determinant clearing. The difference of degrees is therefore the one used in [the main proof](Proof.md#3-exact-labels). In the interior all ordinary clearing factors have even initial degree and the extra exterior single chooses its parity.

Products of initial exterior singles remain in the specified power of $(\theta)$, since their first normalization is linear in them and no additions from later rows to earlier ones are used. At the chosen commuting coordinates extract exact order $u$ on the free normalized locus with all the selected pivots zero and the frame already the identity when requested. All substitutions are identities there. The coefficient map recovers the embedded free residual multiplied by a common nonzero scalar and, in the interior at order one, the chosen extra single. This gives independence over the polynomial field by a nonzero coefficient minor.

Finally allow any polynomial multiplier in the retained initial sectors after the $B$ normalization. These sectors are fixed by the imposed additions and the deficit operations. On undoing $B$, every correction to a pure initial entry contains at least one initial exterior single. In any product only boundedly many factors can supply such terms since there are finitely many such singles. Reserve the corresponding bounded extra power of the $B$ minor in advance. On projecting to order $u$ the multiplier now acts by ordinary multiplication, proving membership in the leading module and the claimed lift. $\square$
