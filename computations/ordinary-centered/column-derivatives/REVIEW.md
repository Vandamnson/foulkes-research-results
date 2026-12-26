# Internal review of the column derivative argument

Self-review of [the comparison](Proof.md) and [the tests](Tests.md). The proof and its earlier inputs await independent mathematical review and formal verification.

## 1. Bounds and earlier arguments

The last row is omitted from $g$. Its deficit still enters $m=b+g-\delta$. At odd width the earlier estimate for $\delta=1$ gives $8(g-1)+18=8g+10$. At even width the number $d$ is rounded **up** to an even integer. When $g$ is odd the first even width at least $3g+10$ is $3g+11$. This supplies the extra unit for $d=g+1$. Lowering the sufficient ambient dimension from six to five uses the exceptional list in Section 1 of the tests. No assertion of that section is needed at $N<5$.

The [bounds calculation](bounds.txt) checks the two endpoints for the possible number of short rows given $g,s$, at the two cutoffs with both choices of $\delta$, through $g=300$. It checks the adjusted exponent lists through $K=200$ and 249,470 transfer inequalities through $b=1000$. For the exceptional first list $(2,2,3,3,4)$ the [direct projector](fourteen.py) uses the [divided-power formula](../hook-projection/Endpoints.md#1-binary-words-on-a-tall-determinant) on every ordered second list of sum 14. The [3,060 tests](fourteen.txt) give exactly the 75 expected zeros, all forced by the column width. They check the monomial specialization. The independence after deformation uses the first variation in the proof, with the ordered-pair estimate checked separately.

## 2. Which coefficients can be compared

All squarefree coefficients of orders below $d$ are read on each target frame. For the source, independence of the right inverse is asserted for a coefficient only after the vanishing of the proper subset coefficients. A term with a squared parameter never contributes to a squarefree coefficient upon a regular parameter-dependent change of ordinary data. The leading terms have degree one in both the marked excess column and the corresponding positive column. Setting an ordinary column to zero allows its exchange with any marked column before taking the final derivative. This uses site symmetry and the existence of an inverse avoiding both positions. The change to a fixed positive matrix in Section 4 of the main proof uses the same vanishing of lower coefficients.

The [frame check](frames.txt) calculates in a quotient by the squares of the parameters, using elementary symmetric polynomials of degree $K+t$ in scalar balanced products on the incidence equation. They have no terms below order $t$. At order $t$ each prescribed set of $t$ marks has one contributing subset. The script compares two right inverses and a solution with the positive row fixed for 1,020 leading coefficients. It also checks that higher coefficients can differ between inverses. This scalar test illustrates the frame argument and does not compute a general projection.

## 3. The marked minors

A marked singleton outside the prescribed minor list can be moved to a mark-free minor by expansion. Earlier moves are preserved since that minor contains no mark. The supply argument then forces each extra occurrence of $A$. A cycle without an initial unmarked position would not justify this reasoning. The [assignment check](marks.txt) counts all legal choices for the assigned extra columns of each enlarged minor. It tests 1,422 distributions up to permutation for even $d$ through 16. Restoring orders gives $d^t$ allocations for every $t<d$, allowing even distributions unconstrained by the heights. The test at $t=d$ uses paired brackets instead.

At positive order the differential powers are multiplied back with only a subset of all coordinates. One needs that this product composed with its adjoint has trivial kernel on the tested space. The factorial pairing and the spanning argument provide exactly this. No scalar endomorphism calculation is used for these partial coordinates. For the unmarked value, all coordinates are present and irreducibility gives a scalar.

The two polynomial extensions take place on different varieties. The value uses the deleted matrix with $p$ positive rows and the marked case the entire ordinary matrix with $p+1$ positive rows. The rank-drop codimensions in both cases are $j(N-1+j-p)$. For the marked case $X_i$ stays among the free columns after solving at general $B$, and every other free column is needed because of the vanishing with a zero ordinary column. This is what improves the lower bound on degree from $K$ to $2K-p-2$.

## 4. Counting the two images

The first image is counted only **after** reading the coefficients of orders below $d$. Rank-nullity uses the surjection $R_a$ and the upper bound on $R_a\mathcal K$. It does not require a bound on the whole kernel of (3). The second map lands in the kernel of this reading, and injectivity is proved separately on the full coefficient. For a pair the two contributing products of bracket terms both have negative sign. The [sign check](marks.txt) gives $(-2)^{d/2}$ through 16, including the singleton option from rounding up. The polarization has $d\ge2$ positions left over. Thus its transfer proof avoids the last one-position exception of [the earlier argument](../occupied-square/Proof.md#4-undoing-the-polarization).

Six [character calculations](ordinary.txt) have a smaller count on the restricted space than on the source. At $b=24$, $\alpha=(24,4)$, $\gamma=(4)$ and $\delta=0$, the value alone has dimension $535131$ and the ordinary source $536229$. The square has dimension $536289$, the allowance $L$ is two, and the target has dimension $1992681061$. These are multiplicities computed by the finite mixed recursion. They do not measure the ranks of the proposed maps.

In the growing family the first-row lower bounds in the [output](bounds.txt) count elementary symmetric monomials times a common determinant power. The calculation does not evaluate the full source or target at those parameters. The general comparison still has restrictions on the shortfall and the gap.
