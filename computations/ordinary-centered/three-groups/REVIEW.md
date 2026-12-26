# Internal review

Self-review of the [main draft](Proof.md), [three-group lemma](Three.md) and [odd-width calculation](Odd.md). Independent review and formal verification remain pending.

## 1. Where the small dimension matters

The coalesced first list must avoid an accidental zero caused by proportional columns after one deletion. Its adjacent first exponents guarantee greatest common divisor one after every deletion. Even at $N=5$ the adjustment is possible when one value occurs $N-1$ times, since two copies remain after the change. The largest possible new exponent obeys $M\le a/5+6/5\le a/4$ for $a\ge24$. The [older counterexample to an unadjusted list](../bounded-exceptions/Monomials.md#5-why-an-unadjusted-first-list-can-fail) explains this issue.

For three groups the adjacent-order argument must be applied to all three choices of the initial pair. If a pair lacks enough letters of one kind, the proof uses all of those letters before drawing on the third group. In the greedy construction two positions are held out of the complement. Only the unreserved positions are individually known to exceed the final unused capacity. The middle-pair bound controls the sum of the remaining group. If the middle-pair bound fails, a separate test uses the excess of second letters in that pair. The third position in this case may have degree below the requested reduction order. The proof only needs it for an order-one operation.

For the first variation the common outside group has only two positions at dimension five. They may each have degree $M-2$, below the maximum possible order $M-1$. The position $h$ with $v_h>0$ saves one from this order. The separate nonvanishing test on the variation itself uses two groups of at least two each. The larger code checks in [torus.txt](torus.txt) comprise 72,050 lists at $a\ge24$. The [two-projection calculation](variation.txt) checks 8,032 inputs including 333 with full outside support.

One can use the earlier [splitting lemma](../split-quadratic/Split.md) only after revisiting its rank hypothesis. At $r=a-5$ two disjoint sets of edges still exist because $h_2+h_3\ge5$ gives $h_2\ge3$ for strict length three, and $h_2\ge5$ in strict length two. This uses $(a-1)/2\ge6$, available for $a\ge25$ odd.

## 2. Width and parity

At reference $b$, the actual moved mass is $b+t-\delta$, including every unit deficit. At even $b$ the constants use the exact $u,p,L$ of [the earlier repeated-parts proof](../repeated-parts/Window.md#2-the-range-requiring-a-proof). When $t=3,\delta=0$, that proof needs the profile bound $J\ge44L=1320$. At $b=1318$ the actual value is $1321$. The other five combinations have more room. Using the unspecialized statement of the earlier theorem would only give even $b\ge1542$. The finite substitution here changes how its profile bounds are reached. The estimators $t,k$ for the number and size of parts in that earlier argument are local to it.

For odd $b$ the label parameters $t,p,\delta,\theta$ are kept fixed while $b$ grows by two. The reference $c=b+1$ therefore changes too. The site differences stay one and two, and the two small labels stay fixed. The harmonic product is on disjoint sites in the symmetric algebra, so it proves monotonicity of the full source and target multiplicities separately. The nonzero ground multipliers have powers two in the first letter or the binary determinant, respectively. A comparison at the first width alone would not suffice. We compare the initial target against an upper bound on the entire source sequence.

## 3. Arithmetic and interpretation

For the small widths, the two Schur methods agree on the 399 labels in [finite.txt](finite.txt). At dimension five, the 960 lists with $a=14$ are exhaustive up to permutations preserving the first exponents. Computing the projector diagonal detects nonvanishing because the weight monomials are orthogonal.

For $b\ge11$ and $1\le t\le3$, the parameter bound leaves 721 potential stable labels, with 375 positive source limits. The main witness calculation uses the alternating model at reference $b_0$. The second calculation uses the symmetric model at $b_0-1$. Their site differences, exponents, cycle signs and allowable empty sites differ. They share the power-sum and skew-Schur routines, so this is a consistency check with shared components. The separate stable-range check uses the actual source at a sufficient width. The calculations cover all enumerated labels and are conditional on the representation-theoretic identifications and the cited earlier bounds.

These are ordinary multiplicity results. No claim about the canonical map follows. The theorem excludes all odd-width failures with $\lambda_{a-1}\ge a$ and gives a finite residual range at even widths. It leaves shapes with smaller penultimate rows and the general range of gaps unresolved.
