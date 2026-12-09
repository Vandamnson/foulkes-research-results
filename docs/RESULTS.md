# Guide to the results

Let $r=\lambda_2$, $s=\lambda_3$, $T=\sum_{i\ge2}\lambda_i$, and $w=T-r-s$. The ordinary comparison means $[s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a]$. Comparison alone asserts neither injectivity of the canonical Foulkes–Howe map nor a particular choice of equivariant injection.

## Checked coefficient results

| Result | Scope | Lean source |
|---|---|---|
| Lower rows of order $a^{2/3}$ | Fix $R\ge3$ and $K$. For all $b\ge a$ with $a$ sufficiently large, comparison holds if $A(r-a-1)_+\le a+1$ and $w^3\le K(a+1)^2$ for a suitable $A=A(R,K)$. Strictness and an example appear in the [README](../README.md). | [CubicTail.schur_band and strict](../formal/CubicTail/CubicBand.lean) |
| An explicit width | In every fixed rank at least three, take $A=3\cdot10^{15}$ under the stronger condition $w^2\le a$. The threshold for $a$ is existential. In rank three $w=0$. | [WideRank.schur_band](../formal/WideRank/RankBand.lean), [CubeBand.schur_band](../formal/CubeBand/LinearBand.lean) |
| Three-row comparison at quadratic second-row scale | For every $c>0$, all sufficiently large $a$, and every $b\ge a$, it suffices that $r\ge ca^2$ and $s\ge ca$. | [BoundedGain.schur_dense](../formal/BoundedGain/Bulk.lean) |
| Interior of the partition simplex | In fixed rank, for each positive integer $K$, comparison holds eventually for every $b\ge a$ when every row is at least $ab/K$. For $a<b\le Da$ with $D$ fixed, the interior comparison is strict. | [Pieces.schur_interior_all_ratios](../formal/Pieces/Complete.lean), [Grouping.schur_interior](../formal/Grouping/Schur.lean) |
| Quadratic lower bound on a row | In fixed rank $R\ge3$, a last row at least $a^2/K$ suffices eventually for every $b\ge a$. There is also a rank-dependent $M\ge1$ for which a third row at least $a^2/K$ suffices when $b\ge Ma$. | [Universal.schur_square_last and long_range](../formal/LargeGap/Rectangle.lean) |
| Eventual occurrence and common support | In each fixed rank at least two, every shape with sufficiently large second row occurs once both degrees are large enough. For all sufficiently large $a$ and all $b\ge a$, positivity on one side is equivalent to positivity on the other. | [Universal.schur_occurs](../formal/LargeGap/Positive.lean), [Universal.same_support](../formal/LargeGap/Coincidence.lean) |
| Equality for small third part | If $s\le1$, the two coefficients agree, including shapes with further rows of length one. | [schur_third_le_one](../formal/Hooks/Finish.lean) |
| Small second row and small tail | In fixed rank the comparison holds for $r\le a$ once $a$ is large enough. For $1\le a\le b$, the finite inequality $T+s\le2a+2$ also suffices. A further boundary result handles $T+s=2a+3$ under explicit additional hypotheses. | [narrow_rank](../formal/FixedRank/Narrow.lean), [schur_tail_third](../formal/Layers/Schur.lean), [Boundary.schur_boundary](../formal/Boundary/Compare.lean) |
| Thin tails | Along fixed-rank sequences with $a\to\infty$, $b\ge a$, $\sum_{i\ge3}\lambda_i=o(a)$ and $\sqrt r\log(a+2)=o(a)$, ordinary comparison holds eventually. | [Capture.schur_short_eventually](../formal/Capture/Eventual.lean) |

## How the near-diagonal result works

1. [CapSlice](../formal/CapSlice/Sum.lean) separates the increase in outer degree from the loss caused by decreasing the inner degree. [RankLayer](../formal/RankLayer/Slots.lean) identifies the relevant increase with a dimension after projecting away the pure first-row variable.
2. A [determinant construction](../formal/TripleChart/Exponential.lean) gives at least $2^{L^2}$ independent projected vectors at a cubic mass scale. A [correction](../formal/LowerSeed/Reserve.lean) prescribes the further rows and uses the same number of slots as the amount it contributes to each of the first two tail rows.
3. A [finite product estimate](../formal/ManyEuler/Estimate.lean) bounds the loss using a separate scale for each row. [TailScale.total_cost](../formal/TailScale/TotalCost.lean) controls the sum of these losses. [CubicTail.wins](../formal/CubicTail/CubicWins.lean) shows the constructed family exceeds that sum in the stated region.
4. [ColumnGrid](../formal/ColumnGrid/Transport.lean) and [SitePad](../formal/SitePad/Result.lean) give a checked test for independence of more general families. An explicit family meeting all the hypotheses in unrestricted ranks and shapes is still missing.

## Reading the formal statements

The project computes a finite multiset character and extracts Schur coefficients using the Weyl alternant. [Schur extraction and uniqueness](../formal/FixedRank/Schur.lean) identify the coefficients of an expansion. [Existence](../formal/FixedRank/Expansion.lean) supplies such an expansion. In Lean, row indices start at zero, so `l 1` is the second row. `Shape d` has $d+1$ coordinates.

[FixedRankFoulkes](../formal/FixedRank/Coefficients.lean) defines the full target. The [escape reduction](../formal/FixedRank/WideReduction.lean) identifies sufficient estimates. A theorem taking those estimates as hypotheses does not prove them. The parameter ranges above are the conclusions to cite. The [full inventory](../formal/INVENTORY.html) also includes intermediate and conditional results.
