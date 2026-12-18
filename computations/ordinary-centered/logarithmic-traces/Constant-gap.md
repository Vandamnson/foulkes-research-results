# A first-row gap of constant standardized size

Research draft for review. Let $b$ be a global size parameter, $H=\log b$, $n,a\le b$, and let $\lambda=(L,\rho)$ be a partition of $an$ in at most $n$ parts. Put $r=n-1$, $\xi=|\rho|/r$, $G=a-\xi$, $x=v_r(\rho)$, $B=B_r(\rho)$, $w=x/B^2$ and $z=G/\sqrt x$. Write $D$ for the tail dimension at rank $r$ and $K,\chi$ for the balanced dimension and trace in the full label at rank $n$ as in [Separated](Separated.md).

**Theorem.** There is an absolute $Z$ such that, uniformly for large $b$, if
\[
                         w\ge H^{51},\qquad z\ge Z,                 \tag{1}
\]
then, for a permutation of support size $k\ge2$,
\[
  \frac{|\chi(\pi)|}K\le e^{-c k w/\log H},\qquad
  [s_\lambda]h_n[h_a]=(1+O(e^{-c'w/\log H}))K/n! .                \tag{2}
\]
Consequently the logarithm of $n![s_\lambda]h_n[h_a]/D$ equals $r f(z)+O(r/H^4)$ with $f$ from [Tilt](Tilt.md). At $n=b$, $a<b$, $\ell(\lambda)\le a$, one has
\[
                    T\ge b^{100(b-a)}S,\qquad T>0                 \tag{3}
\]
with $S=[s_\lambda]h_a[h_b]$ and $T=[s_\lambda]h_b[h_a]$.

## 1. One split and the tilted estimate for a large part

Use current variables $n,r,x,\xi,G$ and a possible width upper bound $F\ge B$ with $w=x/F^2$. Suppose $w\ge 40 H^{50}$, $G/\sqrt x\ge3$. Restrict to $m=\lfloor n/2\rfloor$ sites, so the new tail rank is $l=m-1$. Set $\sigma=\sqrt x$. In the tail dimension chain write $x_j,\xi_j$ for current tail statistics and use $u_j=(a-\xi_j)/\sigma$. Let $\mathcal V$ require $|x_j-x|\le x H^{-7}$ throughout this block. Its failure under balanced restriction has probability at most $\exp(-c n w/H^{14})$ by (3) of [Upper](Upper.md) and a union bound, since the inverse survival probability is at most $e^{C n}$ by Tilt.

On a path retained under (1) of Separated define a measure $R$ by multiplying the dimension mass by
\[
                            \exp(l f(u_l)-r f(u_r)),
\]
and include only paths in $\mathcal V$. The potential uses the extension below 1 of Tilt. The same definition applies to any shorter initial segment ending at $j$ instead of $l$. For all such segments the actual balanced probability measure on retained paths in $\mathcal V$ is at most
\[
                               e^{C n/H^4}\,R.                     \tag{4}
\]
In fact the density relative to dimension is the remaining survival probability divided by the initial one. Apply the upper bound of Tilt to the endpoint and its lower bound to the parent. The true standardized gap at the endpoint is $u_j\sigma/\sqrt{x_j}$, which changes $f$ by at most $C H^{-7}$ since $|u f'(u)|$ is bounded. A child has width at most $3F$ by interlacing, so the margin in $w$ permits these applications.

Fix a real $\tau$ and define
\[
       M_\nu(\tau)=\mathbb E_\nu e^{\tau(X-\xi)}
\]
on each tail row $\nu$, using one weight coordinate and the original mean of this block. Under $R$,
\[
                      \int M_{\nu_l}(\tau)\,dR
                          \le e^{C n/H^6} M_\rho(\tau).             \tag{5}
\]
To see this for one step, bound the potential increment by (5) of Tilt. The step is then bounded above by ordinary branching with multiplier
\[
          \mathbf1_{d\le a}\exp\{\beta(u_j)(d-\xi_j)/\sigma-f(u_j)\}.
\]
Drop the other retention conditions on the new row in this upper bound. Evaluating $M$ on the child amounts to testing a **second** coordinate $d'$ of the same weight by $e^{\tau(d'-\xi)}$. By exchangeability branch away $d'$ first. On every resulting interlacing label the expected displayed multiplier on the remaining coordinate is at most $1+C H^{-6}$ by the sibling estimate (4) and inequality (2) of Tilt. This uses $\xi_j$ in the multiplier even after the exchange. Positivity allows the bound to be multiplied by $e^{\tau(d'-\xi)}$ for either sign of $\tau$. Iterating gives (5).

For $0<\eta\le1/4$, the proof of (3) of [Double-log](Double-log.md) with (5) in place of the ordinary moment identity yields
\[
 \Pr_{\rm bal}(\mathcal V,\ B_l>(1+\eta)F,\ |\xi_l-\xi|\le\eta\sigma)
       \le C\exp(-c n\eta^2+C w/\eta+C n/H^4).                     \tag{6}
\]
Explicitly take $e^{|\tau|}-1=(1-\eta/4)/F$. On the indicated upper or lower extreme the matching moment is at least $\exp(c l\eta^2-C-\eta\sqrt w)$ by the conditional Jensen calculation of Chain. The original moment is at most $\exp(C w/\eta)$. Combine (4)–(5).

## 2. The mean under the tilted comparison

For $H^{-1}\le\eta\le1/4$ the probability of leaving $|\xi_j-\xi|\le \eta\sigma$ at some rank of the block, while satisfying $\mathcal V$, is at most
\[
                            C e^{-c n\eta^2+C n/H^4}               \tag{7}
\]
under the balanced law. Stop at the first mean exit. Before this step $u_j\ge2$. The bound on a potential increment in Section 1 dominates the $R$ transition by the tilted probability transition of Tilt times $1+C H^{-6}$, by (4) there. This is true also for the step making the exit. Formula (4) here compares the actual law at each possible stopping rank, so the sum over disjoint first exits is bounded by $e^{C n/H^4}$ times the tilted exit probability. One may stop the tilted law also at variance exit, since only first mean exits still in the variance window are counted.

Under the tilted transition the increment of $u_j$ is $Y/(j-1)$ with $|\mathbb E Y|\le C H^{-6}$ and $\mathbb E e^{|Y|}\le C$ by Tilt. Thus the sum of absolute drifts up to the stop is $O(H^{-6})$ and the sum of the conditional centered logarithmic moments is at most $C t^2/n$ for $|t|\le c n$, by the exponential Taylor remainder at a parameter of modulus at most $1/2$. Exponentiate the stopped centered sum with both signs at $|t|=c_0 n\eta$ and use Markov's inequality to prove (7).

## 3. Terminal traces

Suppose $n\le\theta k w$ with $\theta$ a large fixed constant. There is a constant $Z_\theta$ such that for $z\ge Z_\theta$ and $w\ge40H^{50}$ the conclusion $|\chi|/K\le e^{-c_\theta k w/\log H}$ holds. We use the proof in Section 3 of Separated with two changes.

First $p=\Pr(X>a)$ can be made at most any prescribed small constant by taking $Z_\theta$ large, by the coordinate variance bound. Also $K/D\ge e^{-\epsilon n}$ for any prescribed fixed $\epsilon>0$ by (1) of Tilt and $f(z)\to0$. The subsets of size at most $n/4$ in that proof cost in absolute trace divided by $D$ at most
\[
                e^{np}(1+C H)^k e^{-c k w}+2^{n+1}e^{-c n w}.
\]
After division by $K/D$ this is at most $e^{-c' k w}$ by choosing $p,\epsilon$ sufficiently small in terms of $\theta$.

For larger subsets the dimension bound costs $2^n p^{n/4}$ in total. For $k\ge4$ the Fourier bound there costs at most $2^n(C H)^n e^{-c k w}$. Take the geometric mean with weight $\alpha/\log H$ on the latter bound and the rest on the former, where $\alpha>0$ is a small fixed number. By decreasing the allowed $p$ this gives $e^{-2n-c'\, k w/\log H}$, which permits division by $K/D$. If $k=2,3$, the dimension bound alone suffices since $w\le C n$. This proves the terminal assertion.

## 4. Iteration

At a nonterminal rank $n>\theta k w$, take
\[
                \eta=D_0(H^{-1}+\sqrt{k w/n}+(w/n)^{1/3})
\]
and retain the outcomes in $\mathcal V$ with mean deviation at most $\eta\sigma$ and width at most $(1+\eta)F$. First choose $D_0$ large enough in (6)–(7), then choose $\theta$ sufficiently large that $\eta\le 1/5$ at all nonterminal ranks for large $H$. The discarded balanced probability is at most $e^{-c n\eta^2}\le e^{-c' k w}$. The variance exit exponent also suffices, since $w\ge40H^{50}$. Use the new width bound $F'=(1+\eta)F$ and continue with all moved sites retained.

As in Double-log, the ratio $w/n$ grows by a factor at least $6/5$ at each such split. Here the successive $w$ ratio is at least $(1-H^{-7})/(1+\eta)^2$. Over the at most $2H$ splitting ranks, $\sum\eta$ is bounded by an absolute constant since $k w/n\le1/\theta$ and the two nonconstant terms sum geometrically. Relative variance variation is $O(H^{-6})$ over the whole process. Thus $F$ stays within an absolute factor of its starting value, $w$ stays at least a fixed multiple of its starting value, and $|\xi-\xi_{\rm initial}|\le C\sigma_{\rm initial}$. With $Z$ sufficiently large in (1), every prefix therefore has standardized gap at least $\max(3,Z_\theta)$ and $w\ge40H^{50}$ for large $H$. This justifies the induction. Applying the exact successive expectation identity of Separated, using the terminal estimate and summing the discarded masses proves (2).

## 5. Ordinary comparison

Use Section 2 of [Changing-rank](Changing-rank.md), with (2) of the present note for both orientations when both are needed. If $G>C_0\sqrt{xH}$ there, Window applies. Otherwise the cases with dimension gain at least $c b w$ pay even for $K/D\ge e^{-C b}$ by Tilt. In the remaining cases $a>2b/3$, $x/2\le x_l\le C x$ and $B_l\le C B$ at $l=a-1$. The source gap is at least $G$. To apply the trace estimate at both ranks one needs $w_l\ge c H^{51}$ and $z_l\ge c Z$. The trace proof works for any fixed positive prefactor on $H^{51}$, since it uses the spare power against $40 H^{50}$. Increase the initial $Z$ in (1) for the comparison so that the source also meets the original trace threshold. Since $x\ge H^{51}$ there is no small-variance case. The ordered enlargement in Changing-rank applies at every intermediate rank. It gives (3) by the factorial ratio as before.

