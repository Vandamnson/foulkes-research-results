# Internal review

The arguments were developed and checked in parallel, including separate mathematical readings of the simultaneous power argument and the source count. These are internal checks. Independent mathematical review and formal verification remain pending.

## From the boundary to all gaps

* At the adjacent boundary the earlier height criterion covers $l\ge k$, and the row criterion covers $l\le2$. The remaining range has $k\ge4$ and $3\le l\le k-1$. The source cap loss is computed at fixed site count. The target comparison uses the rank of a restriction map. Its defect is measured against the entire unrestricted space on $a$ sites.
* At a step of the larger parameter, $s=B-b+q\le a-1$ gives the first-row gap required for both the derivative-kernel formula and the exact marked-site formula. When the direct site differential is insufficient, $q>b-s\ge2$ and hence $a_0=s+1\ge4$. The auxiliary adjacent pair has $B_0+q=2a_0$ exactly. Multiplication by $[y]^{b-s-2}$ is injective and converts its highest type to the required one. The marker inequalities start at $s+1$ after this contribution, or at $s$ if $I_{s-1}=0$.
* This use of the earlier reduction needs only the identities in the positive-site argument. The height and staircase criteria used on the boundary have their own proofs, independent of the new dimension estimate.

## Simultaneous coefficients

* The isolation proof accounts for the endpoint with only $k+1$ labels outside the marked one by splitting one repeated edge through a third label. The marked coefficient factors through contraction in each long slot. The Cartan condition after contraction follows by evaluating the remaining minors in a common transverse alphabet.
* The two support statements concern exterior powers on the sum-zero subspace. The successive corrections used for the dual relations remove a contraction without changing any coefficients through the given support. The outside label count required in Section 5 of [Powers](Powers.md) follows from $m\le K/e$ and $m+e\le k$.
* The binary string proof in Section 3 is applied both before and after one label is distinguished. Its stronger length margin is $(n-1)(d-1)-2t-d+m$. The argument gives a direct sum of scalar quotients, allowing invariant dimensions to be counted on a single set of labels.
* A raw transverse representative must be projected to the Cartan component before evaluation on arbitrary exterior arguments. The descending filtration of the complement is essential. Lower support terms can contribute when the distinguished label occurs in an input. The estimate bounds the dimension by that of the lower support space, without asserting an inclusion in that space.
* In an exchanged column the single unmatched row and the distinguished row interchange, producing the minus sign. The substitution in the evaluation is the transpose of the substitution on basis tensors. After reversing the order of the two maps in the operator proof, transposition collapses all labels of a chosen subset to one specified label. A permutation average of a pure tensor gives the diagonal scalar $2-H$ at support $H-1$, including the exterior signs.

## Scalar and transverse counts

The support presentation stabilizes on taking invariants on all but $c$ labels because extending an orbit sum of injections to one more anonymous label gives another such sum. The required stable range follows from $e+c\le K$. The principal specialization counts tableaux of cost $t$ and $t-1$ with an entry at least $D$. The resulting lower bound on first-row zeros permits the cancellation of ones. The Gaussian sum in (7) of [Charge](Charge.md) first treats an unrestricted top partition. The remaining cases account for the finite first-row length. In the case $R\ge L$ the extra part of the second partition is at least $3+\max(0,\beta_1-1)$ and strictly greater than each increased part there. For $R<L$ the estimate uses $X-\kappa_1\le R-Q$ and $R-Q+1\le c$. If $R-Q$ is negative the corresponding upper count is empty.

## Numerical checks

* [operators.py](operators.py) verifies the polynomial identity for the orbit matrices of the transposed substitution through seven tensor positions. A further factor at zero covers the reversal of the two maps.
* [exchange.py](exchange.py) compares direct alternating determinants with the transposed substitutions in 450 configurations, including repeated labels and cases where the new coefficient was initially zero.
* [charge.py](charge.py) compares 70,175 scalar multiplicities with the proposed bounds. There are 599 positive equalities. The tests include all $K$ from 3 to 36 and both finite first-row regimes.
* [comparison.py](comparison.py) checks 1,970 first differences including 1,640 adjacent boundary labels. The comparison uses the unrestricted character minus all one-site increments above the given cap. Every label has $B+q\le2a$, so the exact marked formula applies at those increments. At $a=7,8$ it also checks the two ordinary coefficients directly by the Schur recurrence on 32 adjacent boundary labels. The reported three earlier tests are the staircase row inequalities, the three-row-sum comparison and $B+2q\le2a+4$. This is a comparison to those tests alone.
