# Internal review

This is a self-review of the [comparison](Proof.md) and the changes to its [predecessor](../sliding-window/REVIEW.md). Independent review of these arguments, the earlier reductions, the harmonic realization, moment padding and interpolation is pending. No formal verification is claimed.

## Reduction and shifts

* Failure of a uniform positive allowance with eventual onset produces a sequence with cost $o(a)$. At $g>L$ the earlier result already uses the desired interval. This leaves just finitely many fixed gaps, with $b/a\to1$. The reduction by disjoint transfer is needed even for $t=1$.
* The old degree of a commuting initial site is $i-l$. Strictly positive mean old degree forces $\sum\tau_i>l$. This both excludes $k\le l+1$ and supplies a higher block for the last padding step when an old degree there is one.
* At a tight set the shift is changed before any use of a positive target degree. Both matrix degrees after the shift agree with the earlier formulas. At the minimum $j=l+2,g=2$ they start at three on the target and one on the source. The old rank test gives $t\ge j$ in that case.
* In the strict case $k=d+4,h=d+3$ is excluded by the full-set test, ensuring the required exterior sizes are present. At $k=d+4,h=d+2$ the last exterior power may be the full one, but the pivot power is still intermediate.

## Site count and equations

* The twist acts on the core group of the model for the target at every site. It commutes with the site-preserving equations in the sense that their covariance is unchanged. Untwisting a solution in site count $b$ therefore recovers the original label. At $p=a$ the untwisted trace difference cannot force that count. In the twisted equation the coefficient $f(d+1)-d$ is positive even at $d=0$.
* In the preliminary quotient all size-$h-1$ pure exterior sites are included in the reserved list. This kills both unwanted terms at the first additions and the deficit replacements. The optional omission is at size $h+1$, outside the last minor. One must use the total number of pure exterior factors for the order projection. All last derivatives in a surviving term remove such factors, so the preliminary coefficient test works even with the omission.
* On the chart, the coordinate choices are made on the full matrices and reused for every later index. The count compares all copies of a given later representation at the same initial degree. It permits changing the initial basis in the embedding. The proof recovers equivariance under the initial groups by taking their span and then lifting degree by degree.
* The scalar character is checked on the entire finite kernel. Both signs of $zw$ occur and suffice for the parity test. The twist does not create a new ordinary comparison map.

## Stabilizers and dimensions

The root argument needs variation in every position and the same parity on all supports. Choosing a larger or equal omitting set permits exchanges at fixed sizes. In the other order, deleting two from the containing set stays above the minimum. The possible fourfold charge within a class of four cannot coincide with a replacement charge. A negative allowed set may be smaller than all occupied sets, in which case it still contributes a transverse direction. The proof does not require a negative set at an occupied size.

At $f=3$ the nonscalar core test uses a strict improvement for three distinct eigenvalues. For nonscalar row matrices the graph bound measures the size of the actual conjugacy class, including repeated eigenvalues. The dimension gain and transverse bounds both include $f=3,k=4$, as illustrated by [the gap two family](Proof.md#6-the-smallest-dimensions-at-gap-two).

## Remaining scope

The interval widths and the number of omitted rows must stay fixed. At gap one with a reference below $b$ the minimum supported target degree can be one. The two-position deletion may then leave the available sizes. The proof also uses the presence of a suitable intermediate exterior power, enough new copies and regularity at the last padding step. These points need separate arguments at that gap. The finite tests do not establish the general inequalities or an effective onset.
