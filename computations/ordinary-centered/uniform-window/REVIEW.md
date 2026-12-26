# Internal review of the comparison and multiplicity estimate

This is a self-review. The proofs are proposed arguments conditional on the project inputs they cite. There has been no independent review or formal proof check of the combined argument.

## Scope and dependencies

* [Theorem 1](Proof.md) uses the [large-gap estimate](../odd-dual/Proof.md#2-choosing-the-bottom-rows), [the near-rectangle increment](../directional-lift/Directions.md#1-a-common-bound-at-both-parities) and [the fixed-gap result](../adjacent-window/Proof.md#5-consequence-for-fixed-gaps-and-a-positive-example). Its conclusion is weaker than Theorem 3. This route avoids the extra projection input.
* [Theorem 2](Limit.md) uses the growing part of the first argument, with a dimension bound and separated sizes. It assumes positive source. The main term can be smaller than the error near the dimension cap. The numerical main terms in the family check are evaluations of the formula, with no large plethysm evaluation.
* [Theorem 3](Uniform.md) gives the proposed uniform comparison. It retains the reductions and rounding but uses the spread estimates from [the projected lift](Balanced.md). No uniformity in $r,K$, effective onset, canonical-map assertion or general result on arbitrary partitions follows.

## Checks on the implications

**Sizes.** The first argument needs the error times any fixed power of $f$ to remain $o(a)$. Its negation chooses exponent $n$ and constant $1/n$ simultaneously. Only finitely many marginal and distance sizes are classified. For Theorem 3 the reduction uses only fixed multiples of $o(a)$ errors. The fixed-gap result excludes bounded subsequences before invoking any estimate as $f\to\infty$.

**Parity and shifts.** The distance inequalities apply to the source before imposing any target labels. At a tight set the row changes preserve the relevant total core degree. For the two-transposition model a deficit row at shift $j$ has height $a-t-\gamma_i$, reversing the first $j$ indices. Pure commuting sites correspond to odd distances. The two deficits with no excess at $j=2$ also give a tight set of size zero, which is chosen first. At $j=1$ with just two rows the pair acts by the determinant and the residual must retain its two-row highest type.

**Equations.** In the odd models projection counts all pure pairs. Each final differentiation must remove one pair. At a shift the mixed pair may map to an empty under a preliminary contraction, so the empty and pair products must be used together. In the even case stability is imposed on leading components of actual solutions. The first lift needs only the $kf$ odd contraction parameters to bound denominators on unrestricted products. The second lift uses a space of at most $2kf$ odd single coefficients for this purpose. Both proofs use a coefficient minor to pass from a specialized test to independence over a field.

**Projection.** A per-letter loss polynomial in $f$ would not prove Theorem 3. In the projected argument the directional choices are cyclic and the matrix entries have degrees $f+O(1)$. One first restricts the output in fixed coordinates, obtaining a single scalar on the whole old input. The Casimir estimate then projects the column and repeated extra-letter inputs. The nonzero value of that scalar on the projections is needed to retain the full rank. Projecting arbitrary core types by dimension alone would give no such implication.

**Exact weights.** The core rectangles purchase differences at indices $f-j$ with cost $(f-j)z_j$. Rounding down leaves ordered remainders. In the interior, two row sizes differing by two resolve the two remaining integer totals. Reservation of a second size is necessary even when the first size has enough coordinates for interpolation. Theorem 3 uses a core invariant for most of this second count to control spread. For two matrices the second interpolation length is made divisible by $f$ before assigning the whole core coefficient to the first. The coefficient argument for $\bigwedge^2 U$ uses an embedding with retraction on the special linear group. It does not presume an action on the whole input by the larger general linear group.

**The limit.** The upper bound counts all initial exterior coordinates at cost $\exp(O(P))$ and uses the slack to restrict the other commuting variables. The matching lower count needs separate free products in every retained sector. It replaces the pure residual commuting factors at fixed total slack on the normalized chart. All replacements have fixed counts by type and avoid the selected pivots. The order or defect required for the final scalar totals is unchanged. For arbitrarily slow growth of $f$, the $O(f^2\log a)$ loss is kept in the displayed error.

## Remaining review priorities

The main dependencies for a separate audit are the transposition of the mixed equations, the [growing tuple interpolation](../odd-bottom/Interpolation.md#2-growing-dimensions) including its ordering and minor steps, and the polarization and support tests of the [single](../wide-sites/Lift.md), [paired](../uniform-pairs/Lift.md) and [two-alphabet](../odd-dual/Growing.md) constructions. The local tests in the [reproduction instructions](README.md#reproduction) exercise particular cases. They cannot establish generic surjectivity, uniformity of the projected rank, or the large-gap theorems.
