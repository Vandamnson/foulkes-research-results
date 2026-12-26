# Internal review of the shared quadratic factors

Self-review of [the proof](Proof.md). The draft and the earlier results it uses await independent review and formal verification.

## 1. Which positions can share a factor

The choice is made on a basis of lifted alternating tensors. The first column has one position in each of $\ell$ distinct brackets. Every distinguished linear bracket has exactly one further position. In the first collection only the brackets whose other position is a singleton participate. Formula (4) uses the same direction in both brackets of such a pair. The symmetric product of the two $W$ terms in (2) vanishes by first-column alternation. The remaining inverse-matrix term needs the full replacement (7) of the earlier proof.

The second collection of pairs excludes the unmatched distinguished singleton. Thus the group of size $M$ used for the second division participates in no correction term. The rank estimate counts the possible labels in columns beyond the first. The two divisions operate on disjoint sets of first-column positions. Fixing all other positions is legitimate since a transposition internal to one of the sets preserves those other positions and changes the alternating sign.

The [pair checks](sharing.py) clear the determinant before testing (4). For the second division they expand determinants in a formal $q$ with rows $q L_i-P_i W_{a_i,\cdot}$. The first possible degree is $N-r$ when $r$ labels $a_i$ occur. The [output](sharing.txt) attains that degree 205 times in 225 trials. Only the lower bound is required. These finite tests illustrate the polynomial identities.

## 2. Projection and the site count

On the slice the formulas use the inverse of $Q$. The earlier pole argument clears this by $\Delta^p$. Divisibility by $Q(U)$ after this step uses coprimality in the polynomial ring with the direction variables still free. Direct numerical division at a zero of $Q(U)$ would be unjustified. The leading specialization can be taken in the rational function field of the directions since the specialized quadratic is nonzero there. Assigning both members of a pair the same direction accounts for two unpaired coordinates in the leading form. The estimate uses the original number of brackets $k$ and the reduced site count $D\ge k$.

The large initial block of degree $M+2r$ may need an odd partner. The two reserved blocks of size four are even, so none can be needed for that partner. The first block is bounded on its own in (8). If it remains the larger group throughout, the bound on the difference in (9) is unnecessary. If there is a crossing, all subsequent differences before the reserved steps are bounded by the largest possible ordinary block. The direct [placement tests](split.py) check both possibilities. The other tests there use relaxed integer parameters, which need not be realizable by actual highest tensors. They check the inequalities, without computing multiplicities.

## 3. The finite proof

For $g=1,\ldots,6$ the [finite calculation](small.py) generates the possible degree lists in lexicographic order on $(t,s)$. The recursion allows a repeated entry and discards remainders with too few positive or negative letters for the remaining required slots, or more than twice as many positive as negative letters. This last pruning uses $s_i\le2t_i$. It compares the entire ordered output to the separate [earlier recursion](../binary-brackets/budget.py). The two computations of the split use subset sums and signed differences in reverse order. A difference $d$ is admissible exactly when $2D_0+2-d$ is divisible by four, since the smaller sum has to be even. Both checks agree on every list. The cutoff in the table uses the first **odd** $b$ with $2b\ge9g+20$.

The result uses the two earlier special cases for $e\ge2$ or $g=0$. For the strict family, the earlier proof of the one-dimensional source only uses $b\ge4g+6$ and the row counts at this step. The reduced width still meets both. The lower bound on the target uses the invariant polynomials at a fixed quadratic, independently of any stabilization assumption for the target.
