# Relative multiplicities through a logarithmic number of expected violations

Local research draft. Use the notation of [Poisson](Poisson.md). Thus $a<b$, $\lambda=(L,\rho)\vdash ab$ has length at most $a$, $r=b-1$, $D=\dim\mathbf S_\rho\mathbb C^r$, $\xi=|\rho|/r$, $x=v_r(\rho)$, $F=B_r(\rho)$, $w=x/F^2$, $G=a-\xi$, $H=\log b$. Let $p$ be the probability that one weight coordinate of the tail exceeds $a$ under dimension probability, and $\Lambda=bp$. Write $T=[s_\lambda]h_b[h_a]$, $S=[s_\lambda]h_a[h_b]$ and $K$ for the balanced ordered target dimension.

**Theorem.** There is an absolute $A$ such that for $w\ge A\log b$, as $b\to\infty$,
\[
                        b!T/D=e^{-\Lambda}+o(1).                   \tag{1}
\]
For every fixed $0<\epsilon<1/2$, uniformly in this range with $\Lambda\le(1/2-\epsilon)\log b$,
\[
  \boxed{\quad
        \frac{b!T}{D}=(1+o(1))e^{-\Lambda},\qquad
        \frac{K}{D}=(1+o(1))e^{-\Lambda},\qquad
        T\ge b^{100(b-a)} S,\quad T>0 .
       \quad}                                                      \tag{2}
\]
The formula uses the actual one-coordinate probability. The explicit Gaussian centering for the Gumbel limit in [Poisson, Theorem 2](Poisson.md) still assumes $w/(\log b)^3\to\infty$. No Gaussian substitution at the lower threshold is made here.

## 1. Relative approximation

Choose an absolute $D_0$ large enough that if $G>D_0\sqrt{xH}$ then $p\le b^{-5}$ by [Chain, (2)](../balanced-flags/Chain.md) for sufficiently large $A$. This uses the bound $e^{-c\min(G^2/x,G/F)}$. Increase $A$ as needed for [Median](Median.md) at this fixed $D_0$. That note applies because $|\rho|=ab-L\le a(b-1)\le r^2$.

For the correction terms in [Cap-complex](Cap-complex.md), the bound
\[
          \sum_{j\le b/4}\left|\frac{b!c_j}D-\binom bj p_j\right|
                                   \le e^{\Lambda-c_1 w}            \tag{3}
\]
from [Capped-comparison, Section 1](Capped-comparison.md) works also under $w\ge A H$ for a sufficiently large fixed $A$. Indeed each support size $s\ge2$ in the good part there costs at most $(s+1)b^{4s}e^{\Lambda-c sw}$ after first removing the fixed marked coordinates. The bad paths cost at most $2^{b+1}b!e^{-c r w}$. Enlarging $A$ absorbs both sums. Here $p_j$ is the probability for all of $j$ specified orthogonal coordinates to exceed the cap, with $p_0=1$. For $K/D$ the unsigned terms are exactly $\binom bj p_j$ by the same complex without invariants.

First compare $b!T/D$ with $K/D$ for $\Lambda\le H/2$. Take the even and odd truncations at $J=2\lfloor b/10\rfloor$ and $J+1$. The difference between the ordered bounds is at most $(e\Lambda/(J+1))^{J+1}$ by $p_{J+1}\le p^{J+1}$. By (3) each invariant bound differs from the corresponding ordered bound by at most $e^{\Lambda-c_1 w}$. Thus increasing $A$ gives
\[
                     |b!T/D-K/D|\le b^{-3}.                        \tag{4}
\]

Next write $V=\sum_{i=1}^r\mathbf1_{X_i>a}$ for the number of violations on the orthogonal tail directions. The exact alternating formula for $K/D$ gives
\[
                  K/D=\mathbb E\frac{(-1)^V}{\binom r V}.
\]
Indeed $\binom r j p_j=\mathbb E\binom Vj$ by exchangeability. For $V=v$ the alternating sum of $\binom vj(r+1)/(r+1-j)$ equals $(r+1)\int_0^1 u^{r-v}(u-1)^v\,du=(-1)^v/\binom rv$. Since $V\le r-1$ by $\xi\le a$, this changes $\Pr(V=0)$ by at most $1/r$. If $G>D_0\sqrt{xH}$, the union bound suffices. Otherwise use (1) of Median at $j=2$.

Here is the probability estimate with details. Set $W=V-\mathbf1_{X_1>a}$, $m=rp$ and $P(s)=\mathbb E s^V$ on $[0,1]$. The law of $W$ conditional on $X_1>a$ is stochastically smaller than its unconditional law. Indeed in [Marked, Section 3](Marked.md) the probability of **any increasing event** of the remaining weights is increasing in the interlacing child by the Pieri coupling. The conditioning event is decreasing in that child. Positive association gives the claim. Thus the two integer laws can be coupled in order, for example by taking their quantiles at one common uniform variable. Their mean difference is $(r-1)(p-p_2/p)$. By $|s^{i+1}-s^i|\le1-s$ and exchangeability,
\[
  0\le P'(s)-m P(s)
       \le m(1-s)\big((r-1)(p-p_2/p)+p\big).
\]
In fact $P'(s)/m$ is the conditional expectation of $s^W$, the coupling compares this with $\mathbb E s^W$, and the last $p$ bounds the difference on restoring the first coordinate. Integrating the derivative of $e^{-ms}P(s)$ yields
\[
       0\le e^{-m}-\Pr(V=0)
                   \le (r-1)(p-p_2/p)+p
                   \le C H^4 b^{-1/2}\Lambda+p .
\]
This calculation is needed only for $p>0$. The change from $e^{-m}$ to $e^{-\Lambda}$ costs at most $p$. The absolute error in either normalized multiplicity for $\Lambda\le H/2$ is therefore $O(H^5 b^{-1/2})$. It is $o(e^{-\Lambda})$ for $\Lambda\le(1/2-\epsilon)H$.

The ordinary comparison follows from [Window, Section 3](Window.md). In the cases using $S\le D_{a-1}(\rho)$ the logarithmic dimension gain is at least $c b w$, and otherwise it is at least $c(b-a)w$ and the source has its factorial bound. The additional loss $\Lambda+o(1)\le H/2+o(1)$ is absorbed by a final absolute increase in $A$. The same choice works for every fixed $\epsilon$.

## 2. Absolute approximation when $\Lambda$ diverges

For the remaining indices take $\Lambda>H/4$. We have $p\ge1/b$ eventually and $G\le D_0\sqrt{xH}$. We adapt [Transition, Sections 2–5](Transition.md). The moment error in (3) there can be made at most $O(b^{-10})$ by a fixed increase of $A$, since its proof sums at most $b^{s+4}e^{-c sw}$ over supports $s\ge2$. The fraction of dimension in strings with spread larger than $D_1\sqrt{xH}$ is $O(b^{-10})$ as there, by taking a fixed sufficiently large $D_1$ followed by sufficiently large $A$. The rotation parameter $\gamma\le C\sqrt{xH}/b$ is now only bounded by an absolute constant, using $x\le C b^2/w$.

For orthogonal degrees $X_1,X_2$ and $i\ne j$, refine the last term in (5) of Transition. For the second degree equal to $a+1-h$ we need the bound
\[
     \Pr(X_1>a,\ X_2=a+1-h)\le C\alpha e^{C\alpha h}p^2,
                \qquad 1\le h\le\lfloor H\rfloor,\qquad
                         \alpha=\sqrt{H/x}.                        \tag{5}
\]
Indeed branch off the first coordinate. For every child use (2) of Median to bound the conditional point mass by $C\alpha e^{C\alpha h}$ times that child's strict tail at $a$. The resulting two-coordinate probability is at most $p^2$ by [Transition, (4)](Transition.md). This use of conditional point probabilities does not require a good edge.

The resulting contribution divided by $p^2$ in the rotated trace is bounded by
\[
     C\alpha e^{2\gamma}\sum_{h=1}^{\lfloor H\rfloor}
             \frac{\gamma^{2h}e^{C\alpha h}}{(h!)^2}
                           \le C'\alpha\gamma^2=o(1)
\]
since $\alpha\gamma^2\le C H^{3/2}\sqrt x/b^2=O(H/b)$. For $h>H$ use the trivial probability bound one, since the remaining factorial tail is $o(b^{-10})$ for bounded $\gamma$. This proves the upper bound $(1+o(1))p^2$ on the two-projection trace, with the notation of Transition. The single-projection trace is $p$. Consequently the normalized variance of the violation operator on the invariant space divided by its squared mean tends to zero because $bp\to\infty$. Its kernel fraction is $o(1)$, which proves (1) on these indices. On the complementary indices use (2) with $\epsilon=1/4$.

