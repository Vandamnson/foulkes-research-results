# Internal review of Alternating columns

The [draft](Columns.md) concerns ordinary multiplicities in characteristic zero. This is a same-project review. No independent referee report or formal proof is claimed.

## Dependencies and quantifiers

The main argument uses the [mixed character formula](../mixed-center/Mixed.md), specialized as in [the earlier character calculation](../fixed-columns/Fixed.md#11-an-estimate-independent-of-the-width-near-rectangles). The scalar and strip arguments are given again with the dependence on $R$ and the column cutoff. The deduction for unrestricted second row in Corollary 2 also uses the [short third row](../moving-center/Center.md#1-statement) and [distributed shear](../distributed-shear/Comparison.md#1-the-result) drafts. Those proofs have not been independently certified.

The two orientations use the same $D,H,M,R,X$. The $g$ new zero rows add $gc$ to $D$ and $g$ to the count of changed rows. The scalar bounds fix $c_0,C_0$ first, then a small column cutoff constant $\zeta$, then a sufficiently small $\eta$. The bound $R=O(\log M)$ alone does not suffice for the proof. Sections 7 and 8 use the stronger restriction $R\log(2R)\le\eta X$.

## Places where cancellation matters

* An attempted interpolation of the missing letter would have evaluated the divided difference by deleting all its nodes from a smaller Schur function. For a two-box row that difference is minus the sum of the whole alphabet. The shortcut fails. [Lemma 5](Columns.md#6-one-letter-outside-the-alphabet) instead expands the full Weyl determinant. The two-box calculation is retained in [the test](determinant.py).
* The real ratio in Lemma 5 can be negative. The proof uses its approximation to one only on a central arc for rows below the width cutoff. [Section 7](Columns.md#7-moving-a-horizontal-strip) bounds the discarded long rows in total. The destination degree exceeds $R/\sqrt\zeta$, so the receiving list stays short even if its new group gains a row. The strip is taken from the final columns, ensuring every affected row still has a long initial segment.
* The mixed group may have many more rows than either output. [Section 8](Columns.md#8-removing-the-tall-columns) handles its first long column by a positive sum over all partially shortened columns. It applies the small-height vertical strip bound only in short groups.
* The absolute integrals for redistributed contributions use the receiving radius and the actual empty count. The bound for a tall list is independent of its initial scalar degree. This avoids assuming that a saddle exists for every original term.

## Multiplicities and summation

In [Lemma 3](Columns.md#2-alternating-tensors-of-several-representations) the subgroup used to bound the sign projection depends on the diagonal block. This is valid by the operator inequality for the two orthogonal projections on the full space, compressed separately to each block. The induced dimension cost is charged before restricting to the final diagrams. The finite check also uses a variant with one entire residual set and the letters assigned to labeled rows in every factor, which are disjoint.

For each record in (29), the old nonsingleton shapes are determined by the receiving list. The inverse singleton paths are summed with their branching multiplicities in (19). For the horizontal transfer both Pieri steps have multiplicity one and the number of choices for the old pair of diagrams is bounded by partition counts. The final map in [Section 9](Columns.md#9-adding-the-missing-rectangle) is injective by deleting the prefixed rows. The translated skew character preserves each old multiplicity. The comparison of integral factors uses a variance estimate on the same circle to avoid an unbounded loss when the width and gap are small.

## Finite coverage

The [recorded checks](README.md#reproduction) include 940 positive ordinary multiplicities and 710 extractions with a nonempty mixed group in at least one contributing transverse list. Of 3,005 unordered tuples of Specht modules tested, 609 contain sign and the row splitting argument forces zero on 2,139. The tests use finite variants of the estimates, since the large-size sufficient condition in (4) can be vacuous on small tuples. They give no numerical onset for (2) or (3).
