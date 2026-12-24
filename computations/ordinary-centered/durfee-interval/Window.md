# A small interval of possible second rows

This is a consequence of [the growing-rank comparison](Interval.md). Fix the entries of a partition from row three down, leaving the two largest parts free. Under the hypotheses below, there is just one short interval of second parts to test, the same interval for every degree gap. As with the main argument, all assertions concern the ordinary characteristic-zero comparison and await independent review.

## 1. Statement

Write $\Lambda=\log a$, $C=10^{13}$ and $\rho=10\Lambda^{-1/4}$. Fix a nonincreasing list of nonnegative integers $\lambda_3,\ldots,\lambda_a$. For a positive integer $B$ and $b\ge a$ use
$$
                \lambda=(ab-B-\sum_{i=3}^a\lambda_i,B,\lambda_3,\ldots,\lambda_a)
$$
whenever this gives a partition. Let $S,T,D_k(r,d),R_k^*,\mathcal C_k$ have the meanings of [Section 1 of the main article](Interval.md#1-height-bounds-and-a-test-at-every-height).

Suppose $3\le k\le\Lambda^{1/5}$ and $D_k(r,d)\le a^{9/10}$ for nonnegative integers $r,d$ with either
$$
            r=0,\quad d\le a^{1/(10 C)}
             \qquad\text{or}\qquad
            d\le a^{1/(30 C^2)} .
$$
Put $U=R_k^*$. If $U>0$ put
$$
 B_*=\frac{U^2}{2}\inf_P\sum_v P(v)^2,\quad
   v\in\mathbb Z_{\ge0}^{k-2},\qquad
   \mathbb E_P v_i\le\lambda_i/U\quad(3\le i\le k),                            \tag{1}
$$
where $P$ runs over probability laws on the indicated vectors. The infimum is positive. Indeed at least half the mass lies in a fixed finite box by the first moment bounds, so Cauchy–Schwarz gives a positive lower bound. No parameter in (1) depends on $B$ or $b$.

**Theorem 1.** For all sufficiently large $a$, a failure $S>T$ requires $U>0$ and
$$
                \boxed{\quad e^{-3k\rho} B_*\le B\le e^{2k\rho} B_* .\quad}    \tag{2}
$$
In particular the ratio of the endpoints tends to one uniformly. For any $X\ge1$, at most $5k\rho X+1$ integers $B\in[1,X]$ can have a failure at **any** $b\ge a$ with the prescribed list. This is a bound on the number of candidates at large $a$. The numerical onset remains unknown.

The hypotheses apply, for example, if the square has side at most $\lfloor\Lambda^{1/5}\rfloor$, using this last integer for $k$ and $d$ with $r=0$. For the family of repeated long rows and ones in [the row-count argument](Frontier.md#4-equal-rows-and-the-location-of-the-transition), $U=H$ when $k=m+2$. In that case (1) evaluates to $H^2/(2D_m(q/H))$ by the explicit finite sum there.

## 2. A two-sided estimate

Write $F(s)$ for the infimum of the squared probability sum in (1) with $U$ changed to $s>0$, and $B_*(s)=s^2 F(s)/2$. Thus $B_*=B_*(U)$. For $0<c\le1$,
$$
           c^k B_*(s)\le B_*(cs)\le c^2 B_*(s).
                                                                                \tag{3}
$$
The upper bound uses the inclusion of feasible sets. For the lower bound, take any law allowed at $cs$, and retain independently each of its units with probability $c$. The resulting law is allowed at $s$. The sum of transition weights into each vector is $c^{-(k-2)}$, by [the binomial series calculation](Frontier.md#21-increasing-the-mass-in-one-additional-coordinate). Thus its squared probability sum is at most $c^{-(k-2)}$ times the old one by weighted Cauchy–Schwarz. Taking the infimum proves (3).

For any $s>0$ the fractional mass problem for $\mathcal C_k$ gives
$$
 \begin{aligned}
      \mathcal C_k\ge s&\ \Longrightarrow\ B\ge B_*(s)-s/2,\\
      \mathcal C_k<s&\ \Longrightarrow\ B\le B_*(s).
 \end{aligned}                                                               \tag{4}
$$
For the first implication take feasible weights of mass $s$, using [the finite maximizing weights](Frontier.md#2-two-finite-facts) and scaling them down if needed. Project off axis two and divide by $s$ to obtain $P$. Above each $v$ the cost on axis two is at least $(s^2P(v)^2-sP(v))/2$, by filling an initial segment with at most one fractional endpoint. Sum this bound. For the second implication, if $B>B_*(s)$ take a law within the strict gap of the infimum and use [the reverse filling estimate (7)](Interval.md#13-deducing-the-height-bounds).

## 3. Proof of the interval

On any sequence of failures, (6) of the main article holds, and (4) or (5) there applies with $\sigma=1/10$ and our $\rho$ if the margin holds. Indeed $k$ is smaller than both permitted rank bounds eventually. Therefore
$$
                 U>(1-\rho)\mathcal C_k\gtrsim a/\Lambda .
$$
To apply (4) above in the other direction take a maximizing odd $j$ for $U$. As in [Corollary 4](Interval.md#7-examples-and-the-remaining-boundary), $j\le r+d+O(1)=O(a^{4/5}\Lambda^5)$, and the distinct-site support condition for $S>0$ gives $U\le\mathcal C_k+kj$. Here $kj=o(\rho U)$. Consequently
$$
                   (1-\rho)U\le\mathcal C_k<U/(1-\rho).
$$
Together (3) and (4) imply
$$
         (1-\rho)^k B_*-U/2\le B\le (1-\rho)^{-k} B_* .
$$
Use $U\le a$, $B\gtrsim a^2/\Lambda^2$ from (6) there, and $-\log(1-\rho)\le2\rho$ eventually. Moving $U/2$ to the left costs at most $e^{k\rho}$ as a factor on $B$. This proves (2). If the intersection with $[1,X]$ is nonempty its length is at most $X(1-e^{-5k\rho})\le5k\rho X$. This proves the count. $\square$

No assertion here determines the sign within the interval. Its center involves a continuous optimization even when $B$ is integral. The [shell calculation](Shell.md) gives finite equalities and first differences on part of this remaining boundary.
