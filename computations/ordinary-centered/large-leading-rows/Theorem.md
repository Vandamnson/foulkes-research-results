# Two large leading rows, a growing gap and growing lower changes

Local proof draft for independent review, 15 December 2026. All ordinary multiplicities are in characteristic zero. No numerical onset is asserted.

## 1. Statement

For $b=a+q>a$ and $\lambda\vdash ab$ of height at most $a$, append zeros to make $a$ parts and write
\[
             S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
\]
The common length below can vary with the data.

**Theorem A for review.** For fixed $r\ge2$, $\delta>0$ and $C>1$ there exist $\gamma>0$ and $a_0$ such that
\[
 \begin{gathered}
   a\ge a_0,\qquad a<b\le C a,\qquad \lambda_2\ge\delta ab,\\
   \text{some integer } c\ge0\text{ satisfies}\qquad
            qc+\sum_{i>r}|\lambda_i-c|\le\gamma a
 \end{gathered}
 \qquad\Longrightarrow\qquad S\le T.                               \tag{1}
\]
There is no restriction on the other $r-2$ leading rows. At $c=0$ the gap may be proportional to $a$. At positive $c$ it enters through $qc$. For example, for $q=\lfloor\sqrt a\rfloor$ and $c=1$, one can have a third row of order $a$, another $\lfloor a^{4/5}\rfloor$ rows of length two, the same number of zeros, and a remaining block of ones. Both leading rows can have positive limiting area fractions, including the boundary in Section 3.

**Theorem B for review.** Suppose $a\to\infty$ and $d\ge2$ is fixed. For some $c\ge0$ write
\[
 \begin{aligned}
 \Lambda_i&=\lambda_{i+1}-c\quad(0\le i\le d),\qquad
 P=\prod_{i=1}^d\max(1,\Lambda_i/b),\\
 m&=qc+\sum_{i>d+1}|\lambda_i-c|=o(b),\qquad
                             \liminf\Lambda_d/b>0 .
 \end{aligned}
\]
If $P/b\to\infty$, then $T>0$ eventually and $S/T\to0$. There is no assumption on $\lambda_2/(ab)$ or on $b/a$. With $P\asymp b$ the eventual comparison also follows along convergent subsequences satisfying the interior equations (1) of [Target](Target.md). In that case $T>0$ eventually, and the ratio tends to zero if $q\to\infty$ or $c\ge1$ throughout. For fixed $q$ and $c=0$ the ratio has the strictly subunit limit in [Comparison, (5)](Comparison.md).

These results use ordinary coefficient comparisons only. They do not assert injectivity of any prescribed map.

## 2. Proof of Theorem B

Take limits of scales, proportions, sign and aspect ratio on subsequences as in [Target](Target.md). There is always an interior solution for $P/b\to\infty$. In either stated setting, formula (3) of Target gives the positive target asymptotic after exact extraction of the two smaller labels. Apply [Comparison](Comparison.md), distinguishing $q=o(b)$ from $q/b$ with positive limit. For $c=0$ when the cap cost has a nonvanishing limit per layer, the sign follows from [the interval inequality](Interval.md). Every sequence contradicting the asserted inequality or decay would have a further subsequence covered by these estimates.

We also use the proof of Theorem B at $d=1$ for $c>0$ when there is an interior solution. All steps of Target and Section 1 of Comparison apply in this dimension. Only the strict interval inequalities for $c=0$ require an additional secondary direction.

## 3. Proof of Theorem A

If the assertion fails, take a sequence with $a\to\infty$, fixed $r,\delta,C$ and $qc+\sum_{i>r}|\lambda_i-c|=o(a)$, by testing $\gamma=1/j$, $a_0=j$. In particular $c=o(a)$. Pass to subsequences with $c$ always zero, positive even, or odd. Take limits in $[0,\infty]$ of the first $r$ row changes divided by $b$ and limits of their fractions of $ab$. Since deficits are at most $c$, all scaled limits are nonnegative. The rows with positive limits after division by $b$ form an initial block of $d+1$ rows, $1\le d<r$. All remaining absolute changes together are $o(b)$.

If $d=1$ and $c=0$, use [the binary comparison](../binary-asymptotics/Connected.md) with tail $\nu$ below the leading pair. Its large second row range needs $|\nu|\le\epsilon\min(a,\sqrt{\lambda_2})$, which follows from $|\nu|=o(a)$ and $\lambda_2\ge\delta ab$. Here $b\le Ca$ so only the argument with $b\le a^2$ is needed. For $d=1$ and odd $c$ use [the binary estimate at odd common length](../retained-sites/Theorem.md), since $qc+\sum_{i\ge3}|\lambda_i-c|=o(a)$.

For the other cases $P\gtrsim b$ because the second row has positive area and $b=O(a)$. If $P/b\to\infty$ then $d\ge2$, and Theorem B applies. Otherwise take $P\asymp b$ on a subsequence. Exactly two rows have positive limiting area and every remaining main row has a change of order $a$. For even $c$, including zero, the interior solution exists by [Target, Section 1](Target.md). Theorem B and the indicated $d=1$ extension give the result.

It remains to take odd $c$, $d\ge2$, $q=o(a)$ and $P\asymp b$. Let $t_i$ be the limiting positive changes divided by $a$ in rows three through $d+1$ and $x=\lim\Lambda_1/a^2$. Put
\[
 E(t)=\min\left\{\frac12\sum_I z_I^2:
             z_I\ge0,\ \sum z_I=1,\ \sum I z_I=t\right\},
                   \qquad I\in\mathbb N^{d-1}.
\]
For $x>E(t)$ the interior solution exists as explained in [Boundary, Section 1](Boundary.md), and Theorem B applies. For $x<E(t)$ both coefficients eventually vanish by the same section. For $x=E(t)$ [Boundary](Boundary.md) and [Hooks](Hooks.md) compare all the signed assignments with their associated target copies, including the case of equal tops at $c=1$. Thus no sequence of failures remains, proving (1).

The argument gives no general reduction to partitions satisfying (1). In particular a staircase of height proportional to $a$ need not have either a large second row or a small sum of absolute changes. The unrestricted conjecture remains open here.

