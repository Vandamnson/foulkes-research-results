# The relative degree-cap formula below the square-root scale

Local research draft. This extends [Logarithmic-window](Logarithmic-window.md) by conditioning each removal on its degree.

Let $a<b$ and $\lambda=(L,\rho)\vdash ab$ have length at most $a$. Pad $\rho$ with zeros to $r=b-1$ parts. Put
\[
 \xi=|\rho|/r,\qquad x=\frac{\sum_i(\rho_i-\xi)^2+\sum_{i<j}(\rho_i-\rho_j)}{r^2-1},
 \quad F=\max(1,\max_i|\rho_i-\xi|/r),\quad w=x/F^2,\quad H=\log b .
\]
Write $D=\dim\mathbf S_\rho\mathbb C^r$, let $X$ be its diagonal weight sampled with probability proportional to multiplicity and put $p=\Pr(X_1>a)$, $\Lambda=bp$. Write $S=[s_\lambda]h_a[h_b]$, $T=[s_\lambda]h_b[h_a]$ and $K$ for the full weight multiplicity at $(a^b)$.

**Theorem.** There is an absolute $A$ such that along any sequence with $b\to\infty$,
\[
            w\ge A H,\qquad \Lambda=o\big(\sqrt b/H^{3/2}\big)      \tag{1}
\]
imply
\[
 \boxed{\quad b!T/D\sim K/D\sim\Pr(\max_{i\le r} X_i\le a)
                                    \sim e^{-\Lambda} .\quad}       \tag{2}
\]
In this range $T>0$ and $T\ge b^{100(b-a)} S$ eventually. The comparison uses the earlier [Double-log](Double-log.md) result. The additional conclusion here is relative control of the multiplicity even when its normalized value is very small.

## 1. No violations on the orthogonal coordinates

Put $G=a-\xi$. Since $L\ge a$ we have $G\ge0$, and $|\rho|\le r^2$. If $G>D_0\sqrt{xH}$ for a sufficiently large fixed $D_0$, then $p\le b^{-5}$ by [Chain, (2)](../balanced-flags/Chain.md) after increasing $A$. In that case use the union bound and the zeroth and first truncations of [Cap-complex](Cap-complex.md), with the invariant estimates of [Window](Window.md). For the rest of the proof take $G\le D_0\sqrt{xH}$, choosing $A$ large enough for [Hazard](Hazard.md) at this $D_0$.

Write $F_i=\Pr(\max_{h\le i}X_h\le a)$ with $F_0=1$. Then $F_i\le(1-p)^i$. Indeed branch off the first coordinate. The first low-degree event is increasing in the interlacing child, and the conditional probability of the other low-degree events is decreasing by the Pieri coupling of [Marked, Section 3](Marked.md). Positive association therefore gives $F_i\le(1-p)F_{i-1}$. The same argument gives the upper bound $p^i$ for $i$ high coordinates.

We prove the reverse estimate for $i=r$ to relative precision. In the notation of Hazard use the process that conditions each step on its own low-degree event. Let $E$ be the event of no stop through rank $j_*=\lceil\sqrt b\rceil$, and write $\varepsilon=1-\Pr_0(E)$. By (6) of Hazard, $\varepsilon$ is smaller than any inverse power of $b$. On $E$ the likelihood of the prefix under ordinary dimension probability relative to the conditioned steps is
\[
                        \prod_{j=j_*+1}^{r}(1-p_j^*) .
\]
The remaining $j_*$ coordinates at that row have probability at least $1-2j_*p$ of all being low by the union bound. This tends to one by (1). The stopped quantities $\widehat p_j$ of Hazard are nonnegative, and on $E$ equal $p_j^*\le2p$. Thus
\[
 \begin{split}
 F_r&\ge (1-2j_*p)(1-\varepsilon)
       \exp\left(-\mathbb E_0\left[\sum_{j=j_*+1}^r
                                      -\log(1-p_j^*)\mid E\right]\right),\\
 \mathbb E_0\left[\sum_{j=j_*+1}^r-\log(1-p_j^*)\mid E\right]
      &\le \frac{1+C p}{1-\varepsilon}
                       \sum_{j=j_*+1}^r\mathbb E_0\widehat p_j
       \le \frac{1+C p}{1-\varepsilon} rp\,e^{C_{D_0}pH^3}
       \le \Lambda+o(1).
 \end{split}
\]
Here the first inequality uses Jensen, the next uses $-\log(1-u)\le(1+C p)u$ on $[0,2p]$, and the last error is $O(\Lambda^2 H^3/b+\Lambda\varepsilon)=o(1)$. The upper bound on $F_r$ gives $F_r\sim e^{-\Lambda}$.

## 2. Restoring the last site

Let $V$ be the number of degrees above $a$ among the $r$ orthogonal coordinates. The exact identity in [Logarithmic-window, Section 1](Logarithmic-window.md) is
\[
                K/D=\sum_{v=0}^r (-1)^v B_v,\qquad
             B_v=\Pr(V=v)/\binom r v .
\]
By exchangeability, $B_v$ is the probability of the **particular pattern** having the first $r-v$ degrees low and the last $v$ high. These patterns are disjoint for different $v$. Let $J=\lceil 2\Lambda+H\rceil$, which is less than $r$ eventually. Then
\[
        \sum_{v=1}^{J} B_v
           \le F_{r-J}-F_r
           \le e^{-p(r-J)}-F_r=o(e^{-\Lambda})
\]
since $(J+1)p=o(1)$. Also $\sum_{v>J} B_v\le p^{J+1}$ since every remaining pattern has the last $J+1$ degrees high. This is $o(e^{-\Lambda})$ by the definition of $J$ and $p=o(1)$. Thus the error from all nonzero patterns combined is relatively negligible. The bound $1/r$ from the individual binomial denominators alone would be insufficient here.

## 3. Site permutations and ordinary comparison

We check the hypotheses of Double-log to pass from the ordered dimension to the invariant dimension. For any fixed $C_0>0$ the rough ratios of [Median, Section 1](Median.md) imply
\[
            0\le G\le C_0\sqrt{x\log H}
                      \quad\Longrightarrow\quad p\ge H^{-C_1}
\]
for some $C_1$ depending on $C_0$. Indeed start at an atom within $2\sqrt x$ of the mean of size at least $c/\sqrt x$. Propagate to the interval $a<X_1\le a+\sqrt x$ using the homogeneous ratios of cross-term masses, which have log cost at most $C(1+|u|)/x$ per step. The total cost is $O_{C_0}(1+\log H)$ there and the polynomially small additive errors are negligible by the same choice of exponent as in Median. The comparison factors for the endpoint atoms are bounded above and below by constants. There are at least $c\sqrt x$ lattice points in the specified interval. This proves the bound, which contradicts (1) for all sufficiently large $b$.

Take $C_0$ to be the required absolute constant in Double-log. Thus the gap condition there holds, and the width hypothesis holds by enlarging $A$. Its trace estimate gives $T=(1+o(1))K/b!$ and its comparison, proved in [Changing-rank](Changing-rank.md), gives the final assertion. This finishes (2).

The count $V$ concerns orthogonal coordinates in the tail module. The actual $b$ site projections on the centered representation need not commute. The last two sections, using the exact complex and the balanced trace theorem, are what connect these two descriptions.

