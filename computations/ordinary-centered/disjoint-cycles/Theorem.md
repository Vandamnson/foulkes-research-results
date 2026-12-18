# An ordinary comparison allowing larger changes in the lower rows

Local proof draft for independent review, 15 December 2026. Work in characteristic zero. No numerical threshold is asserted.

## 1. Statement

Let $a\to\infty$, $b=a+q$, $q\ge1$, $\lambda\vdash ab$ of height at most $a$, padded to $a$ parts. Let $d\ge2$ be fixed, $c\ge0$ integral, and write
\[
 \begin{aligned}
 \mu_i&=\lambda_{i+1}-c\quad(1\le i\le d),\\
 R_i&=\max(1,\mu_i/a),\quad R=R_1,\qquad P=\prod_i R_i,\\
 m&=q(c+1)+\sum_{i=d+2}^a|\lambda_i-c|,\\
 S&=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
 \end{aligned}
\]
Assume $\liminf\mu_d/a>0$ and $\mu_1=o(a^2)$.

**Theorem for review.** The inequality $S\le T$ holds eventually under either of the following hypotheses.

1. $c$ is odd and $m=o(a^{1/(d+1)})$.
2. $P/a\to\infty$ and $m=o(a)$, for any $c$ including zero. In this case $T>0$ eventually and $S/T\to0$.

The second conclusion also holds when $P\asymp a$, $c$ is odd, the price inequality below holds, and $m=o(B)$ for the actual value of $B$ in [Bounds](Bounds.md). This last version presupposes $m=o(a)$ for the initial choice of radii.

For instance, take $c=0$, $d=2$, $j=\lfloor a^{4/5}\rfloor$, $q=j$, $l=\lfloor a^{8/5}\rfloor$ and
\[
                     \lambda=(ab-2l-j,l,l,1^j).
\]
Then $P/a\sim a^{1/5}$ and $m=2j$. At odd $c=1$ one may instead take $q=j=\lfloor a^{3/10}\rfloor$, $l=\lfloor a^{3/2}\rfloor$, with two rows of length $1+l$, then $j$ rows of length two and the remaining rows below of length one. Fill the first row from the area. These sequences are beyond the respective powers in [the previous calculation](../many-changes/Theorem.md).

## 2. Reduction to the integral

Below row $d+1$ let $\sigma$ be the positive differences from $c$ and $\beta$ the positive deficits put in decreasing order. Set
\[
 \eta=(c^q,\beta),\qquad p=|\sigma|,\quad e=|\beta|,\quad u=|\eta|=qc+e,
 \qquad f=a-c,\quad n=b-p-u .
\]
Drop zero parts. Thus $m=q+p+u$, $n\sim f\sim a$. The changes below row $d+1$ are each $o(a)$. Use the [mixed coefficient identity](../mixed-center/Mixed.md), specializing the distinguished first positive variable to one. Its exponent is determined by homogeneity. Formula (5) of [Subsets](Subsets.md) extracts the smaller labels exactly, retaining the site count variable.

Pass to subsequences with a limiting product ratio $P/a$. For odd $c$ and $P=o(a)$ the source is zero by the distinct site argument of [the previous calculation, Section 2](../many-changes/Theorem.md), which only needs $p+e=o(a)$. For odd $c$ and $P\asymp a$ we can assume
\[
             w\cdot\mu-\Omega_{n-1}(w)\ge(f+1)\min_i w_i
                        \qquad(w_i>0).                              \tag{1}
\]
Here $\Omega_k$ sums the cheapest $k$ distinct vectors in $\mathbb N^d$ at prices $w$, including the origin. Indeed if the necessary condition of [the finite cap test](../odd-cap/Cap.md) fails we already have $S\le T$. Otherwise $\mu_1/a\to\infty$ and $\sigma_1=o(a)$, taking $\sigma_1=0$ for the empty label. Thus the full greedy strip of length $f+1$ fits above $\sigma$. At most $p+u$ of the $b-1$ residual sites involve any smaller variables. The other sites give at least $n-1$ distinct main monomials under the residual budgets. This proves (1).

It remains to treat case I, odd $c$, $P\asymp a$ and (1), and case II, either sign and $P/a\to\infty$. In both cases [Bounds, Section 1](Bounds.md) gives $m=o(B)$ under the stated hypotheses.

## 3. Comparison

The target asymptotic (3) of [Saddle](Saddle.md) has a strictly positive leading term. The source upper estimate (4) there uses the same factor $\mathcal K$. Since a tableau of $\beta$ may be placed below the $q$ new rows filled first in row order, $f^\eta\ge f^\beta$. Thus $D_\beta/D_\eta\le m^{qc}$ with equality one for $c=0$. We obtain
\[
 \frac ST\le C\exp(o(q))\,e^{-q(c-1)\tau_*}
                       (C m/G)^{qc}\exp(C qc\,m/B).                 \tag{2}
\]
In I the adjusted count parameter $\tau_*$ is bounded below, $c\ge1$, and $m/G\to0$. All constant costs per added box are absorbed. In II, $e^{\tau_*}\asymp a/P\to0$ and $e^{\tau_*}G\asymp a$. Factoring out $e^{q\tau_*}$ leaves a power with exponent $qc$ and base $O(m/a)\to0$, or just one when $c=0$. This proves the comparison on the remaining subsequences and gives the ratio claim.

## 4. A uniform consequence

For each fixed $d$ and $\delta>0$ there exists $\gamma>0$ such that for all sufficiently large $a$ the following holds when $\mu_d\ge\delta a$ and $\mu_1\le\gamma a^2$.

* If $c$ is odd and $m\le\gamma a^{1/(d+1)}$, then $S\le T$.
* If $P\ge a/\gamma$ and $m\le\gamma a$, then $T>0$ and $2S\le T$.

Otherwise take successively $\gamma=1/j$ and failures at $a\ge j$, selecting one of the two alternatives on a subsequence. The resulting sequence contradicts the theorem. This is a non-effective statement. It permits some linear gaps and a linear number of exceptional rows in the second alternative.

