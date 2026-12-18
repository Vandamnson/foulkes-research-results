# A proposed bound on the boxes below a growing set of leading rows

Local mathematical research draft, 16 December 2026. Independent review pending. Work in characteristic zero. For $\lambda\vdash ab$ and $b\ge a$ put
\[
    S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],
      \qquad m=\lambda_2,\quad k=\lambda_3,
        \qquad A=\min(a,\sqrt{\max(a,m)}).
\]
Missing parts are zero.

**Theorem for review.** For every fixed $\delta>0$ there are $\kappa>0$ and $a_0$ such that for all integers $b\ge a\ge a_0$,
\[
  \boxed{\qquad
       \sum_{i>\lfloor a^\kappa\rfloor}\lambda_i
                           \le a^{-\delta} A
                  \quad\Longrightarrow\quad S\le T .
         \qquad}                                                    \tag{1}
\]
The preceding local arguments are inputs to this draft. The constants are not made effective. The unrestricted ordinary Foulkes conjecture is still open in this work.

In particular $a^{1/2-\delta}$ boxes after the cut suffice for all second rows. For $m\ge a^2$, $a^{1-\delta}$ suffice. A bound $m\ge c a^2$ for any fixed $c>0$ permits the latter conclusion as well, by applying (1) with $\delta/2$ and adjusting the exponent and onset. The suffix may have a single column or any other shape of the permitted size.

The [scale refinement](Scale.md) raises this allowance when more of the leading rows are large. For example if the second through the $(1+\lceil\log a\rceil)$th rows equal $a+1$, the refinement allows $a^{1-\delta}$ boxes below a growing prefix for every fixed $\delta>0$.

For an example at quadratic second-row size, let $b=a+1$, $h=\lceil\log a\rceil$ and $p=\lfloor a^{9/10}\rfloor$. Take a second row of size $m=\lfloor a^2/4\rfloor$, followed by $h$ rows of size $a$, then $p$ ones. Fill the first row to area $ab$. This is eventually a partition. Apply (1) with $\delta=1/20$, since $h+2\le a^\kappa$ eventually and $p\le a^{-\delta}\sqrt m$. The example illustrates simultaneous growth of the number of unrestricted rows and the size of the remaining shape. The [earlier fixed-prefix bound](../arbitrary-leading-rows/Theorem.md) permits a constant multiple of $A$ for a fixed prefix.

## Proof

It suffices to take $0<\delta\le1/10$. A failure of (1) for this parameter gives a sequence of failures $S>T$ with $a\to\infty$ and a cut after $r=a^{o(1)}$ rows satisfying the bound. Indeed take $\kappa=1/j$ and $a_0=j$ and enlarge $r$ to at least three. The diagonal is equality, and $b\ge a^2$ is covered by [Peng, Theorem 1.2](https://hexagonmath.org/pdf/2612.00293v2#page=1). Take subsequences where needed.

The earlier [short-suffix estimate](../short-suffix/Theorem.md) had $\sqrt A$ in place of $A$. Its linear approximation to a site product discarded a log term bounded by $O(p^2/M)$ for suffix size $p$ and linear scale $M$. At the new cut that log can be large. The proof uses the following estimates to retain it.

1. [Factorization, (2)](Factorization.md) estimates the signed Schur coefficient relative to the product of the unsigned site coefficient and the separate Weyl factors, with only $p/M\le a^{-\epsilon}$ needed for the site interaction. The mixed difference bound in [Content](Content.md) absorbs the cost of choosing deletion sets. The proof allows colliding retained variables.
2. [Sites](Sites.md) puts the positive suffix coefficient $K_\nu$ into the saddle equations. Its logarithmic derivatives have a separate small factor for each distinct sparse coordinate. Its actual real value bounds the integrand globally up to a factor $\exp(a^{o(1)})$. [Stability](Stability.md) controls count tilts and degree changes.
3. If $m\le a^{2-\omega}$ for any fixed $\omega>0$ along a subsequence, [Strip](Strip.md) and [Shift](Shift.md) exclude it. The split is made at a gap on scale $A a^{-\delta/2}$. The retained letter count is subpower, and the full rank cost in the finite strip inequality remains affordable.
4. Otherwise $m\ge a^{2-o(1)}$. [Homogeneous](Homogeneous.md) and [Reduction](Reduction.md) force $b=a^{1+o(1)},m=a^{2+o(1)},k=a^{1+o(1)}$ and $1-z\le a^{-\eta}$ for a fixed $\eta>0$ at the retained target saddle. In this range one splits on scale $a^{1-\delta/2}$.
5. [Pole](Pole.md) gives the two relative increments near this singularity. The central count now includes the suffix. [Paths](Paths.md) excludes the last range using the interval inequality or multiplying the two sequences of ratios from the diagonal.

This proves (1) subject to the cited local arguments. The result concerns ordinary multiplicities and makes no claim about the kernel of a prescribed equivariant map.

