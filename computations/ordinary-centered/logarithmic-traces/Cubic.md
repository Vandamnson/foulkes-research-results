# The cubic correction at the Gaussian boundary

Local research draft. This gives explicit ordinary multiplicity limits at the boundary of [Poisson, Theorem 2](Poisson.md), and shows why its growth condition matters. One family uses adjacent powers. The examples include a shift of either sign at the same scaled variance.

Let $r=b-1$ and $\lambda=(ab-|\rho|,\rho)$. Write $D=\dim\mathbf S_\rho\mathbb C^r$, $T=[s_\lambda]h_b[h_a]$, $H=\log b$. The quantities $G,x,w,p$ are as in [Relative-window](Relative-window.md). Use two choices of integer parameters $k,d$ and a common sign $\varepsilon$.

| Sign $\varepsilon$ | Degree $a$ | Tail $\rho$ in rank $r$ | Range |
|---|---|---|---|
| $-1$ | $r$ | $((r+d)^{r-k},0^k)$ | $0<d<k$ |
| $+1$ | $d$ | $(r^k,0^{r-k})$ | $d>k$ |

Suppose $k\to\infty$, $k^2/r\to0$, $u=d/k=1+\varepsilon\delta$ stays in a compact subinterval of $(0,\infty)$ and $\delta\sqrt k\to\infty$ with $\delta>0$. Both choices are genuine partitions of length at most $a$ for large $k$. Indeed in the first case the leading part is $r+r(k-d)+kd$ and in the second it is $d+r(d-k)$. They dominate the first part of the displayed tail. For either sign $F=1$ eventually, since $2k\le r$ and $d<k$ in the lower family and $s=r$ in the upper family, and
\[
     x=w=2k(1+O(k/r)),\qquad G=k\delta+O(k^2/r).                    \tag{1}
\]
In fact the variance formula for the rectangle $(s^h,0^{r-h})$ is $h(r-h)s(1+s/r)/(r^2-1)$.

## 1. An explicit intensity

Define
\[
  I(u)=(1+u)\log2+u\log u-(1+u)\log(1+u),
 \qquad
  C_\varepsilon(u)=\frac1{\sqrt{2\pi u(1+u)}}
   \begin{cases}2u/(1-u)&\varepsilon=-1,\\
                  (1+u)/(u-1)&\varepsilon=+1.
   \end{cases}
\]
Then
\[
              p=(1+o(1))\frac{C_\varepsilon(u)}{\sqrt k}
                                                   e^{-k I(u)} .    \tag{2}
\]
To see this, the column sampling formula of [Marked, Section 2](Marked.md) gives a binomial with $s$ trials and a single random parameter distributed as $\operatorname{Beta}(h,r-h)$, by summing the first $h$ Dirichlet proportions. In the first family count failures $Y=s-X_1$ with $s=r+d$. In the second count successes $Y=X_1$ with $s=r$. The parameter in either count is $\operatorname{Beta}(k,r-k)$. Thus $p=\Pr(Y<d)$ for the first family and $p=\Pr(Y>d)$ for the second. Integrating the binomial probability gives
\[
 \Pr(Y=j)=\binom{k+j-1}{j}\,
     \frac{(s)_{\underline j}(r-1)_{\underline k}}
          {(r+s-1)_{\underline{k+j}}},
\]
where the underline denotes a falling factorial. At $j=d$ the fraction equals $2^{-k-d}(1+O(k^2/r))$ by taking logs of its factors. Stirling's formula therefore gives
\[
                 \Pr(Y=d)\sim\frac{e^{-k I(u)}}{\sqrt{2\pi k u(1+u)}}.
\]

For completeness the tail multipliers in (2) are uniform even for $\delta\to0$. The forward probability ratio from $j$ to $j+1$ is
\[
                \frac{(s-j)(k+j)}{(j+1)(r-k+s-j-1)} .
\]
It decreases with $j$ by the two monotone factors, since $r-k>1$ and $k>1$. The successive ratios moving outwards from $d$ in the desired direction thus decrease. At distance $l$ from $d$, for $l=o(k)$, they equal $R(1+O((l+1)/k+k/r))$, where $R=2u/(1+u)$ below and $R=(1+u)/(2u)$ above. Both satisfy $1-R\asymp\delta$. Up to distance $M/\delta$ for any fixed $M$, the products differ from the corresponding powers of $R$ by a relative $o(1)$, since $k\delta^2\to\infty$ and $k^2/r\to0$. Beyond this distance use the first ratio, at most $1-c\delta$, to bound the sum by $O(e^{-c M}/\delta)$. Sending $M$ to infinity gives the strict tail multiplier $R/(1-R)$, proving (2).

## 2. The two limits at the critical scale

Fix $y\in\mathbb R$, $c>0$. Take $d$ nearest to $k(1+\varepsilon c k^{-1/3})$, put $\delta=|d/k-1|$ and take $b$ nearest to
\[
                   e^{-y}\delta\sqrt{\pi k}\,
                                       \exp(k\delta^2/4).          \tag{3}
\]
Then both families satisfy
\[
 \frac{w}{H^3}\longrightarrow \frac{128}{c^6},\qquad
 \frac{G}{\sqrt x}=
     \sqrt{2H}+\frac{y-\tfrac12\log(4\pi H)}{\sqrt{2H}}+
                                                        o(H^{-1/2}).
\]
Indeed $H\sim c^2 k^{1/3}/4$ and with $z=\delta\sqrt{k/2}$ formula (3) gives $H=z^2/2+\log(\sqrt{2\pi}z)-y+o(1)$. Substitute (1) and expand. However
\[
 \boxed{\qquad
             \frac{b!T}{D}\longrightarrow
                      \exp\!\big(-\exp(-y+\varepsilon c^3/8)\big).
       \qquad}                                                     \tag{4}
\]
In fact $I(1+\varepsilon\delta)=\delta^2/4-\varepsilon\delta^3/8+O(\delta^4)$, and $C_\varepsilon(1+\varepsilon\delta)\sim1/(\sqrt\pi\,\delta)$. Thus (2) gives $bp\to e^{-y+\varepsilon c^3/8}$. Apply [Relative-window](Relative-window.md). In both cases $T>0$ and $T\ge b^{100(b-a)}[s_\lambda]h_a[h_b]$ eventually. The two limits show that the same Gaussian centering and limiting value of $w/H^3$ do not specify a universal multiplicity limit at this boundary. In particular any proposed replacement of $w/H^3\to\infty$ by $w\ge C H^3$ with a fixed $C$ would fail for the uncorrected limit, by taking $c$ small.

## 3. A different leading location at logarithmic variance

Fix $u_0\ne1$ sufficiently close to one and use the appropriate sign. Take $d$ nearest to $k u_0$, set $u=d/k$, and take $b$ nearest to
\[
                     e^{-y}\sqrt k\,e^{k I(u)}/C_\varepsilon(u).
\]
Then $w/H\to2/I(u_0)$, which can be made larger than the threshold of Relative-window. By (2), $bp\to e^{-y}$ and $b!T/D\to e^{-e^{-y}}$. But
\[
        \frac{G}{\sqrt{2xH}}\longrightarrow
                            \frac{|u_0-1|}{2\sqrt{I(u_0)}} .
\]
Since $I(1)=I'(1)=0$ and $I''(u)=1/(u(1+u))$, this ratio is strictly below one for $u_0<1$ and strictly above one for $u_0>1$. Thus at a fixed large logarithmic variance coefficient even a fixed relative margin on the Gaussian location can be misleading. The probability $p$ itself gives the common normalization in both cases.

