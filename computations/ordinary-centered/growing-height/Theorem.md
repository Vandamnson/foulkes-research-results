# Ordinary Foulkes with a growing number of rows

Local research draft for independent review, 16 December 2026. All multiplicities are in characteristic zero. For $\lambda\vdash ab$, $b\ge a$, put
\[
 S=[s_\lambda]h_a[h_b],\quad T=[s_\lambda]h_b[h_a],
 \qquad (m,k)=(\lambda_2,\lambda_3)
\]
with missing rows zero.

## 1. Claim

**Theorem for review.** For each fixed $0<\delta\le1/10$ there exist $\kappa>0$ and $a_0$ such that if $a\ge a_0$ and $\ell(\lambda)\le a^\kappa$, then
\[
 \begin{aligned}
 m\le a^{2-\delta} &\quad\Longrightarrow\quad T\ge S,\\
 3a/2<m\le a^{2-\delta},\quad k\ge2,\quad b>a
   &\quad\Longrightarrow\quad T>S .
 \end{aligned}                                                       \tag{1}
\]
The bound on $b$ is just the indicated ordering. The later rows can have repeated parts and can occupy many different scales. Neither $\kappa$ nor the onset is explicit.

For example at $b=a+1$ take $\lfloor \log a\rfloor$ rows of length $\lfloor 4a/3\rfloor$ after the first, filling the first from the area. The strict conclusion applies. The number of boxes after any fixed leading block grows faster than $a$ here. With $m=\lfloor a^{3/2}\rfloor$ one may instead put $\lfloor(\log a)^2\rfloor$ rows of length $\lfloor a^{9/10}\rfloor$ after the second. Both examples have growing height.

It suffices to prove (1) on all sequences with $a\to\infty$ and $t=\ell(\lambda)-1=a^{o(1)}$ for $t\ge1$. Otherwise take failures with $\kappa=1/j$, $a_0=j$. In estimates below $a^{o(1)}$ denotes a subpower loss, closed under fixed powers and products. We keep costs of the form $\exp(a^{o(1)})$ separate. We first prove an auxiliary strict assertion in the range
\[
             a<m\le a^{2-\delta},\qquad k\ge a^\delta\sqrt m,
                            \qquad b>a .                           \tag{1a}
\]
The same argument works for every smaller fixed positive $\delta$. We complete the other ranges in Section 4.

## 2. Two increments

Let $\mu=(\lambda_2,\lambda_3,\ldots)$, $n=a+1$ and $D=m-n$. Throughout (1a) $D\ge0$ and $|\mu|+m=o(a^2)$. All first rows in $M_{u,f}=[s_{(uf-|\mu|,\mu)}]h_u[h_f]$ for $u,f\ge a$ are legal. We use the finite reductions of [Xuyang Peng, Asymptotic Foulkes' conjecture in every fixed dimension, Section 2.2 and Lemma 2.2](https://hexagonmath.org/pdf/2612.01518v1#page=5). They hold for each finite alphabet. The rank cost is retained below. The choice of a strip follows the method of [Section 6 of that preprint](https://hexagonmath.org/pdf/2612.01518v1#page=14).

Write $X=(X_1,\ldots,X_t)$, $W(X)=\prod_i(1-X_i)$, and
\[
 P_f(z,X)=\prod_{2\le|\alpha|\le f}(1-zX^\alpha)^{-1},
 \qquad P=P_\infty .
\]
Let $K=M_{n,a}-M_{a,a}$ and $T_j=M_{a,j}-M_{a,j-1}$. Increasing the site count is monotone by multiplication by a pure power. Hence
\[
 T-S\ge K-\sum_{a<j\le b} T_j .
\]
The $T_j$ are nonnegative and vanish for $j>m$. For a horizontal strip $\mu/\beta$ of size $j$, sum over the allowed $\beta$ to obtain the two bounds
\[
 T_j\le \sum_\beta [s_\beta]P(1,X),\qquad
 T_j\le \sum_\beta [z^{a-1}s_\beta]\,
 \frac{P(z,X)}{(1-z)\prod_i(1-zX_i)}.                               \tag{2}
\]
Indeed the highest degree on one site has coefficients in the translation invariants of the other $a-1$ sites, bounded by either the free algebra on the centered power sums of degrees at least two or all symmetric polynomials on those sites. Pieri gives (2).

If $v$ is integral with $1\le v\le n$, $\mu/\rho$ is a horizontal strip of size $n-v$ and $(v-1-t)a\ge|\mu|+m$, the cited finite lower bound gives
\[
                   K\ge [z^v s_\rho]\,W(X)P_a(z,X).                \tag{3}
\]

## 3. The comparison

Use the following choice at real $0\le u\le n$, with $\mu_{t+1}=0$,
\[
 \rho_i(u)=\max(\mu_{i+1},\min(\mu_i,D+u)).
\]
This deletes $n-u$ boxes in row order up to the capacities $\mu_i-\mu_{i+1}$. Each unit of additional deletion moves down the list as the cut decreases. For integral $u$ the deleted boxes form a horizontal strip.

Put $\tau=\delta/50$. [Choice](Choice.md) supplies an integer $v$ satisfying (3), real $z=e^{-\xi}\in(0,1)$ and $1>x_1>\cdots>x_t>0$. Use $\rho=\rho(v)$ and $p_i=-\log x_i$. At these radii [the coefficient estimate](Alternation.md) gives
\[
       [z^v s_\rho]\,W P_a
        \ \ge\ \exp(-a^{o(1)})\, P(z,x) z^{-v} x^{-\rho}.           \tag{4}
\]
For any strip in (2) the weighted cost of the deletion exceeds the cost at $v$ by at least $a^{20\tau}$ for all sufficiently large $a$. In detail, the cheapest deletion of size $j$ fills the same capacities in order since $p_i$ increases. Beyond $n-v$ it needs at least another $v$ boxes at indices with $\mu_{i+1}\le D+v$, hence $\rho_i\le D+v$. By Choice, their prices satisfy
\[
             v p_i\ge a^{-o(1)}\frac{v^2}{D+v}
                          \ge a^{20\tau}.                           \tag{5}
\]
Thus $x^{-\beta}\le x^{-\rho}\exp(-a^{20\tau})$. This uses the new rows left by the strip even when $m$ is just above $a$.

The series on the right in (2) are Schur-positive coefficientwise in their count variable. A copy of $s_\beta$ contributes at least $x^\beta$ at positive radii. There are at most $(m+1)^t$ strips and at most $m$ relevant values of $j$. Both costs have logarithm $a^{o(1)}$ at most.

* In the first case of Choice use (2) at $z=1$ and
\[
            \log P(1,x)-\log P(z,x)-v\xi\le a^{3\tau}.
\]
* In the second case $v=n$. Use the second bound in (2) at the selected $z$. The singleton and empty factors have log at most $a^{o(1)}$, and $z^{v-a+1}=z^2\le1$.

In each case $\sum T_j/K\le\exp(-a^{20\tau}+a^{3\tau}+a^{o(1)})$. This proves (1a).

## 4. Completion

The diagonal is equality. For $m\le a$ there is no increase of the inner degree from $a$ at fixed site count, by (2) or the first-row strip argument. The count can only increase the coefficient. At $a<m\le3a/2$ use (1a) for $k\ge a^\delta\sqrt m$. Otherwise the part below row two has size at most $tk=o(a)$, and the [finite cancellation argument for short second rows, Section 2](../binary-asymptotics/Growing-tails.md) applies as soon as this size is at most $a/4$.

Suppose $m>3a/2$ and $b>a$. For $k\le1$ there is equality by [column cancellation, Section 3](../binary-asymptotics/Growing-tails.md). Otherwise take any putative failures of strict comparison in this remaining range and pass to a subsequence on which $\log(k/\sqrt m)/\log a$ has a limit. A positive limit is excluded by (1a) with a smaller fixed parameter if necessary. For a nonpositive limit we have $k\le\sqrt m\,a^{o(1)}$. The [shifted singleton comparison](Singleton.md) proves strict comparison on this subsequence, a contradiction. Thus (1) holds. The use of subsequences still gives a single exponent and onset by the initial failure argument.

The argument controls ordinary multiplicities. It leaves open the unrestricted comparison, including the possibility of finite exceptions. The main new estimates to audit are the analytic division at collisions in [Short](Short.md) and [Alternation](Alternation.md).

