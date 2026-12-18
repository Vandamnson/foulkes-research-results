# Fourier estimates for growing binary Schur functors

This note proves the estimates used in [Large index](LargeIndex.md). We use **half** the binary weights, evaluating $z=e^{w/2}$ with $w=s+it$. Set
\[
 Z_m(w)=\frac{\sinh(mw/2)}{\sinh(w/2)},\qquad
 X_\tau(m;w)=\mathbf S_\tau U_{m-1}(e^{w/2})
       =\prod_{b\in\tau}\frac{Z_{m+r_b}(w)}{Z_{H_b}(w)}.          \tag{1}
\]
Here $r_b$ and $H_b$ are content and hook length. Values at zero use continuity. The product is the centered version of (7) of [Comparison](Comparison.md).

Throughout $D\to\infty$, $m=a+O(D)$, $r=|\tau|\le D$, $s\ge0$ and
\[
                 L=\frac a{1+as},\qquad D/L\to0,\qquad H=\sqrt D\,L .
\]
Constants in estimates below can depend on the fixed constant in $m=a+O(D)$. We use the symbol $H_b$ only for hook lengths and $H$ for the scale of the binary weights.

## 1. The central interval

There are positive absolute constants $\delta,c_0,C_0$ such that, for $|t|\le\delta/L$,
\[
 \begin{split}
  c_0 rL^2&\le (\log X_\tau)''(m;s)\le C_0 rL^2,\qquad
    |(\log X_\tau)'''(m;s+it)|\le C_0 rL^3,\\
  |X_\tau(m;s+it)|&\le X_\tau(m;s)\exp(-c_0 rL^2t^2).              \tag{2}
 \end{split}
\]
Primes denote differentiation in $w$. To see this, for every large numerator length $n=a+O(D)$,
\[
   (\log Z_n)''(s)=\frac1{4\sinh^2(s/2)}
                         -\frac{n^2}{4\sinh^2(ns/2)}\asymp L^2 .
\]
For bounded $as$ this follows by scaling $s$ by $1/a$. The scaled limiting variance is positive, with value $1/12$ at zero. For $as\to\infty$ the first term dominates and is asymptotic to $1/s^2$. The third derivative on the stated interval is $O(L^3)$. For $as\le1$ use the analytic logarithm of $\sinh u/u$ near the corresponding compact interval, choosing $\delta$ small. For $as\ge1$ differentiate
\[
          \log Z_n(w)=(n-1)w/2+\log(1-e^{-nw})-\log(1-e^{-w}).
\]
The third derivatives are bounded by a constant times $n^3 e^{-ns}+s^{-3}$ there. For each denominator length $h\le D$, the derivatives of orders two and three are $O(h^2)$ and $O(h^3)$ on this interval by the analytic expansion at zero. Their total cannot change the variance bounds since $D/L=o(1)$. Taylor expansion of the real part of the logarithm proves the last line of (2) on shrinking $\delta$.

Two comparisons of lengths will be useful. Throughout this same interval,
\[
 \begin{aligned}
 \left|\partial_n\log Z_n(w)\right|&\le C/L
                       &&(n=a+O(D)),\\
 \left|\partial_h\log(Z_h(w)/h)\right|&\le C h/L^2
                       &&(1\le h\le D).
 \end{aligned}                                                     \tag{3}
\]
Use the real length as a continuous variable. The first derivative is $(w/2)\coth(nw/2)$, the second subtracts $1/h$ from the corresponding expression. The estimates follow from the same division into bounded and large $as$, with $D|w|=o(1)$ for the second bound. At real $s$ one has $Z_a(s)\ge a$ and $Z_a(s)\asymp L e^{(a-1)s/2}$ by summing a geometric progression.

## 2. Outside the central interval

For every fixed $\gamma>0$, $r\ge\gamma D$, $j=0,1,2$ and any fixed $N>0$,
\[
 \int_{\delta/L\le|t|\le\pi} |t|^j
          \frac{|X_\tau(m;s+it)|}{X_\tau(m;s)}\,dt
                         =o(D^{-N}H^{-j-1}).                      \tag{4}
\]
This estimate includes lengths $a$ much larger than any exponential in $D$.

First, for $\delta/L\le |t|\le\pi$,
\[
          \frac{|Z_m(s+it)|}{Z_m(s)}
                   \le \min(1-\epsilon,C/(L|t|))                 \tag{5}
\]
for some $\epsilon>0$. The second bound follows from the geometric sum and $|1-e^{-s-it}|\gg|t|$. For $\delta\le L|t|\le C'$ with any fixed $C'$, use compactness. Along a subsequence with $as$ bounded and convergent, the normalized sum is, up to phase, a Riemann sum for the characteristic function of a truncated exponential density on an interval, evaluated at a nonzero frequency. For $as\to\infty$, the geometric sum starting at the top weight has limiting modulus $(1+u^2)^{-1/2}$ at $Lt\to u$. Both are strictly less than one, proving the first bound in combination with the second.

By (3) and (1),
\[
          X_\tau(m;s)=\frac{f^\tau}{r!} Z_m(s)^r
                             \exp(O(rD/L)),                       \tag{6}
\]
using $f^\tau/r!=1/\prod_b H_b$ and $\log(Z_h(s)/h)=O(h^2/L^2)$. The exponent is $o(r)$. We only use this coarse estimate for decay outside the central interval.

The permutation expansion for a Schur functor is
\[
     X_\tau(m;w)=\frac1{r!}\sum_{\pi\in\mathfrak S_r}
            \chi^\tau(\pi)\prod_{C\ \mathrm{cycle\ of}\ \pi}Z_m(|C|w).
\]
It follows by the trace of permutations on tensor powers. Bound $|\chi^\tau(\pi)|$ by $f^\tau$. A cycle of size $b\ge2$ contributes, after normalization by $Z_m(s)^b$, at most $(C/L)^{b-1}$ since the largest single probability in the tilted geometric sum is $O(1/L)$. If $j_0=r-\#\{\text{cycles}\}$ there are at most $r^{2j_0}/j_0!$ such permutations. Indeed their counting polynomial is $\prod_{i=0}^{r-1}(1+i x)$ by insertion of a new letter.

For $j_0\le r/4$ there are at least $r/2$ fixed points. Keep four copies of (5) to integrate $|t|^j$ at cost $O(L^{-j-1})$ and bound the other fixed points by $1-\epsilon$. Summing over $j_0$ costs at most $\exp(Cr^2/L)=\exp(o(r))$, which together with (6) leaves exponential decay in $r$. For $j_0>r/4$ the entire normalized sum is bounded by
\[
                     \exp(o(r)) (C r/L)^{r/4}
\]
using $j_0!\ge(j_0/e)^{j_0}$ and a geometric series. This is $o(D^{-N}H^{-3})$ for each fixed $N$, since $L/D\to\infty$, $r\ge\gamma D$ and $H=D^{3/2}(L/D)$. This proves (4).

## 3. Consequences

A product $X$ of at most three such characters with total label size between $\gamma D$ and $D$ satisfies
\[
       \int_{-\pi}^{\pi}|t|^j |X(s+it)|\,dt
                           =O(X(s)H^{-1-j}),\qquad j=0,1,2.       \tag{7}
\]
One label has size at least $\gamma D/3$, and the other factors have modulus bounded by their real values. The outside estimate (4) holds for the product as well. These integral bounds still hold with any additional genuine factors, with their real values included on the right.

For that product before any additional factors put $\mu=(\log X)'(s)$ and $V=(\log X)''(s)\asymp H^2$. For bounded real $u$,
\[
          \frac{X(s+iu/\sqrt V)}{X(s)}e^{-iu\mu/\sqrt V}
                        =e^{-u^2/2}+o(1).                         \tag{8}
\]
Indeed the cubic error is $O(|u|^3/\sqrt D)$. By (2) and (4), this convergence can be integrated with the weights $1,|u|,u^2$ on $[-\pi\sqrt V,\pi\sqrt V]$, with an integrable Gaussian bound on the central interval after scaling and a vanishing integral elsewhere. All character factors have a single half-integer weight lattice coset. In Fourier inversion below we always extract a weight in that coset.
