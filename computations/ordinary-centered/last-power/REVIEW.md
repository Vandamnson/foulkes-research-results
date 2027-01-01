# Internal review

Separate readings checked the last-power proof and its small-support count. The endpoint and first-difference programs were run in addition to the scalar verification. Independent review and formal verification are pending.

## Last-power argument

The coefficient extraction in [One](One.md) takes place before averaging the products of minors. It is valid to mark an excessive site, since the original functional kills the intersection of the kernels of those coefficient maps. In each minor a given site can occur at most once. This leaves at least $a+1-q=K+1$ marked singleton factors, and at the top residual degree every long column must contain the marked covector. The string inequality giving uniqueness holds even at $K=2$ in the stated range.

The ordinary support estimate uses $e+q+1\le n-1$ and $m+e\le K$ below the last power. At the last power there is no such support assumption. Restriction to $W$ is taken modulo $F_{K-1}(N)$, whose coordinate expressions all lift to $F_{K-1}(N+1)$. This permits a positive minimum number of occurrences of the second label in the filtered complement. With that positive count the covering tuple uses every outside label and the transposition has sign $(-1)^r$. The coefficient cannot satisfy (9) unless the displayed evaluation vanishes. The residual loss is covered by the quotient in scalar degree zero.

In the small supports the estimates can be negative for one Specht type in isolation. The parity count for the missing exclusions at $e=1$ and $e=2$ gives losses of at most one each. At support two, a sign copy for the two labels produces both the standard and the two-box column tail. The support relations can remove at most one standard copy when $\nu_2\le1$. For $K=5$ the resulting lower bound is $2b_+-\delta-\mathbf1_{\nu_2=0}$. For larger $K$ it is $2b_++b_--2\delta-\mathbf1_{\nu_2=0}$. Both are nonnegative by the two exchanged weights when $\nu_2\le1$ and by nonnegativity otherwise.

## First differences

For the two exact sequences in Section 3 of [the main proof](Proof.md), the first cohomology of the middle space vanishes under the legality estimate. The left spaces coincide. Subtracting cancels both their kernel dimensions and their first cohomology. The gluing calculation gives the entire marked space on the source quotient before invoking any lifting statement. At later steps the first gap is large enough for lifting on both sides.

## Reproduction

* The [scalar test](one.py) checks 1,005 parameter pairs, 357,095 extractions, 5,794 Specht comparisons and 12,972 combined estimates for one- or two-row transverse types.
* The [endpoint check](endpoints.py) verifies 742 adjacent labels. Its columns give $K,q,a$, number of labels, sums of the source and target coefficients, number checked directly and a minimum difference with a witnessing transverse partition. The 154 labels at $a\le7$ were also checked in the Schur recurrence.
* The [padding check](padding.py) verifies 2,110 differences by direct plethysm and compares the surplus before and after one added linear bracket. Six adjacent labels miss the usual first-cohomology vanishing estimate. At three of them the correction is nonzero. In this test the correction to the marked source dimension also agrees with the coefficient at $(B-1,B-1,\nu)$ in the diagonal plethysm. Formula (5) in the proof needs only equality of the two corrections.
