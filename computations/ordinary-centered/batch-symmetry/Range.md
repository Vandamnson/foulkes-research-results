# A comparison with more than a linear number of remaining boxes

Local mathematical research draft, 16 December 2026. Independent review pending. Work in characteristic zero. Write
\[
    \lambda=(ab-m-p,m,\nu)\vdash ab,\qquad
       p=|\nu|,\quad w=\nu_1,\quad s=\ell(\nu),
    \qquad S=[s_\lambda]h_a[h_b],\quad T=[s_\lambda]h_b[h_a].
\]
Missing parts are zero. All logarithms are natural.

**Theorem for review.** For every fixed $0<\epsilon<1/8$ there are $c_\epsilon>0$ and $a_\epsilon$ such that for all $b\ge a\ge a_\epsilon$ the hypotheses
\[
 \boxed{\quad
      a+\frac{s(s+1)}2\le m\le a^{2-2\epsilon},\qquad
          w\le a^{1-\epsilon},\qquad
              p\le c_\epsilon\,\frac{a\log a}{\log\log a}
       \quad}                                                       \tag{1}
\]
imply $T\ge S$. If $b>a$, $w\ge2$ and either $p\ge a/200$ or $m>a+s(s+1)/2$, then $T>S$.

Uniformly in this range, the difference satisfies
\[
           |T-S-L|\le o(1)L_{a+1},
\]
with $L$ as in [Theorem, (2)](Theorem.md). The relative error tends to zero as $a\to\infty$, also giving exact vanishing when the leading term is zero. There is no effective onset. The comparison at $w\le1$ follows from the exact binary cancellation.

For instance $s\le\sqrt a$ is sufficient for the height condition whenever $m\ge2a$ and $a$ is large. The width bound allows any fixed power below one after a suitable choice of $\epsilon$. The estimate applies uniformly in the gap and does not impose a rectangular shape.

## Proof

Apply [Theorem](Theorem.md) with the following changes.

1. Its Sections 2–4 require the upper bound $m\le a^{2-2\epsilon}$ and $s,w\le a^{1-\epsilon}$ at the exponent parameter of that proof. To allow for the factor $\sqrt 2$ in the height bound, use $\epsilon/2$ throughout those sections and in [Batches](Batches.md) and [Levels](Levels.md). Then $s\le\sqrt{2m}\le a^{1-\epsilon/2}$ eventually. In the scalar partition estimate of Section 3 replace $X\le2m$ by $X\le m+p\le 2a^{2-2\epsilon}$. The exponential saving still dominates all the polynomial factors at each order since $a/\sqrt{m+p}\ge a^\epsilon/\sqrt2$. No estimate there uses a lower bound on $m$ beyond $m\ge a$ after this substitution.
2. For $p\ge a/200$ use [Levels, Section 3](Levels.md) in place of the grade estimate in Section 1. This gives $L_{a+1}>0$ and
\[
             L_{a+1}\ge f^\nu
                  \exp(-C_\epsilon p\log\log a-o(a\log a)).
\]
The error in the exponent includes the final $O(a^{1-\epsilon/4}\log a)$ cost. For $p<a/200$ the large-count terms are absent, so the size of $L_{a+1}$ is irrelevant for the non-strict comparison. In the stated strict range, the one-generator-per-row argument in Section 1 works if at least two units remain. If only one unit remains and the remaining shape $\eta$ is nonempty, raise the level of its last row by one. This is a free slot. When $\eta$ is empty we have $s=1$, so the strict hypothesis $m>a+s(s+1)/2$ leaves at least two units.
3. Section 4 of Theorem gives an upper bound $f^\nu\exp(-\gamma_\epsilon a\log a/2)$ with $\gamma_\epsilon>0$, uniformly for $p\le a\log a/\log\log a$. Indeed the list count uses $p=o(a\log a)$ and the block projection bound is independent of $p$ in this range. Choose $c_\epsilon\le1$ small enough that $C_\epsilon c_\epsilon\le\gamma_\epsilon/4$. Thus the upper bound is $o(1)L_{a+1}$. The small-count terms have the same relative bound as in Section 3 there.

This proves (1). It concerns the ordinary multiplicity inequality only.

## A strict family with positive source

Let $a=4t^2$, $b=a+1$, $s=2t$, $w=2t\lceil\sqrt{\log a}\rceil$, $\nu=(w^s)$, and
\[
                 m=2a+w,\qquad p=a\lceil\sqrt{\log a}\rceil .
\]
For large positive integers $t$ the partition with first part $ab-m-p$ is legal. The ratio $p/a$ tends to infinity and $p\log\log a/(a\log a)\to0$. All the hypotheses of (1) hold eventually for any fixed $0<\epsilon<1/8$. Hence $T>S$.

The source is positive by an explicit highest vector. Use $a$ vector columns. Take the determinant in the first $s+2$ rows on the first $s+2$ columns to power $w$. Pair all $a$ columns and multiply by the determinant in the first two rows of each pair to power four. Each column currently has degree at most $w+4\le b$ eventually. Complete to degree $b$ with its first coordinate and sum over column permutations. Each term is highest with row weights $\lambda$, since the second weight is $w+4a/2=m$. The determinant powers are even and evaluation on distinct positive moment-curve parameters is positive. Thus $T>S>0$ for all sufficiently large members of this family. This argument uses the same construction as [the earlier example](../binary-absorption/Profile.md).

