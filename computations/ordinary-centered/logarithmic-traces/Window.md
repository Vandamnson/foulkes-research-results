# A first-row window for possible failures

The [ordinary comparison](Comparison.md) can be combined with the earlier centered-polynomial argument in the same variance variables. This gives two bounds for the first row, including one on the side where the full normalized variance can stay bounded.

Write $\lambda=(L,\rho)\vdash ab$, $a<b$, $\ell(\lambda)\le a$. Put $r=b-1$, $l=a-1$, $q=b-a$, $m=|\rho|$, and use
\[
       \xi=m/r,\qquad G=a-\xi=(L-a)/r,\qquad
       x=v_r(\rho),\quad F=\max(1,\max_i|\rho_i-\xi|/r),\quad w=x/F^2
\]
with the tail padded to rank $r$. The mean $\xi$ need not be integral. Write $S=[s_\lambda]h_a[h_b]$, $T=[s_\lambda]h_b[h_a]$. All constants are absolute.

**Proposition.** For sufficiently large $b$, if
\[
                  w\ge C\log b,\qquad G\ge C\sqrt{x\log b},        \tag{1}
\]
then $T\ge b^{100q} S$ and
\[
                            T=(1+O(b^{-7}))D_r(\rho)/b!>0.         \tag{2}
\]

**Corollary.** If $w\ge C\log b$, $x\ge C_1(\log b)^2$ and $S>T$ for sufficiently large $b$, then
\[
                   c\frac{\sqrt x}{\log b}
                              < G < C\sqrt{x\log b}.                \tag{3}
\]
In particular for a tail of bounded normalized width with $x\asymp b$, a possible failure requires $L-a$ between constant multiples of $b^{3/2}/\log b$ and $b^{3/2}\sqrt{\log b}$. The estimates leave a factor of order $(\log b)^{3/2}$ between these two scales.

For the lower inequality of (3), separating the tail and first row gives exactly
\[
              (b^2-1)v_b(\lambda)=(r^2-1)x+br(G^2+G).              \tag{4}
\]
The between-group square contribution is $(L-a)^2+r(\xi-a)^2=brG^2$ and the cross linear contribution is $r(L-\xi)=brG$. Also $B_b=\max(1,rG/b)$. A failure of [Comparison](Comparison.md) forces $x\le C'(\log b)^2\max(1,G)^2$. Take $C_1>C'$ so this forces $G>1$ and gives the claimed lower bound. The upper bound is the contrapositive of (1).

## 1. Centering and the cap

We recall the argument behind the cap estimate of [Random flags and the ordinary Foulkes comparison, Section 3](../centered-flags/main.tex). Let $H_n$ denote the sum-zero representation of the coordinate permutation group and $I_n(\rho)=\dim(\mathbf S_\rho H_n)^{S_n}$. For any partition $(nd-m,\rho)$, put $P_{n,d}=[s_{(nd-m,\rho)}]h_n[h_d]$. Then
\[
 0\le I_n(\rho)-P_{n,d}
      \le \sum_{\eta\prec\rho,\ m-|\eta|>d} I_{n-1}(\eta),         \tag{5}
\]
where $\eta$ interlaces $\rho$ in rank $n-2$.

Indeed dehomogenize each vector site at its first coordinate. Homogeneity of degree $d$ per site becomes a bound of degree $d$ per site. The raising operators into the first letter become simultaneous translation derivatives, so their common kernel is the algebra of polynomials in differences, subject to these bounds. Before imposing them, the remaining type $\rho$ gives $\mathbf S_\rho H_n$ by Cauchy. On site invariants it suffices to check the last site. Split $H_n=H_{n-1}\oplus\mathbb C z$ with $z=e_n-\sum_{i<n}e_i/(n-1)$. The other summand misses the last site, so the degree in the $z$ variables is precisely the degree at that site, by taking the leading term. Branching to the two summands gives $z$-degree $m-|\eta|$. Projection to degrees above $d$ commutes with the stabilizer $S_{n-1}$. Its kernel on site invariants has dimension $P_{n,d}$ and its image lies in the indicated stabilizer invariants. This proves (5).

## 2. The target

For a permutation moving $s$ letters the trace on $H_b$ equals $r-s$, so $E=s(2-s/r)\ge s/2$ for $r\ge2$. By [Relative, (1)](../balanced-flags/Relative.md), its absolute normalized trace on $\mathbf S_\rho H_b$ is at most $e^{-c s w}$. Summing over supports gives
\[
                    I_b(\rho)=(1+O(b^{-8}))D_r(\rho)/b!
\]
when $w\ge C\log b$, increasing the absolute constant as needed.

Every interlacing label at rank $r-1$ has width at most $C'F$ and variance at least $x-C'F^2$. To see the latter, subtract $\rho_r$ from the entire label and the child. The parts then lie in $[0,2rF]$ and the decrease of total size in a step is at most $2rF$. The uncentered sum of squares and the centering correction $m^2/r$ each change by at most $C r^2 F^2$, using the shifted total for this calculation. The change in the pairwise linear sum is at most $C r^2 F$ by its linear coefficients. The smaller denominator can only increase the variance estimate. This proves the assertion, so the same invariant estimate holds uniformly on all these children.

Let $X$ be a random coordinate of a weight under the dimension probability in $\mathbf S_\rho\mathbb C^r$. Then [Chain, (2)](../balanced-flags/Chain.md) gives
\[
          \mathbb P(X>a)\le \exp(-c\min(G^2/x,G/F))\le b^{-8}.     \tag{6}
\]
Indeed the logarithmic moment bound is $C t^2 x$ for $0\le t\le c/F$, and $G/F\ge C\sqrt{w\log b}$ under (1). By branching, the sum of the dimensions at rank $r-1$ with $m-|\eta|>a$ is exactly $D_r(\rho)\mathbb P(X>a)$. Hence (5) has relative loss at most $(1+O(b^{-8}))b\mathbb P(X>a)$ compared with $D_r/b!$. This proves (2).

## 3. The source and the change of dimension

We have $\xi\le a\le r$, $\rho_1\le2rF$, and $x\le C F m/r$ by the bounds on the sum of squares and linear term. By Weyl dimension,
\[
              \log(D_r/D_l)\ge \frac{q m}{r+\rho_1}
                       \ge c\frac{q m}{rF}\ge c' q w.              \tag{7}
\]
If $q\ge r/2$, this pays for $b!$ and $b^{100q}$ using (1), so $S\le D_l$ suffices. We can assume $l\ge2$ since $w\le C m/(r F)\le C a$.

If $q<r/2$, the change of variance numerator from rank $l$ to rank $r$ is $q m+m^2 q/(lr)\le 3q m$, since $m\le r^2$. If this change exceeds half of $(r^2-1)x$, then (7) gives logarithmic gain at least $c r x/F\ge c r w$, again sufficient. Otherwise $v_l(\rho)\ge x/2$ and $B_l(\rho)\le C F$ by the spread. Thus the source invariant estimate gives $S\le I_a(\rho)\le 2D_l/a!$. Now (7) need only pay for $b!/a!\le b^q$ and the factor $b^{100q}$, possible by increasing the constant in (1). This proves the proposition.

## 4. A family on both sides of the window

Take $b=a+1$, $m_0=\lfloor\sqrt a\rfloor$, $2\le t=o(m_0)$ integral, and
\[
       L=a(t+1),\qquad
       \rho=((2a)^{m_0},a^{a-2m_0-t},0^{m_0+t}).
\]
The tail has rank $a$ with padding and size $a(a-t)$. Direct summation gives
\[
  G=t,\quad F=1+t/a,\qquad
  (a^2-1)x=2a^2(2m_0+t)-2a(m_0^2+m_0t+t^2).
\]
Thus $x\sim4m_0$. For sufficiently small fixed $\epsilon>0$ or sufficiently large fixed $K$, respectively, each of the two ranges
\[
 2\le t\le\epsilon\sqrt{m_0}/\log a,\qquad
                 K\sqrt{m_0\log a}\le t=o(m_0)
\]
has $S,T>0$ and
\[
                         \log(T/S)=(\log4+o(1))a .                 \tag{8}
\]
In the first range (4) gives $u_b\ge A(\log b)^2$ for the constant of Comparison. Both endpoint trace estimates apply by the small-gap argument there. The variances are comparable to $m_0$ and their ratio is $1+o(1)$ by the numerator change $2ab$ at gap one. Thus the logarithmic weight probabilities differ by $o(a)$ by [Trace](Trace.md). The dimension ratio $D_{a+1}(\lambda)/D_a(\lambda)$ has log $(\log4+o(1))a$. Indeed if all $a$ parts were $a$ the ratio would be $\binom{2a}{a}$, and changing $O(m_0+t+1)$ factors costs $O((m_0+t+1)\log a)=o(a)$. The factorial ratio costs only $\log(a+1)$.

In the second range the normalized full variance $u_b$ stays bounded by (4). Apply (2) on the target. For the source, rank $a-1$ gives tail mean $a(a-t)/(a-1)$, gap to the cap $a+1$ equal to $(at-1)/(a-1)$, variance $x+O(1)$ and bounded width. These meet the same hypotheses of Section 2 for sufficiently large $K$, giving $S=(1+O(b^{-7}))D_{a-1}(\rho)/a!$. The dimension ratio $D_a(\rho)/D_{a-1}(\rho)$ compares to $\binom{2a-1}{a}$ with the same $o(a)$ logarithmic error. This proves (8). The transition $t$ of order $\sqrt{m_0}$ is outside both estimates.

