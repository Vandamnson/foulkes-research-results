# Internal review

Self-review of the [ordinary comparison](Proof.md), [projection](Projection.md), [coalesced calculation](Words.md), [endpoints](Endpoints.md) and [strict families](Gain.md). Independent review and formal verification are pending.

## 1. Projection

The individual hook weight spaces have dimension greater than one in general. Testing a single monomial in each would be insufficient. The coordinates $g_H$ use the actual coefficient of the differentiated monomial. The factors $h_i$ enter the duplicate-row relation, and the factors $d_i$ enter the projected word. If $g_H$ were instead the factorial pairing with the full product, an extra division by the factorials of the surviving powers would be needed. The scripts use the differentiated convention.

For an outside list of diagonal columns, the first merged test at odd degree can vanish. In that case the second test only gives the relation (4) in the word calculation. One must first eliminate every face missing an off-diagonal index by using a different block. The remaining coefficients have a common factor and the positive ratios in the duplicate-row relation finish the deduction. For the two exceptional blocks at width 18 we use a block containing the distinguished large position, with at least one off-diagonal column still outside.

In the first variation there is room for the zero position $k$ even at $N_0=8$ since $t+u+2\le7$. A site already in the exterior coordinate can also be the successor $i$. The needed condition for a surviving direction is $v-\mathbf 1_J=u\varepsilon_i$, including that coincidence. The two binary projections in the separation calculation are compared at the same column degrees. Merely testing their individual nonvanishing would give no rank-two bound.

The restriction to a higher dimensional space recovers each coefficient by fixed differential operators supported on one three-plane. This avoids choosing incompatible coefficients on different planes. Testing the extra wedge identity needs up to $t+2$ arguments together with that three-plane, including the limiting equality $3+t+2=N_0$.

## 2. Incidence and symmetry

The source is enlarged using the harmonic realization, then taken back to its quotient before applying the row projection. The two realizations are identified equivariantly and there is no claim that multiplication by a new empty site respects arbitrary representatives of the old quotient. In the projection the input and output already use the same number of sites.

The coefficient argument requires more than separate computations over general fixed $X$. In (5) of the main draft the three-deletion condition has complementary codimension at least $N-2$ over the locus where $X_{\widehat i}$ has full rank. Elsewhere the drop in rank increases the possible dimension of $Z$, costing $ts$ for rank deficiency $s$. Even after this cost the complementary codimension is at least $N-t\ge5$. Normality therefore gives a polynomial representative. This is what permits the site weights and alternation to force a determinant of zero columns. For $t=0$ that last step would fail.

## 3. Finite steps and scope

The two calculations of the full local ranks use the same enumeration. They check the projection coefficients by different formulas and the ranks by different arithmetic. The orbit sums in the enumeration restore all choices of labeled positions and positive lists. The direct ordinary and mixed comparisons at widths four through eight share the Schur transitions. The projection in the first variation is proved uniformly, with sampled arithmetic checks.

The earlier four-row result used sufficiently large odd $a$ to accommodate two disjoint sets of edges in an exterior-power construction. At odd $a=13$ and above the larger set of six edges still fits. At $a=11$ the case $t=4$ is instead included in the ordinary character check, and the larger $t$ have $t+1\ge a/2$. In the two small exceptions to the first-list size bound the largest exponent is unique, allowing the sharper estimate with the second largest exponent.

The intermediate square calculation evaluates $C-S$. Its stable positive values imply lower bounds on $T-S$. The hypotheses $b=a+1$ and $\lambda_{a-1}\ge a$ remain in force in Theorem 1. The argument makes no rank claim for the canonical Foulkes–Howe map.
