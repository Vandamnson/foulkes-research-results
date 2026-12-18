# A dominant first row and a growing number of smaller parts

Local proof draft for independent review, 15 December 2026. Work in characteristic zero. Put $b>a$, $\lambda\vdash ab$, and
\[
      S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
\]

## 1. Statement

Fix $d\ge2$ and write $\lambda=(\lambda_1,\mu_1,\ldots,\mu_d,\sigma)$, with $\mu_d>0$ and $\sigma$ an arbitrary partition, possibly empty. Define
\[
 N=\left(\prod_{i=1}^d\mu_i\right)^{1/(d+1)},\quad
 R_i=\max(1,\mu_i/N),\quad R=R_1,\quad
 B=N/R,\quad H=a/R,\quad p=|\sigma|.
\]
**Theorem for review.** Along every sequence with $a\to\infty$ satisfying
\[
 \liminf\frac{\mu_1}{a}>1,\qquad
 N=O(a),\qquad H\to\infty,\qquad \liminf\frac{\mu_d}{N}>0,\qquad
 p=o(N),                                         \tag{1}
\]
we have $T>S$ eventually. The gap $b-a$ is unrestricted.

In particular, suppose $\mu_d\gtrsim a$, $\mu_1=o(a^2)$ and $\prod_{i=1}^d(\mu_i/a)\asymp a$. Then $N\asymp a$ and $B\to\infty$, and the theorem permits $p=o(a)$. The count of available sites can be active or inactive, including the transition. No positivity of a limiting count parameter away from a pole is assumed.

For example take $d=2$, $\mu_1=\lfloor a^2/\log a\rfloor$, $\mu_2=\lfloor a\log a\rfloor$ and $\sigma=(1^{\lfloor a^{4/5}\rfloor})$. One may vary the two leading constants in these scales. One can also take $\mu_1=\mu_2=\lfloor a^{6/5}\rfloor$ and $p=o(a^{4/5})$, where $N\sim a^{4/5}$. With $\mu_1=2a$ and $\mu_2=\lfloor\sqrt a\rfloor$ the theorem permits $p=o(\sqrt a)$ and $B$ stays bounded. In each example fill the first part from the area.

## 2. Exact reductions and relation to earlier work

Let $\omega=(\mu,\sigma)$, $t=\ell(\omega)$, and let $M_{n,F}$ denote the multiplicity with first row $nF-|\omega|$ and lower rows $\omega$ in $h_n[h_F]$. In (1), $\prod R_i\asymp N$, $R\gtrsim N^{1/d}$, $B=\prod_{i=2}^d(\mu_i/N)\gtrsim1$, $R=O(N)$, $H\gtrsim B$, $a=O(NR)$ and $|\omega|+\mu_1=O(NR)=o(aN)$. Thus $a$ and all relevant indices are polynomially bounded in $N$ apart from the possibly very large $b$. The first row is legal for all $n,F\ge a$ eventually. Also $t\le d+p=o(N)$.

We use the first-row identity, the upper bounds (2.2)–(2.3) and Lemma 2.2 of [Xuyang Peng, Asymptotic Foulkes' conjecture in every fixed dimension, Section 2](https://hexagonmath.org/pdf/2612.01518v1#page=5). The finite statements apply at the actual value of $t$ for each partition. We supply the growing-height estimates separately. The horizontal strip method in [Section 6](https://hexagonmath.org/pdf/2612.01518v1#page=14) and the treatment of the long direction in [Section 7](https://hexagonmath.org/pdf/2612.01518v1#page=16) motivate the two ranges here.

Use an alphabet $U=(X,Z)$ of $d$ principal letters and the letters of the smaller partition, and $W(U)=\prod_{x\in U}(1-x)$. Define $K_n=M_{n,a}-M_{n-1,a}$ and $T_j=M_{a,j}-M_{a,j-1}$. We use the following exact consequences, with indices above $a$.
\[
 \begin{aligned}
 T-S&=\sum_{a<n\le b}K_n-\sum_{a<j\le b}T_j,\qquad K_n,T_j\ge0,\\
 M_{n,F}&=[s_\omega]\, W(U)\, h_n[1+h_1(U)+\cdots+h_F(U)],\\
 K_n&=[s_\omega]\, W(U)\, h_n[h_1(U)+\cdots+h_a(U)] .
 \end{aligned}                                                     \tag{2}
\]
Monotonicity uses multiplication by the first pure power at fixed degree and the inclusion of spaces of translation-invariant polynomials at fixed site count. The last identity follows by subtracting. For $T_j$ we use
\[
    T_j\le[s_\omega]\,h_j(U) E(U),\qquad
           E(U)=\prod_{|\alpha|\ge2}(1-U^\alpha)^{-1}.              \tag{3}
\]
One may replace $E$ by $h_{a-1}[1+h_1+h_2+\cdots]$. Indeed the new highest degree in one site takes values in the translation invariants on the other $a-1$ sites, bounded by either character. In particular $T_j=0$ if $j>\mu_1$ by Pieri.

We will also use the lower bound, for $v\le n$ and a horizontal strip $\omega/\rho$ of size $n-v$,
\[
 K_n\ge [s_\rho]\,W(U)h_v[h_2(U)+\cdots+h_a(U)]
              \quad\text{if}\quad (v-1-t)a\ge|\omega|+\mu_1 .      \tag{4}
\]
This is the single summand of Peng's Lemma 2.2 with the lower index set equal to $v$. Importantly, its rank cost is explicit. The condition is automatic here for $v\gtrsim N$. We do not extend a fixed-rank asymptotic error term to variable rank.

## 3. Proof by two ranges

Use [the integral estimates](Integral.md) after exact extraction of $s_\sigma$. On subsequences with $B/\log N\to\infty$, [the strip comparison](Strip.md) proves $K_{a+1}>\sum_{j>a}T_j$. For $B=O(\log N)$ the first direction is separated from all other directions. When $B\to\infty$ in that range, [the count comparison](Count.md) treats an active site constraint by a difference of two integrals, and [the singleton calculation](Pole.md) treats the remaining range by separating the degree-one mode of the first direction. In particular the gain may be exponentially small relative to the full coefficient. Finally when $B$ stays bounded the two constants in [the bounded case](Bounded.md) supply a strict inequality. These ranges exhaust every sequence after passage to subsequences.

