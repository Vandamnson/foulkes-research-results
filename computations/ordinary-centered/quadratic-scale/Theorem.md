# Where a failure at growing height would have to occur

Local research draft for independent review, 16 December 2026. Use characteristic zero and write $S=[s_\lambda]h_a[h_b]$, $T=[s_\lambda]h_b[h_a]$ for a partition of $ab$ with $a\le b$. Put $m=\lambda_2$, $k=\lambda_3$, using zero for missing entries.

## 1. Claim

**Reduction for review.** On any sequence of failures $S>T$ with $a\to\infty$ and $\ell(\lambda)=a^{o(1)}$, we must have
\[
       b=a^{1+o(1)},\qquad m=a^{2+o(1)},\qquad k=a^{1+o(1)}.          \tag{1}
\]
Equivalently, for any fixed $\epsilon>0$ there are $\kappa>0$ and an onset such that the ordinary comparison holds eventually at height $\le a^\kappa$ if any of the three logarithmic exponents differs from the stated value by at least $\epsilon$, including zero parts. The equivalence uses failures with $\kappa=1/j$ and onset $j$ in one direction and the definition of subpower growth in the other.

In addition, at the real homogeneous saddle of [Homogeneous](Homogeneous.md) we must have
\[
                  (1-z)^{-1}\ge a^\eta                              \tag{2}
\]
eventually for some $\eta>0$ along the sequence. In particular the target count is close to the singularity from the pure first letter. The exponent in (2) need not be uniform across sequences.

## 2. Direct ranges

Work on a sequence of failures with subpower height. We have $b>a$. We may assume $b<a^2$ by the [quadratic result, for example Peng, Theorem 1.2](https://hexagonmath.org/pdf/2612.00293v2#page=1). By [the subquadratic comparison](../growing-height/Theorem.md), $m\ge a^{2-o(1)}$. Also $k\ge a^{1-o(1)}$, since otherwise on a subsequence $k\le a^{1-\epsilon}$ would give
\[
           \sum_{i>2}\lambda_i\le a^{1-\epsilon+o(1)}
                                  =o(\min(a,\sqrt m)).
\]
Apply the [two-row bound](../binary-asymptotics/Connected.md) there.

If $b=a^{1+o(1)}$ we now have $m=a^{2+o(1)}$ by the area. If $k\ge a^{1+\epsilon}$ on a subsequence the [homogeneous comparison](Comparison.md) proves strict comparison. Thus (1) follows once larger gaps have been treated.

## 3. Reduction by rectangles for large gaps

Suppose on a subsequence that $b\ge a^{1+\epsilon}$ for fixed $0<\epsilon<1$. By [Peng, finite marker criterion, Lemma 2.1](https://hexagonmath.org/pdf/2612.01518v1#page=3),
\[
        \sum_{i\ge3}\lambda_i>b-a,\qquad
                        k\ge a^{1+\epsilon-o(1)}.                  \tag{3}
\]
Put $h=\ell(\lambda)$, $K=\lceil(h+\log a)^2\rceil$. For every $1\le j\le h$ the rectangle $((2a^2)^j)$ occurs in $h_{2ja}[h_a]$ eventually. For $j\ge3$ this follows from (3) of [Comparison](Comparison.md) at height $j$ and count $2ja=a^{1+o(1)}$, with $\epsilon=1/2$ there. This is uniform by taking any sequence of exceptional indices. At $j=1$ it is immediate, and at $j=2$ use the quartic binary invariant in [Blocks, Section 1](../arbitrary-leading-rows/Blocks.md). Multiplication by a nonzero highest vector in the symmetric algebra on $\operatorname{Sym}^a V$ preserves linear independence and adds its weight.

At every gap $g_i=\lambda_i-\lambda_{i+1}$ at least $2K a^2$, retain $2K a^2$ plus the least nonnegative residue of $g_i$ modulo $2a^2$. Leave smaller gaps unchanged. Some gap is changed since $ab=\sum i g_i$ and $K h^2=a^{o(1)}$. Reconstruct a label $\gamma$ from the retained gaps. Its area is $na$, since each deletion is a sum of the rectangles just proved to occur. Moreover
\[
       2Ka\le n\le 2(K+1)h^2 a,\quad
       \gamma_2=a^{2+o(1)},\quad \gamma_3\ge a^{1+\epsilon-o(1)}.
\]
Indeed each row is either unchanged or at least $2Ka^2$ and $\gamma_2\le na$. Now $n=a^{1+o(1)}$, so the last part of Comparison gives
\[
 T\ge [s_\gamma]h_n[h_a]\ge
              \exp\{(\epsilon/2-o(1)) n\log a\}.
\]
The source is at most the dimension of $(\operatorname{Sym}^b\mathbb C^h)^{\otimes a}$, bounded by $\exp(O(ha\log a))$ since $b<a^2$. As $K/h\to\infty$ this is impossible. This proves (1) for all gaps.

## 4. Count restriction

On sequences as in (1), [Comparison](Comparison.md) excludes $z\to0$. Thus a failure sequence has $z$ bounded below by a positive constant. If (2) fails there is a subsequence with $(1-z)^{-1}=a^{o(1)}$. The [interval estimate](Interval.md) excludes that subsequence. This proves (2).

This is a restriction on possible failures. Neither the unrestricted conjecture nor all labels in (1) are settled by this reduction.

