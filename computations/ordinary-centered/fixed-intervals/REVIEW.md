# Internal review and proof dependencies

This is a self-review, with independent mathematical review and formal verification pending.

## 1. Scope of the comparison

The deduction by contradiction uses the [short-row reduction](../two-short/Proof.md#1-result), the [lower offset two](../tail-transfer/Proof.md#1-results) and the [upper offset three](../exterior-minors/Proof.md#1-results). A countersequence remaining after these inputs has even $b=a+1$, a last part at most two, fixed $m\ge3$ and fixed $k\ge m+4$. Both strict row moment inequalities are needed. Fixed parameters permit the passage to a subsequence and the bounded loss in the minor estimate. These arguments give neither an explicit onset nor a bound uniform in $r,L,K$.

## 2. From a kernel vector to a decomposable component

* Before projection, the distinguished coefficient is tested on the whole component by old sizes. Only after proving vanishing do we separate later letters. This order keeps the old core highest condition available for the [determinant test](Separation.md).
* A pure power of degree $d+1$ may have exactly $d-2$ other positions missing their inserted letter. It suffices to select all but two of its boxes. Equality in that count forces all losses onto assigned positions, leaving a misplaced pure cube in the residual binary test. The [binary lemma](../five-transfer/Binary.md#1-two-cubic-tests) applies after pairing off quadratic positions.
* The [minor estimate](../exterior-minors/Minors.md) controls the $m$th part in the pure low variables. A rectangle with bounded loss can therefore be split off at the cost of boundedly many auxiliary tensor slots. The highest vector in the resulting smaller representation has nonzero pairing on the cone with decomposable low component, by spanning on its multidegree. The maximization is taken on that cone. Maximizing on the full sphere would give no such constraint.

## 3. Root estimate

The [root proof](Roots.md) uses a basis adapted to the low plane. The total row moment need not preserve the plane. Only its two diagonal blocks occur in the commutator test, and both can be diagonalized within the blocks of a torus basis. Variation follows from the strict matrix inequalities in any such basis.

A negative high subset reached by exchanging across the plane has at least one unit left after the varying classes are counted. At the smallest high size, saturation would require splitting two pairs and detecting a root with those two pairs in the same block. The cross exchange precludes this. The four-member coincidence in the internal operations at higher sizes is paid at size at least $m+4$. When a coincidence for the common high class could instead land at size $m+2$, Section 4 counts exchanges and internal pairs anew. The two-support exception for a varying pair receives its own count.

The [support tests](roots.py) include repeated samples and directions of bounded radius. The adjoint tests use both the root operator and its adjoint. Neither test establishes the universal inequality by enumeration.

## 4. From regularity to multiplicity

Regularity uses the [transverse criterion](../moment-padding/Padding.md#2-a-criterion-at-a-vector-with-symmetries). The source of the multiplicity gain is the cubic sector, which is an intermediate exterior power at $k\ge m+4$. The [lifting construction](../consecutive-window/Lift.md#1-the-order-and-the-intermediate-sectors) uses rank and copy inequalities verified here for a binary core. The [twist and interpolation](../two-sided-window/Proof.md#4-comparison-in-the-strict-case) require the two labels to determine site count, the correct finite kernel character, avoidance of additional finite-order symmetries, and a regular moment. The draft checks these hypotheses and uses the earlier normalization and interpolation arguments. The tests do not independently verify those earlier arguments.
