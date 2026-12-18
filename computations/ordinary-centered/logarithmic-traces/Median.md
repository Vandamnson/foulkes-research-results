# Comparing a typical interlacing child with a median deletion

Local research draft. This strengthens [Marked](Marked.md) by paying attention to the actual interlacing child. Write $b=r+1$, $H=\log b$. For a tail $\rho$ of size at most $r^2$ use its mean $\xi$, variance parameter $x$, normalized width $F$ and $w=x/F^2$. Let $X$ have the diagonal weight law in rank $r$, $p=\Pr(X_1>a)$ and $p_j=\Pr(X_i>a\ \text{for all }1\le i\le j)$ for an integer $a\ge\xi$.

**Proposition.** For each fixed $D>0$ there is a constant $A_D$ such that for sufficiently large $b$, if
\[
                      w\ge A_D H,\qquad a-\xi\le D\sqrt{xH},
\]
then for $0\le j\le 2H$,
\[
      1-C_D j^2 H^4 b^{-1/2}\ \le\ p_j/p^j\ \le\ 1 .               \tag{1}
\]
The upper bound uses the exact negative dependence in Section 3 of Marked. The lower bound uses uniform estimates away from exceptional interlacing edges. The coefficient of $\log b$ in the hypothesis can be large.

## 1. Tail probabilities near the cap

On every row reached after at most $2H+1$ ordinary interlacing steps, let the rank be $s$, mean $\zeta$ and variance $v$. Uniformly we have $s\sim r$, width at most $3F$, $|\zeta-\xi|\le C H F$ and $x/2\le v\le2x$. Indeed, interlacing gives the width and mean estimates and the argument of [Window, Section 2](Window.md) gives a variance change at most $C F^2$ per step, increasing $A_D$ as necessary. In particular the cap is within $(D+1)\sqrt{xH}$ of $\zeta$. Denote the one-coordinate upper tail on such a row by $Q(u)=\Pr(X_1>u)$ and set $\alpha=\sqrt{H/x}$. We need
\[
 \begin{split}
              Q(a)&\ge b^{-C_D},\\
              Q(a-d)&\le \exp(C_D\alpha d)\,Q(a)\quad(d=0,1,\ldots),\\
   \Pr(X_1=a-d)&\le C_D\alpha\,Q(a-d)\quad(0\le d\le H).
 \end{split}                                                       \tag{2}
\]
Rough probability ratios suffice for this estimate.

For detail, in the proof of [Levels, (2)–(3)](Levels.md) take deviations $|u|\le (D+6)\sqrt{xH}$ from $\zeta$. The normalized cross term is between $1/2$ and $2$ except on an event of probability $\le b^{-M-4}$ for any prescribed constant $M$, by [Transfer, (3)](Transfer.md) and $v/B_s^2\ge c A_D H$. Here $A_D$ may be taken large after choosing $M$. Thus in the recurrence there, the point masses are $\beta_u f_u+O(b^{-M})$ with $1/2\le\beta_u\le2$. The successive homogeneous ratios of the $f_u$ are between $\exp(\pm C(1+|u|)/x)$, since $|u|/x\le (D+6)/\sqrt{A_D}$ is small. There is a point within $2\sqrt v$ of the mean with mass at least $c/\sqrt v$ by Chebyshev and $v\gg1$. Over the indicated interval products of ratios and their inverses are at most $b^{C'_D}$, where $C'_D$ is independent of $M,A_D$ once $A_D$ is large. The number of steps is $O_D(b^2)$, using $\sqrt x\le C b$. Choose $M>3C'_D+20$ so that the accumulated additive error is negligible relative to the polynomial lower bound propagated from that point. This establishes the first line and also bounds successive $f_u$ ratios by $e^{\pm C_D\alpha}$.

At an integer threshold within $(D+3)\sqrt{xH}$ of the current mean, the next $\lfloor 1/\alpha\rfloor$ atoms are therefore each at least a fixed multiple of the threshold atom, using the $\beta_u$ only at the endpoints. Thus the threshold atom is at most $C_D\alpha$ times its strict upper tail. This gives the last line and the middle line up to $d\le\sqrt{xH}$ by iteration. Beyond that the first line suffices because $\alpha\sqrt{xH}=H$.

## 2. How many column heights change?

Consider a current row $\nu$ at rank $s$ and a dimension child $\mu$ at $s-1$. Put $m=\lceil s/2\rceil$, $c=\nu_m$, and let $\nu^0$ delete this particular part. Write $v'$ for the child variance and $d=|\nu|-|\mu|$. Call the edge good if
\[
            |s(v'-v)|\le H^3 v,\qquad |d-\zeta|\le H^2\sqrt v .
\]
The probability of a bad edge from any such parent is at most $e^{-c_0 H^2}$ for large $b$, by Transfer (3) and [Chain, (2)](../balanced-flags/Chain.md).

Write $e_i=\nu^0_i-\mu_i$ for $1\le i<s$. These are nonnegative for $i<m$ and nonpositive for $i\ge m$. On the former indices $\mu_i\ge c$, and on the latter $\mu_i\le c$. Consequently
\[
             \sum e_i^2\le
                    \sum(\nu_i-c)^2-\sum(\mu_i-c)^2 .
\]
The linear pair sum $R$ decreases as well, since deletion alone removes nonnegative terms and $R(\nu^0)-R(\mu)=\sum_i(s-2i)e_i\ge0$. The mean $\zeta'$ of $\mu$ satisfies $\zeta'-\zeta=(\zeta-d)/(s-1)$. Also $|\zeta-c|\le C\sqrt{s v}$ by the median property and the quadratic sum. On a good edge it follows that
\[
 \begin{split}
 \sum e_i^2
 &\le (s^2-1)v-((s-1)^2-1)v'
                       +s(\zeta-c)^2-(s-1)(\zeta'-c)^2\\
 &\le C s v H^3 . 
 \end{split}                                                       \tag{3}
\]
For the mean correction use the upper bound $(\zeta-c)^2+2|\zeta-c|\,|d-\zeta|$.

The intervals between $\nu^0_i$ and $\mu_i$ are contained in $[\nu_{i+1},\nu_i]$. They are disjoint up to endpoints. Above $c$, the drop in the uncentered sum of squares about $c$ is the integral of $2(u-c)$ over their union. If that union has length $U$, the integral is at least $U^2$, by comparison with $[c,c+U]$. Below $c$ the corresponding integral of $2(c-u)$ is at least $V^2$ if the length is $V$. As the deleted median contributes zero, (3) bounds $U^2+V^2$ by $C s v H^3$. Thus
\[
                     \sum |e_i|=U+V\le C \sqrt{s v}\, H^{3/2}.       \tag{4}
\]
By interlacing, a column of height $h$ in $\nu$ has height $h$ or $h-1$ in $\mu$. For $\nu^0$ the height is $h-\mathbf1_{h\ge m}$. The number of columns on which $\mu$ and $\nu^0$ differ is exactly $\sum|e_i|$ by counting boxes of their symmetric difference.

## 3. Coupling at one coordinate

For a good edge we claim that the strict tail probability on the child satisfies
\[
            Q_\mu(a)\ge(1-C_D H^4 b^{-1/2})Q_\nu(a).               \tag{5}
\]
Use the column Bernoulli representation in [Marked, Section 2](Marked.md). Sample child proportions on $s-1$ entries, insert an independent $y\sim\operatorname{Beta}(1,s-1)$ at index $m$ and multiply the other entries by $1-y$ to give the parent proportions. This gives the correct Dirichlet vectors by the normalized exponential construction. Couple the Bernoulli trials by one independent common uniform per column.

Fix any large constant $M_1$ depending only on $D$. Except with probability $O(b^{-M_1})$, every child proportion and $y$ is at most $C_{M_1}H/s$, and the sum of the first $m-1$ child proportions is at most $3/4$. The first bound is the beta tail and a union bound. For the second, the two independent sums of exponentials on the two sides of this split differ from their means by at most one fifth of the respective means except with probability $e^{-c s}$ by exponential Markov.

Condition on these proportions and on the success or failure of every child trial. The number of parent gains counts columns where a child failure becomes a success. Conditional on that information, gains are independent. For a column of height $h<m$ in $\nu$, the parent can gain only if the child has height $h-1$. The gain probability then is at most $C_{M_1} H/s$, since the increase of the success parameter is at most one child proportion and the failure probability is at least $1/4$. For $h\ge m$, writing $p'$ for the child success parameter, the parent parameter is at most $y+(1-y)p'$. Thus on each such failure the gain probability is at most $y$.

The number of columns with $h<m$ needing a gain trial is bounded by (4). For $h\ge m$ we also bound the number of child **failures**. Its expectation conditional on the proportions is at most
\[
        C_{M_1}(H/s)\sum_{h\ge m}(s-h)(\nu_h-\nu_{h+1})
                   \le C'_{M_1} H\sqrt{s v}
\]
using $\nu_{s+1}=0$. Indeed the sum equals $\sum_i(c-\nu_i)_+$ and the quadratic and median bounds suffice. The expected failure count uses at most $s-h$ missing child proportions at height $h$. By independence before conditioning on the individual outcomes, the count is at most $C''_{M_1}H(1+\sqrt{s v})$ except with probability $O(b^{-M_1})$, by the exponential moment at one for the sum of indicators.

Consequently, outside an exceptional set determined by the proportions and the child outcomes, the conditional gains are stochastically bounded by a common binomial variable $Z$ with
\[
       N=\lceil C_{M_1}\sqrt{s v}\,H^{3/2}\rceil
                   \ \text{trials and parameter}\ C_{M_1} H/s .
\]
It can be used independently of the child degree by conditional domination. Losses by the parent only help this upper bound. Hence by (2)
\[
  Q_\nu(a)\le \mathbb E Q_\mu(a-Z)+O(b^{-M_1})
       \le Q_\mu(a)\exp(C_D b^{-1/2}H^3)+O(b^{-M_1}).
\]
Here $e^{C_D\alpha}-1\le C_D'\alpha$ and $N(H/s)\alpha=O_{M_1}(s^{-1/2}H^3)$, with the factor $\sqrt v$ canceled. Choose $M_1$ larger than the polynomial exponent in (2) plus ten. This proves (5).

## 4. Multiplying the bounds

On a prefix of $i$ good edges the next high-coordinate probability is at least $p(1-C_D H^4 b^{-1/2})^i$. Requiring the next edge to be good as well costs at most $e^{-c_0 H^2}$ in absolute probability from each parent. Since $p\ge b^{-C_D}$, multiplying these lower bounds for $i=0,\ldots,j-1$ proves (1) for $j\ge2$. For $j=0,1$ it is immediate. Only probabilities on one edge are used to charge failures, so rare prefixes create no loss in the error estimate.

