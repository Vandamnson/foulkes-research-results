# Ordinary Foulkes using the variation below the first row

Local research draft, 14 December 2026. All comparisons here are in characteristic zero. Independent review is needed.

Let $a<b$, $\lambda=(L,\rho)\vdash ab$ with at most $a$ parts, padding $\rho$ to $r=b-1$ entries. Put $\xi=|\rho|/r$,
\[
 x=\frac{\sum_i(\rho_i-\xi)^2+\sum_{i<j}(\rho_i-\rho_j)}{r^2-1},
 \qquad B=\max(1,\max_i|\rho_i-\xi|/r),\quad w_1=x/B^2 .
\]
**Theorem.** For an absolute $A$ and all sufficiently large $b$,
\[
        w_1\ge A(\log b)^5
       \quad\Longrightarrow\quad
       [s_\lambda]h_b[h_a]\ge b^{b-a}[s_\lambda]h_a[h_b],
                 \qquad [s_\lambda]h_b[h_a]>0.                    \tag{1}
\]
There is no restriction on the first row other than those imposed by the partition itself. This sharpens the sufficient power in [the previous tail argument](../logarithmic-traces/Tail.md). The threshold is asymptotic.

## 1. Balanced traces

Let $H=\log b$, $M=H^{19/4}$ and $J=\log H$. Use degrees $d\le b$ and $n\le b$ sites with full label $(L,\rho)$ of size $nd$, and compute $\xi,x,B$ at tail rank $r=n-1$. As before put $G=d-\xi$, $\sigma=\sqrt x$, $g=G+1/2$, $u=g/\sigma$, $z=G/\sigma$. We claim for any fixed positive $c_0,c_1$,
\[
       x/B^2\ge c_0 H^5,\qquad u\ge c_1 H^{-1/2}
         \quad\Longrightarrow\quad
       [s_{(L,\rho)}]h_n[h_d]=(1+o(1))K/n! .                       \tag{2}
\]
Here $K$ is the full balanced weight multiplicity. If $z$ is above the constant times $\sqrt J$ of [Double-log](../logarithmic-traces/Double-log.md), the trace estimate there proves (2). We treat $z\le C_0\sqrt J$.

Choose an artificial width bound $F=\sqrt{x/M}$ at the starting label, so $w=x/F^2=M$. For a permutation moving $k\ge2$ sites keep its support fixed and split the **tail rank** to $\lfloor r/2\rfloor$ while
\[
                       r>\Theta M\max(1,k/J).                      \tag{3}
\]
The moved sites fit at each split. Use
\[
          \eta=D_1\big(H^{-1}+\sqrt{kM/(r J)}+(M/r)^{1/3}\big)
\]
temporarily for the first split. At subsequent splits use the current $w$ instead of $M$ in the last term **only**. On a retained endpoint with the bounds (4) of [Survival](Survival.md), take $F'=(1+\eta)F$. Then $5/9\le w'/w\le1$ as long as $\eta\le1/5$, in particular $w\le M$.

At any splitting parent, except with balanced probability at most $\exp(-c r\eta^2)$, all three bounds (4) of Survival hold. Indeed use the stopped measure in (5) there. The balanced density relative to it is exactly $e^{h_j-h_r}$ at a stopped endpoint of rank $j$, by the survival identity (7). At this endpoint take the upper width $(1+2\eta)F$, so the working ratio stays within fixed factors of $w$. By (1) there the cost in the logarithm of the density is at most
\[
                            C(r/H^2+w^{2/3}r^{1/3}).
\]
Choose $D_1$ sufficiently large that this cost is at most half of $c_* r\eta^2$ and the cube condition in Section 3 there holds. Then choose $\Theta$ large enough that $\eta\le1/5$ at all splitting parents using (3). The required lower bounds on $w,u$ in Survival follow along all retained prefixes as verified next.

Over the at most $2H$ halvings the first contributions to $\eta$ have bounded sum. The second and third have bounded sums by geometric summation backwards from (3), using $w\le M$. Thus $x,g,F$ stay within constant factors of their initial values and $w\ge c_*' M$, $u\ge c_*'' H^{-1/2}$ and $z\le C_0'\sqrt J$. The same assertions with changed constants hold at first exits by Survival's endpoint bounds. The constants $D_1,\Theta$ can be chosen before these factors because the coefficients in Survival (1) and (5) are absolute. Only the required onset depends on the lower factor margins. This proves the induction on retained prefixes.

When (3) first fails, for $k\ge J$ use [Terminal, (2)](Terminal.md). The cost there is at most $C\Theta k M(1+\log(1+C_0'\sqrt J))/J=o(k M)$ and the saving is at least $c k M$. For $k<J$ the terminal rank is between $\Theta M/3$ and $\Theta M$, since the initial rank is at least $c H^5$ by the true width hypothesis. Thus $n\le C w$ and $x/n\ge c H^{1/4}\ge H^{1/5}$. Terminal (3) gives a saving at least $c M\log H$ after all costs. In either case the terminal normalized trace is at most $e^{-c k M}$ in modulus for some fixed $c>0$.

The normalized trace is the balanced expectation of its value on the retained sites by [Separated, Section 1](../logarithmic-traces/Separated.md). The total discarded mass is at most $2H e^{-c kM/J}$ by the split bound. Summing the resulting normalized trace errors over at most $b^k$ permutations of support $k$ proves (2).

## 2. Ordinary comparison

Return to $n=b,d=a$, and let $S=[s_\lambda]h_a[h_b]$ and $T=[s_\lambda]h_b[h_a]$. The full parameter is
\[
      v_b=\frac{(r^2-1)x+br(G^2+G)}{b^2-1},\qquad
            B_b=\max(1,rG/b).
\]
The second equality uses $a<b$ and the padded zeros. If $G/\sqrt x\le c_2/\sqrt H$, with sufficiently small absolute $c_2>0$, then $v_b/B_b^2$ is at least the required constant times $H$ in [the full-label logarithmic comparison](../logarithmic-bound/Comparison.md). This proves (1) in that case. If $G/\sqrt x\ge C_2\sqrt J$ with sufficiently large $C_2$, Double-log gives a stronger result directly.

Otherwise (2) gives $T=(1+o(1))K_b^*/b!>0$ where $K_j^*$ denotes maximum full weight multiplicity in rank $j$. In this range $G\gg B$ with $G/B\to\infty$. By [Survival, (2)](Survival.md), with $D_r$ the tail dimension, $\log(K_b^*/D_r)\ge-C b\log H$. For $q=b-a$, $l=a-1$, $m=|\rho|$, the dimension comparison [Window, Section 3](../logarithmic-traces/Window.md) gives $\log(D_r/D_l)\ge c q m/(rB)\ge c' q w_1$. In particular $w_1\le C a$, so $l\ge2$ eventually. If $q\ge b/3$ or $qm+m^2 q/(lr)>(r^2-1)x/2$, this gain is at least $c b w_1$, which proves (1) by $S\le D_l$.

In the remaining range $a>2b/3$, $x/2\le x_l=v_l(\rho)\le Cx$ and $B_l(\rho)\le C B$. The source gap is $(L-b)/(a-1)\ge G$ since $L>a+b-1$ for large $b$. Thus (2) applies at the source as well, with changed fixed constants. For every $a\le j<b$ the full-label variance satisfies
\[
   c x\le v_j(\lambda)\le C x(1+J),\qquad
        v_j(\lambda)/(ab/j)^2\le C(1+J)/w_1=o(1).
\]
Use monotonicity of the full variance numerator, the two endpoint bounds, and $x\le C b B$ so $x\le C b^2/w_1$. Choose $A$ in (1) large enough that $c x$ meets the absolute lower threshold in [Comparison, (2)](../logarithmic-bound/Comparison.md). Then $K_{j+1}^*/K_j^*\ge b^{10}$ throughout the range. Consequently
\[
           T/S=(1+o(1))(K_b^*/K_a^*)\,a!/b!\ \ge\ b^{b-a}.
\]
This proves (1).

## 3. A sequence with small full variation

Take $a=b-1$, $m=\lfloor(\log b)^6\rfloor$, $t=\lfloor\sqrt m\rfloor$. For sufficiently large $b$ let
\[
     L=a(t+1),\qquad \rho=((2a)^m,a^{a-2m-t},0^{m+t}).
\]
The total is $ab$, the length is at most $a$, and $G=t$, $B=1+t/a$. As in [Window, Section 4](../logarithmic-traces/Window.md), $x\sim4m$. Thus $w_1\sim4m$ while $v_b/B_b^2\to5$ and $G/\sqrt x\to1/2$. Neither large full variation nor a growing standardized first-row gap is necessary for the new bound. The theorem still leaves cases where the variation is small both before and after the first deletion.

