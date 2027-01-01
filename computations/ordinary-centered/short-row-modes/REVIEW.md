# Internal review

1 January 2027. Separate model reviewers checked the component arguments, followed by cross-checks on the assembled proof. Independent human mathematical review and formal verification are pending.

## Main reduction and scope

* The comparison is on ordinary Schur coefficients. Determinant twisting and duality at the two site ranks exchange the positive and negative alphabets. Even $c$ is what permits symmetric algebras and multiplication by arbitrary nonzero factors.
* The growth of $k$ for small $M$ uses the estimate at each fixed distance from the bottom. In the opposite case the single distance 499 gives the 500 positions in the large excess argument. The gap and fixed-distance inputs are earlier project drafts. Their proofs are outside this review.
* On a block the endpoint part and the first part differ by a factor at most two. The first-row residue need not preserve order before sorting. Decreasing rearrangement keeps the perturbation within the same absolute bound. Pure powers can have large multiplicities because the one-unit root moves never join two distinct pure powers at degree at least two.

## Few monomials

* The weighted interval argument allows coincident parts and the endpoint $s=d$. Integrating the upper count for short parts bounds their sum at the chosen cut. The second cut gives enough leading letters for all pivots.
* The first operation is column elimination on the ground point. The next translation matrix is a rank-one perturbation of a scalar matrix. The last translation preserves the earlier mixed zeros because the negative pivots have been eliminated. The ordered orbit representative is unique.
* The determinant bound is obtained before inserting the earlier rational substitutions. Each alternating column costs at most one determinant by complementary minors. The two remaining denominators use only leading letters. A common multiple clears all polynomials of the chosen homogeneous degree.
* The intermediate group span is taken in the free variables before normalization. Linear independence over the entire ground field then follows from the unrestricted fibers. This order avoids assuming that an arbitrary isotypic projection preserves independence over that field. The leading group span is taken only after the injective product has supplied an ordinary dimension bound.
* The mode count includes the removed pivots in both rank ranges. Omitting the last intermediate letters controls rows next to the cut, while the weighted gap pays for the others. The sorted skew row lengths give a Littlewood–Richardson constituent even with equal parts. The last correction uses just the leading ground algebra. The ratio of ground counts tends to at least four in the sense of a lower limit.

## Many monomials and the short vector

* The Young basis argument forces a desired next cell and then selects a whole factor. Nested isotypic projections commute, so the enlarged projection is nonzero on the original vector with its required permutations. The row deficits of size one can be eliminated in at most $H^2$ such steps.
* The Pfaffian construction uses a bordered matrix in odd size. Complementary minors give polynomiality, and diagonal specialization gives nonvanishing. The mode surplus, splitting of large degrees, and clearing of the three equation families give the short vector with polynomial cost.
* The two uses of this vector have different cuts. In the second one the larger trace parameter still permits the prefix correction. Sampled deletions discard entire types. The new coordinate distinguishes the two moves and unchanged copies. Subtracting the recorded fillers before decoding handles collisions.

## Large excess

* In the auxiliary-site argument the old threshold on the deficit alphabet is $D+d$. The cutoff in the other alphabet is then $D$. The two horizontal strips have the required sizes.
* Pure fillers leave enough room in each active row. The permutation used to sort the row sums is tracked before redistributing the residual degrees. The new site degrees are mutually distinct and separated from the earlier degrees. Prefix multiplication preserves all later and negative highest conditions.
* For $2\le d<17$, $L\ge10a$ leaves enough excess to fill the additional ground sites. The unused sizes then go directly to the two final partitions.

## Fixed exponent

Two further internal checks traced the fixed powers through both branches. The large excess threshold uses $2\cdot10^{-20}<10^{-19}$. The larger of the costs in the short-vector construction has exponent at most $10^{-14}+82\cdot10^{-20}$ up to a fixed factor. The second ground estimate has $\gamma_h\ge a^{99\zeta}$ against $R^{200}=a^{20\zeta}$. The small-mode branch uses $\varepsilon\le0.0002$ in the interval covering, the leading cut, and the intermediate row allocation. The bound on the latter only needs a factor below one half. No numerical onset follows.

## Reproduction

Finite tests include 3,024 recovered coordinates with a second test after scaling, 1,032 alternating minor comparisons, 20,394 mode comparisons, 4,428 completed-list inversions including 593 filler overlaps, 336 direct corrections below degree 17, and the two independent coefficient calculations described in the [README](README.md). The tests check algebraic identities and sample constructions. The unrestricted conjecture remains open here.
