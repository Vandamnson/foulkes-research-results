# Internal review

Self-review of [the comparison](Proof.md) and its inputs in this directory. Independent mathematical review and formal verification are pending. The new proof is uniform. None of the numerical ranges in the check scripts are required as hypotheses.

## 1. Scope and dimension

The shortfall $g$ is measured in the first $a-1$ rows only, with width $b$. The last row costs $b-\delta$ extra in the moved mass when $\ell(\lambda)\le a$. In the even branch the length bound on the excess list is obtained from positivity of the square coefficient, so the proof also covers a zero source. If the square coefficient vanishes there is no need to invoke the projection. The odd branch uses the earlier two different last-row thresholds.

The [size calculation](corners.py) checks the dimension and word estimates for $1\le g\le256$, every $1\le s\le g$ and four choices of $b$ per pair. The limiting inequality for the number of unaffected positive positions is $N_0-g-3s+1\ge6g+3$. The maximum exceptional first entry is bounded by $s+2(g+s)+2\lfloor g/2\rfloor\le6g$. After the largest possible binary order the two sums are still at least $19g+4$.

## 2. Determinants and their signs

The [coalesced argument](Words.md) gives each tall determinant a different new position. This makes the choice of all new positions unique when the two groups are multiplied together internally. The proof uses low binary orders to distinguish the resulting coefficients. One cannot infer this just from each word having some nonzero projection. The [order calculation](orders.py) checks the three-term equation and nonzero constant $k$th difference of the order-$k$ polynomial for 6,348 pairs of degrees and weights, totaling 384,330 entries.

When the fixed outside positions are diagonal, the parity of the contraction matters. A single switch can change the magnitude of a coefficient. For instance with $d_j=r_j=2$ the two successive signed ratios are $-2,-1/2$. Their product is one. Formula (3) of the coalesced argument retains both falling factorials. Complementing every choice gives a common sign, which forces every nonzero order to have the required parity. The [switch calculation](switch.py) enumerates multiplicities of the pairs $(d_j,r_j)$ with $d_j=2,3$ and $1\le r_j\le d_j$ for $s\le24$. It tests the signed ratios, the closed formula, reversal, and the existence and parity of a nonzero order through $s$. It covers 13,962 profiles including 13,638 with a repeat.

In the [first variation](Projection.md) we bound the span of all survivor tests using the relations of the minors on the outside columns. Counting their raw number would generally give too large a bound. The power-separation operator has enough factors to kill multiplicity $s+1$ even when checking directness with degree-$s+1$ coefficients. The smaller choice of directions needed for degree $s$ is the one used for gluing and for regularity.

## 3. The two characters

The [kernel argument](Kernel.md) works over the incidence variety with one column deleted from the equations. The rank-drop estimate includes the larger dimension of the space of allowed $Z$ after a drop. Polynomial extension is needed before taking site weights. The inverse formula corrects the $Z$ arguments by a rank-one matrix. Hence the denominator exponent is bounded by the number of column minors even when a minor has many rows.

The [increment calculation](Increment.md) removes the unique site of combined grading zero before setting the site variable to one. The total grading is $j+k+g$ and includes both tails. In the kernel term the first-row factor cancels only through degree $b$, sufficient by Pieri. In the strict family the extra copy uses a scalar generator at $q$ degree $g$ and ordinary Cauchy at degree zero in $q$. This requires $g\ge2$.

The [increment script](increments.py) uses the Euler recursion on the symmetric algebra with total grading $m+u+v$ in the notation of the increment calculation. In the logarithmic derivative each power-sum multiple of a generator carries weight $m+u+v$. The other side computes the difference of two finite mixed coefficients using the [Schur recursions](../hook-projection/Endpoints.md#3-remaining-small-even-widths). Across all partitions of $g\le3$ with both choices of $\delta$ it checks every excess tail up to the support bound. For $g=4$ it checks sizes through four. The [639 comparisons](increments.txt) agree.

The [loss script](loss.py) uses horizontal-strip removal from the excess label and finite balanced-site characters for $2\le g\le7$, every deficit partition and all excess tails of size at most $g$. Its [1,227 comparisons](loss.txt) check the claimed formula, domination and 43 matched strict increments. The two recursions share the power-sum transition routine. The widths used to test the character formulas need only meet their own stability conditions, which are weaker than the projection bound.

## 4. An ordinary example at the threshold

For $b=46$, $a=45$ and $\lambda=(94,46^{42},44)$ we have $g=2$, $\alpha=(48)$ and $\gamma=(2)$. The [example](example.py) computes all three multiplicities twice. One method uses the Schur recursion above. The second uses monomial weights. Because the excess alphabet has one letter, its degree is forced. For the positive letters $y_i$ compute the complete symmetric powers of $\prod_i(1-y_i)^{-1}$ by Newton recursion, multiplying the contribution of cycle length $l$ by $\prod_i(1-y_i^l)^{-1}$ using cumulative sums. In site degree one the empty monomial is excluded by subtracting the preceding symmetric power. Finally apply the relation factor $\prod_i(1-y_i)$ and the positive Weyl alternant. These two calculations use the same mixed character identity with different coefficient extractions.

The [recorded result](example.txt) is $S=246209$, $C=246210$, $T=7576676098$. Here $C-S=L_{\alpha,\gamma}=1$. The lower bound recovers $S$ exactly, leaving the much larger actual target unexplained.
