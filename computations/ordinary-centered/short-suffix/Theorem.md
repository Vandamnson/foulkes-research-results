# Ordinary Foulkes with many leading rows and a bounded number of remaining boxes

Local research draft for independent review, 16 December 2026. All multiplicities are in characteristic zero. Write
\[
       S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],
      \quad m=\lambda_2,\quad k=\lambda_3,\quad
               A=\min\{a,\sqrt{\max(a,m)}\}
\]
with zeros for missing parts.

**Theorem for review.** For each fixed $\delta>0$ there exist $\kappa>0$ and $a_0$ such that
\[
 \boxed{\quad b\ge a\ge a_0,\quad \lambda\vdash ab,\qquad
 \sum_{i>\lfloor a^\kappa\rfloor}\lambda_i\le a^{-\delta}\sqrt A
              \quad\Longrightarrow\quad S\le T .\quad}              \tag{1}
\]
The leading parts are unrestricted. The number of parts after the cut is constrained only by their total size. Neither the exponent $\kappa$ nor the threshold is made effective. This is a proposed extension of [the polynomial height draft](../polynomial-height/Theorem.md) and uses that series of local arguments. It needs independent review.

For all second rows, $a^{1/4-\delta}$ boxes after the cut suffice. When $m\ge a^2$ this becomes $a^{1/2-\delta}$. For example at $b=a+1$ let $h=\lceil\log a\rceil$ and $p=\lfloor a^{1/5}\rfloor$. Take $h$ rows of length $2a$, then $p$ rows of length one, and fill the first row to area $ab$. This instance has both an unbounded number of large rows and an explicit power of $a$ in its height. For fixed leading height [the earlier result](../arbitrary-leading-rows/Theorem.md) allows a larger total suffix. The point of (1) is simultaneous growth.

## Proof

We may decrease $\delta$ to have $0<\delta\le1/10$. Failure of (1) for this parameter gives a sequence with $\kappa=1/j$, $a_0=j$, $a\to\infty$ and $r=\lfloor a^{1/j}\rfloor=a^{o(1)}$ satisfying
\[
                 S>T,\qquad \sum_{i>r}\lambda_i\le a^{-\delta}\sqrt A.
\]
We may increase $r$ to at least three. Throughout one can take further subsequences.

1. The [differential identity](Dual.md) and [coefficient estimates](Extraction.md) permit splitting off an entire suffix as one Schur coefficient. A gap at a scale $U$ larger than the stated bound by $a^{\delta/2}$ leaves a subpower number of retained letters. The suffix size is at most $Ua^{o(1)}$ and its height is smaller than $U$ by a fixed power. At the relevant points the linear coefficient $B_0$ for that alphabet satisfies $B_0\ge A a^{-o(1)}$. Thus the error bound $a^{o(1)}|\nu|^2/B_0$ for using the linear term is small. The exact cross factors require separate control even when this holds.
2. If $m\le a^{2-\omega}$ for any fixed $\omega>0$ on a subsequence, [Strip](Strip.md) and [Shift](Shift.md) contradict the failure. The upper bound in Strip sums the possible suffix strips by a single inverse factor. In Shift the cancellation is performed before bounding either error.
3. [Regular](Regular.md) therefore gives $b=a^{1+o(1)},m=a^{2+o(1)},k=a^{1+o(1)}$ and a retained count saddle with $1-z\le a^{-\eta}$ for some fixed $\eta>0$. This uses a separate rectangle argument at large gaps.
4. [Pole](Pole.md) excludes these parameters by the interval estimate or a relative comparison of the two increments. If the scaled price $w$ does not satisfy $w=o(\log a)$ there is a subsequence with $w\ge c\log a$ for fixed $c>0$, so these alternatives suffice.

This proves (1) subject to the arguments cited. The unrestricted ordinary conjecture remains unresolved here. The proof has no implication for injectivity of any particular candidate map.

