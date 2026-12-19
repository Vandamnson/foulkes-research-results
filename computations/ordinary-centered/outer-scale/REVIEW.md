# Internal review of the height-independent bound

[Manuscript](Comparison.md) · [PDF](output/pdf/Outer-scale.pdf) · [Reproduction](README.md#reproduction)

This is a self-review with finite diagnostics. Independent mathematical review and formal verification are pending.

## Dependencies and logical scope

* The exact expression for $K_i$ uses [the first-letter and lifting calculation](../degree-shift/Comparison.md#3-what-the-increments-count). In the new range Cauchy gives $d+m\le ac$, including the extra $m$ needed in the lifting step.
* The [prior trace calculation](../pair-trace/Comparison.md) supplies the pair operator and its sum. The new proof obtains the number of low sites from the filtration. It uses no lower bound on the height.
* The block method extends [the single-double argument](../sparse-increments/Blocks.md#5-one-double-at-arbitrary-height). The joint kernel of the two initial tests uses [the merging argument](../sparse-increments/Surplus.md). The paper restates these steps for the new parameters.
* The small-area deduction uses the [redistribution estimate](../redistribution/Comparison.md). The proposition with $d\ge aR$ is independent of that estimate. There is no claim of one uniform gain factor outside the proposition. For two-row shapes the ordinary comparison can be an equality.

## Checks on the argument

1. **The filtration order matters.** Freeze the large degrees first. Inside the remaining kernel, the piece with at most $N$ positive brackets is a single space padded by constant brackets. Translating to zero linear brackets works there. If one first split that piece into the kernels on positive brackets, the linear brackets would be invariant and the same translation would fail.

2. **The internal sums close.** Splitting a degree above $N$ in $U$ inserts only degrees above $c$, so the count through $c$ is unchanged. The other internal step fixes $q$ and reduces the maximum. In the final step the output low count is $q+i-j-1=i-\ell(\gamma)-2$. No step requires the two final uses of $K_i$ to occupy disjoint spaces.

3. **The donor projection.** The kernel is taken on labeled doubles before imposing their permutation symmetry. Its orthogonal complement is the sum of the adjacent transfer images. Transfers to ordinary sites commute with those images. On ordered factors the gap for the discarded spectrum at the new weight is at least $p-1-2B$. The ordinary degree bound and the loss of up to two further singleton positions per site both fit within the bounds of Section 4.1.

4. **The simultaneous evaluation.** A triple acts on one double and two distinct donor letters. Its two pair differences kill the adjacent transfer image for that double. In the expansion of (8), using a previously used donor letter gives a permutation of the chosen double letters. Averaging over those permutations is essential. Replacing every summand by the identity would generally be false. The empty subset in (9) already gives the full input norm squared.

5. **The initial double tests.** The projection kernels need only be invariant under the letter group on the chosen triple when estimating the local types. After obtaining the local restrictions, the sum of cross differences is estimated on the full joint kernel. A single pair of doubles contributes at most two copies. Its removal requires three extra letters on the maximum, while a single double requires one.

6. **Ranks and dimensions.** For equal degrees the test at a specified position need not preserve the whole symmetric subspace. The input sits isometrically inside the ordered factors. Trace the orthogonal projections on that input using the squared norms of the restricted maps. This yields twice the average rank as an upper bound on the input dimension. Counting all choices without that averaging would lose the desired constant.

7. **Reconstruction.** The one-mark inverse allows a break at the maximum of a repeated group. If the selected rank is first, the protected mark can be beyond the run beginning at position two. In the two-mark inverse the original ranks are distinct even for equal values. Placing the higher mark above and the lower mark below that group recovers both boundaries up to two choices each. The extra increase cannot disturb the run starting at the lower selected rank.

8. **Final constants.** The separate upper bounds charge $1,2,36,64$ copies of the additional term. The sum is $103$. Only the lower bound $K_i\ge A_0+J$ uses independence. Combining $K_i\ge(1+1/103)G$ with the two small error bounds gives $K_i\ge(201/200)C_i$.

## What the calculations test

The [parameter audit](bounds.txt) covers 1,488 choices and the family of Section 8. The [polarization check](doubles.txt) compares both sides of (8) on 544 labeled subsets. It also compares the three-direction evaluation with all disjoint swap differences on 22 examples. The [rank check](ranks.txt) covers 460,460 small input and rank combinations and 3,600 larger ones. The largest actual inverse count is four for each rule. The [Pieri check](pieri.txt) follows 760 single-mark and 44,266 two-mark paths, and verifies 5,850 discarded spectral tests.

The [increment computation](increments.txt) compares the sum $A_0+J$ to $K_i$ for 801 small shapes with at most three transverse rows. It uses small cutoffs tested directly against the local transfer inequalities. In 361 shapes several different numbers of doubles contribute. The bound is positive and tight in 98 shapes. These are tests of the block inequality, far below the numerical threshold of the main proposition.

The earlier [edge](../pair-trace/edges.py), [image](../pair-trace/images.py), [trace](../pair-trace/traces.py) and [double merging](../sparse-increments/quadratic.py) calculations were rerun against their saved outputs. No finite test verifies the general statement.
