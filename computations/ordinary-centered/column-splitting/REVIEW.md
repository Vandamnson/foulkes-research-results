# Internal review of the column splitting argument

[Paper](Splitting.md) · [Checks](README.md#reproduction)

This is a same-project review of an asymptotic argument. The paper and dependencies await independent mathematical review. The checks do not give an effective value of the constant or a proof of the unrestricted conjecture.

## What is imported

[Alternating columns](../alternating-columns/Columns.md) supplies the mixed character expansion, the alternating tensor estimate, scalar estimates, the single-letter determinant, a horizontal transfer and the final injection. Its main theorem assumes a stronger condition on $X$. The present argument reuses individual lemmas and explicitly revisits the two places where that restriction mattered.

* The large-row cutoff now uses the individual radius. A mean comparison in [Section 4](Splitting.md#4-choosing-the-row-cutoff-at-the-actual-radius) keeps the two radii comparable. Shortened hooks in a row or column have distinct lengths within that row or column, giving a telescoping bound. The horizontal destination degree exceeds every degree handled by the new splitting stages.
* The entire exclusion of tall diagrams is replaced. No estimate for a short diagram is applied to the initial scalar degree of a tall diagram. The empty rectangle supplies the integral upper bound even in terms with a changed empty count.

The unconditional second-row reduction further uses the [short third row](../moving-center/Center.md#1-statement) and [distributed shear](../distributed-shear/Comparison.md#1-the-result) estimates. These earlier drafts have not been independently certified. The quantifiers in Theorem 1 are important. Failure for every choice of the two absolute constants would give a sequence with $D=o(a)$, so Theorem 2 only has to treat that limit. It is unnecessary to assume that $D/a$ tends to zero for a fixed positive allowance in the statement.

## Stages, losses and repeated labels

The estimate in [Lemma 3](Splitting.md#5-splitting-one-column) follows by inducing the top and bottom parts separately, bounding the normalized trace on each choice of bottom sets, and charging the full induction dimension ratio. The retained common set has more than half of the original letters. Both the number of blocks and its product with $\log(2R)$ are negligible against the smallest scale $x_1$.

A potential counting error would be to charge the same later column separately for each block it receives. In (13) the tail below the destination cutoff is superadditive under every insertion. All insertions at that group occur before its sole deletion stage. Thus the cumulative charge is at most the mass of columns actually removed there. A singleton cannot carry any charge since the output height is at most $H$. The inequalities on records are enforced before replacing the Littlewood–Richardson sums by all single-box paths.

The comparison weights (15) majorize the true real scalar and agree with it at each final diagram in the staged groups and singletons. The initial powers are truncated only in the real inequalities. During reversal the recorded columns must be put back after undoing the insertions from that stage. At most $P V_0$ individual steps are reversed, and $P\log(2R)=o(x_1)$ pays for their number in (18). There is no need to sum over unidentified starting diagrams again after these inverse paths.

## Independent finite calculations within this project

* In [the projection check](diagonal.py), character orthogonality computes the full sign multiplicity. A second calculation counts common top sets by binomial coefficients and evaluates the subgroup traces. It tests the compression step before the large-size estimate (11). Of 5,249 tuples, 4,660 use a nonempty bottom part and 1,066 have nonzero sign multiplicity.
* In [the repeated-label check](records.py), one column in degree four splits into two degree-two blocks, then columns in degree two split into singleton blocks. Jacobi–Trudi and horizontal Pieri compute the insertion multiplicities. Direct two-variable characters computed by interlacing test the final upper bound. There are 15 endpoints with a complementary first split and 341 with more than one second-stage column. The small integer cutoffs test the charging inequality and path counts independently of their asymptotic parameter choices.
* In [the weight check](weights.py), semistandard branching computes both the value and its logarithmic derivative. The single-box test uses the rational upper bound before replacing $1-q$ by $1/L$. The whole-column test uses the exact product before the last inequality of (17). There are 546 deletions from diagrams exceeding the cutoff and 1,309 single-box steps from such diagrams.
