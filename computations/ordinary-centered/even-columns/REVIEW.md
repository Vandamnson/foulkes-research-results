# Internal review of Long columns

The review covers the argument in [Even.md](Even.md) and its substitutions in earlier drafts. It is a self-review. No external referee or proof assistant has checked these results. The earlier analytic and cohomological estimates are dependencies. This review does not certify those drafts in full.

## From the ordinary comparison to a positive count

* The ordinary direction is target $h_b[h_a]$ minus source $h_a[h_b]$. The diagonal gives equality. No sign assertion for a particular equivariant map is used.
* On a hypothetical failing sequence, [Two boxes per factor](../slot-complex/Slots.md#1-main-result), the [quadratic second-row comparison](../quadratic-second/Second.md#1-result-and-outline) and [redistribution](../redistribution/Comparison.md#1-the-proposed-bound) give the three restrictions in the reduction to (2). In particular $p=O(a)$ can be subtracted from the last lower bound on $B+p$. The column indices satisfy $k\le l\le L$ eventually, so both inequalities involving $v_j$ transfer in the required directions.
* The reference count comes from [Counting occupied factors](../generator-count/Count.md#2-a-positive-reference-count). Setting the mark multiplicity to one gives $X'_0=B-a-\sum v n_{iv}$. Each product used for a lower bound consists of actual pairs and a single mark.
* The fixed margin here is $\delta=\epsilon/64$. The [transfer to ordinary coefficients](../slot-complex/Slots.md#12-proof-of-the-extension) works for fixed positive margins in this range. The three uses of the count are listed in [Repeated factors, Section 8](../repeated-sites/Repeated.md#8-returning-to-ordinary-multiplicities). Case (i) uses Sections 6 and 7 there. The number of types is still $R^{o(1)}$ and the row and occupancy margins are fixed multiples of $a$.

## Projections and character estimates

The transposition in (8) is performed on a homogeneous degree after choosing the prefix weight. It is induced by the sign twist on the symmetric group on those positions. The interchange of equal blocks contributes the parity of their common degree. Exterior powers in odd degree are essential, including the multiplicity cap for a group with no remaining letters.

The monomial projections only give rank bounds. In Lemma 4 the maps used to bound these ranks are equivariant before evaluation. In (iv) the entire prescribed weight on the first $s$ transposed coordinates must be supplied by the surviving tensor factor. The containment $\zeta'\subseteq\tau'$ is used in addition to dominance. Neither the assumption that an arbitrary projection preserves highest vectors nor the assumption that every private highest weight is the observed monomial weight would justify the deletion.

In (iii) the bound on the multinomial assignment cost uses both sets of positions. In (iv) the count is over profiles and private Schur types. The estimate in (12a) uses the small dimensions of the sides of $\theta$ and the presence of many repeated groups. All terms suppressed by a factor exponential in $N_0$ tolerate the cost of all original profiles, since $a/R^{1/3}$ and $R^{o(1)}\sqrt B$ are both $o(N_0)$.

The positive estimates (5) and (16) use the [analytic cycle bound](../third-row/Cycles.md#2-the-estimate-with-an-analytic-array) as applied in [Repeated factors, Section 4](../repeated-sites/Repeated.md#4-a-positive-sum-with-few-factors). The two choices of numbers of levels lead to Poisson costs with leading coefficients 5 and 7, respectively. In (5) the fixed occupancy cutoff is enough since $M/\log M\to\infty$. In (16) the degree itself bounds occupancy.

## Completion and budgets

1. In Lemma 5 a large multiplicity is obtained before any rectangles are added. The [PRV theorem as stated by Montagard, Pasquier and Ressayre](https://math.univ-lyon1.fr/~ressayre/PDFs/prv_MPR.pdf#page=2) supplies a constituent in each copy. All the newly added exterior degrees are even. Distinct levels separate the groups.
2. The maximum-degree constraint is necessary for the even-subset construction. In (13) the crossing count takes account of parity in both blocks. A cut with one vertex in its second block can force many crossings even when the first block alone is balanced. Section 6.3 uses (7) for the whole list. Lemma 5 has a separate margin from the size of $\rho$ and the $o(a)$ boxes used for the high multiplicity.
3. In Lemma 6 one has $\phi\subseteq\nu$. A height bound alone would not preserve $v_l$. The skew path bound records only moves outside $\theta$, and $t_0M=o(N_0M)$. In (iv) the same displaced rows enlarge each side by at most $t_0=o(a/M)$.
4. Reservation sorts by cost per box. Charging the whole overshoot to the small row budget would be invalid. The final factor has its own level. All shifted and newly assigned pairs are disjoint from levels through $3P$. The extra cost $O(B/R^{1/4})+O(aP)$ is $o(B/R^{1/6})$. The final occupied count is at most $(1-28\delta)a+o(a)$ in (ii), and at most $(1-11\delta/4)a+o(a)$ in (iv).
5. In (ii) and (iv) one reference profile per term suffices. Bounding each term by the full positive sum and counting all terms incurs only the costs stated in the draft. Case (i) retains the separate many-output argument of the earlier draft.

## Limits

The [finite checks](README.md#what-the-tests-check) test exact identities and arithmetic in small or synthetic inputs. They cannot test eventual uniformity or establish the asymptotic onset. The new hypotheses leave unbalanced column lists, concentrations in the first $l$ columns above the cutoff, and unbounded $p/a$ outside this argument. Earlier arguments still apply where their own hypotheses hold.
