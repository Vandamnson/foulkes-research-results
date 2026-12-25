# Charging short excess columns at their actual heights

Research draft of 25 December 2026, developed with OpenAI Codex. This proposed proof and its earlier inputs await independent mathematical review and formal verification. Work over $\mathbb C$.

## 1. Comparison

Fix $r\ge2$, put $b>a$, $d=r+b-a$, $c=b+r-1$. For $\lambda\vdash ab$ of length at most $a$ use zero padding. Define
$$
  E=\sum_{i\le a-r}(c-\lambda_i)_+,\quad
  J=\sum_{i\le a-r}(\lambda_i-c)_+,\quad
  H_d=\sum_{i\le\min(d,a-r)}(\lambda_i-c)_+ .
$$
Write $S=[s_\lambda]h_a[h_b]$ and $T=[s_\lambda]h_b[h_a]$.

**Theorem 1.** There are a positive allowance $\eta_r$ and an onset depending only on $r$ such that for all sufficiently large $a$ and every $b>a$,
$$
                \boxed{\quad E+H_d\le\eta_r a
                                      \quad\Longrightarrow\quad S\le T .\quad}
$$
For a longer partition $S=0$ by Pieri. For any fixed $\kappa>0$, after decreasing the allowance and increasing the onset depending also on $\kappa$, there is a $g_0$ such that
$$
 \begin{gathered}
  c\text{ even},\quad g_0\le b-a\le 2\mathrm e^{280}\log b,\qquad
       E+H_d\le\eta_r a,\quad J\ge\kappa a\\
                \Longrightarrow\qquad T\ge a^{d^3}S .             \tag{1}
 \end{gathered}
$$
The constants are nonexplicit. The ordinary conjecture remains open in this work.

Let $\alpha$ be the partition of positive excesses in the first $a-r$ rows, $\tau=\alpha'$, and $L=(\lambda_1-c)_+$. Then
$$
          H_d=\sum_{v=1}^L\min(d,\tau_v)\le dL .
$$
The [first-row comparison including the quadratic case](../quadratic-core/Proof.md#1-statement) charged $dL$. Here each column shorter than $d$ costs only its actual height in the bound, up to a common constant in the proof. On [a positive-source family](#4-a-positive-source-with-growing-gap), $dL/a\to\infty$ while $H_d/a\to0$.

## 2. Where the first-row argument needs a change

Suppose first there are failures of the comparison with $a\to\infty$, $E+H_d=o(a)$. By the [one-sided result](../wide-sites/Proof.md#1-results) we may take $c$ even. The [large-gap argument](../uniform-pairs/Proof.md#2-reductions) permits $b-a\le2\mathrm e^{280}\log b$, hence $d=O(\log a)$, $b\sim a$. Since $L\le H_d$ for $a>r$, bounded $d$ is covered by the previous first-row result. Passing to a subsequence we may take $d\to\infty$. As in [the earlier reduction](../full-rows/Proof.md#2-reduction-and-the-free-spaces), $J+|\delta|=a+r(d-1)+E$ for the last $r$ rows $\delta$. If $J=o(a)$ the [band comparison](../all-pairs/Bottom.md#1-statement) at width three applies. Thus we may assume $J\asymp a$ after another subsequence. Failures of (1) with no such constants can be taken directly in this regime by choosing lower gap and onset at least $j$ and allowance $1/j$ for each $j$.

Use [the free spaces and notation](../full-rows/Proof.md#2-reduction-and-the-free-spaces) of the first-row proof. In target core $F=\mathbb C^d$ the residual sites are the generators
$$
   [f\,;\,\xi]\in\operatorname{Sym}^{d-1+i-j}F\otimes
            \operatorname{Sym}^j W\otimes\bigwedge^iY,
              \qquad (i,j)\ne(0,0),\quad i,j\ge0,\quad j\le d-1+i ,
$$
of parity $i$, with $f$ denoting the combined symmetric slots. Here $W$ has the deficit type $\beta$, and $Y$ has dimension $L$ with prescribed highest type $\tau$. The pure empty variables are denoted by $p$. The operators are the replacements $A$ from deficits to the core and the odd contractions $B,C$ against rows of core and deficit letters respectively. Keep the [small auxiliary and site reserve](../full-rows/Proof.md#3-leaving-room-for-the-core-condition) after setting aside $X_\delta$ empty sites.

Only $E+L=o(a)$ is needed in the following three steps.

1. The source free residual dimensions $N_{n_0}$ sum to $N$, with $S\le C_r a^{G_r-1+r(r-1)/2}N$ and $G_t=\binom{2t-2}{t-1}$. Each count has $n_0\le J/2+o(a)$, so $b-X_\delta-n_0\ge J/2-o(a)$.
2. The [growing-core spread argument](../full-rows/Spread.md#4-growing-dimension) gives $N_{n_0}/2$ independent free vectors or more with core spread $o(a)$, still independent after setting to zero residual coordinates with core support at most $d/4$. In particular the estimate there uses $\sum i^2 n_{ij}\le LJ$ and $d^2a+La=o(a^2)$. Spread is the difference of the largest and smallest parts.
3. Once these vectors have been converted into solutions of all three operator families in $n'=n_0+o(a)$ sites with spread $o(a)$ and independence over the field of the $p$ variables, [filling the empty sites](../full-rows/Proof.md#5-growing-core-dimension) gives the desired gain. Indeed choose $N_{n_0}\ge N/(a+1)$. With $u=\lfloor(b-X_\delta-n')/2\rfloor\asymp a$ the lower bound is
$$
                  T\ge
       \frac{N}{4(a+1)(dc+1)^{d^2}}\binom{u+G_d-1}{G_d-1}.
$$
The binomial is at least $a^{d^5/2}$ eventually. This contradicts either kind of failure.

We prove the conversion in Section 3. The issue is that using the entire product of $dL$ core contractions with one new site per operator need no longer fit.

## 3. Two ways to impose the contractions

Split $Y=U\oplus V$, using the first $k$ letters with $\tau_v\ge d$ for $U$. There are $s=\sum_{v>k}\tau_v$ occurrences in $V$. Thus $dk+s=H_d$. We will use $dk$ contractions on the first group, and treat the $s$ later positions individually. We do not require a change of basis mixing the two groups to commute with this construction. We recover the full highest type at the end by an equivariant restriction.

### Deficits and later positions

Start with the free inputs in Section 2. Use $d$ directions $t_1,\ldots,t_d$ and $R_t=p(t^{d-1})$. Give the $E$ deficit slots separate names by multilinear splitting. For each name $w$ apply
$$
         f\ \longmapsto\ R_t f-\sum_{v=1}^L
                [t^{d-1}w\,;\,y_v]C_{w^*,y_v^*}f .                \tag{2}
$$
This uses the **whole** row alphabet. As in [the deficit calculation](../full-rows/Growing.md#1-deficit-contractions-and-replacements) it kills all $C$, costs $E$ sites and preserves the row weights. Assign the directions cyclically, with counts $e_j\le\lceil E/d\rceil$.

Now split the $s$ later positions using separate names. For precision, replace every $V$ letter by $\sum_i z_i v^{(i)}$ in separate copies of $V$, take the coefficient of $z_1\cdots z_s$ and divide by $s!$. This recovers the original expression on evaluation back. On each multilinear tensor presentation we may use one formal name $v$ per position, retaining the actual argument for evaluation. The $C$ equations hold on each name because a contraction through a linear row substitution is a linear combination of the old contractions, and the other names and their arguments can be left formal.

On a name $v$ put
$$
  L_v(t;x)=\partial_{t,x}
                    \frac{[t^d\,;\,v]}{dR_t},\qquad
  f\ \longmapsto\
      R_t^2\left(f-\sum_{i=1}^d L_v(t;x_i)B_{x_i^*,v^*}f\right).     \tag{3}
$$
Here $\partial_{t,x}$ differentiates in direction $x$. The contraction on $v$ of $L_v(t;x)$ using a core covector $\phi$ gives $\phi(x)$, by differentiating the identity for $\phi(t)$. It contains no deficit. This is the [directional correction](../uniform-pairs/Lift.md#2-correcting-a-single-row-position) with $C$ already imposed. On the single occurrence, two contractions on $v$ vanish. All $C$ and the earlier $B$ equations on different names persist by anticommutation and the odd product rule. In particular (3) can follow (2) even when (2) moved a row letter to a new site. The square clears denominators and costs two sites per position. Cycle the directions again, with counts $h_j\le\lceil s/d\rceil$. Evaluate the later names back into $V$. We have killed all $B$ on $V$.

Use [the alternating blocks](../full-rows/Growing.md#1-deficit-contractions-and-replacements) to impose $A$ on the deficit names, then evaluate them back. They cost $m_A=O(E+d)$ sites. The $B$ equations on $V$ persist since for a deficit changed into a core letter the extra terms in a core contraction are deficit contractions, already zero. The new sites have no rows. The $C$ equations persist as in that construction.

### First letters and a common scalar

Multiply on the left by the odd product
$$
           \prod_{v=1}^k\prod_{j=1}^d [t_j^d\,;\,y_v]
$$
and apply all $dk$ contractions on $U$ as in [the determinant calculation](../full-rows/Growing.md#2-all-core-contractions-at-once). This imposes the missing equations. The product has no $V$ letter, and commuting $A$ through these contractions contributes only $C$. We have used $dk$ more sites. Empty groups use the identity operation.

Evaluate the empty variables at the sum of pure powers, and set all residual coordinates of support at most $d/4$ to zero. Write $t_j=\sum_i Z_{ij}x_i$ with $Z$ block diagonal in ten almost equal blocks. Multiply also by $\prod_j p(t_j^{d-2}x_j)^{l_j}$ before evaluation. For every input the restricted output is the same restricted input times
$$
    d^{dk}(\det Z)^k\prod_{j=1}^d
           \left(\sum_i Z_{ij}^{d-1}\right)^{f_j} Z_{jj}^{(d-2)l_j},
                       \qquad f_j=k+e_j+2h_j .                      \tag{4}
$$
Indeed each of the $dk$ contractions must hit a distinct factor of the odd product. A moved deficit forces a marked site of small support as in the alternating block argument. Each nonidentity term of (3) leaves a pure linear entry on a single block plus at most one additional letter. No subsequent correction on a different name can differentiate it and it has no deficit. It therefore vanishes. In the surviving terms (2) has its usual restriction, with the nonidentity terms again excluded by support. This proves (4) after undoing all multilinear splittings.

Put $M=E+H_d+d=o(a)$. We have $\max f_j=O(M/d)$. The true column degrees are $k+(d-1)f_j+(d-2)l_j$ since $L_v(t;x)$ has degree zero in $t$ and (3) clears by $R_t^2$. Choose $l_j$ minimally to make $(d-1)f_j+(d-2)l_j$ at least $8(d+1)(1+\max f_j)$. Then $\sum l_j=O(M)$ and the final count is
$$
                  n'=n_0+E+2s+m_A+dk+\sum l_j=n_0+o(a).
$$
The [column projection argument](../full-rows/Growing.md#3-detecting-the-scalar-with-small-spread) now applies verbatim to (4) with exponent $k$ on the determinant. It depends on the $f_j$ only through their nonnegativity, the stated bound, and the true degrees. First detect the product without the determinant on block types of largest part $O(M+d^3)$, then shift each block by $k$. The core inputs from the separate last letters cost degree $O(M)$. Formula (3) uses a canonical contraction sum so it polarizes equivariantly in the core. Thus one common polarized input gives spread $o(a)$ and a nonzero common scalar on restriction.

### Recovering the highest type

The final space before imposing a row type is stable under $\mathrm{GL}(Y)\times\mathrm{GL}(W)$ since all $A,B,C$ have been imposed. The restriction in (4) commutes with that product on the entire ambient free space. Take the projection onto the prescribed highest spaces of types $\tau,\beta$ in the output. Explicitly take the compact isotypic projections for the two types followed by torus projection to their highest weights. These projections commute with the core and intertwine the restriction, since they are obtained by averaging the same group actions on both sides. On the restricted input they act as the identity. Hence (4) still recovers independent vectors, even though the construction distinguished the two row groups. The core spread does not increase. The resulting minor at the empty evaluation proves independence over the field of the empty variables. This is exactly the conversion required in Section 2. $\square$

## 4. A positive source with growing gap

Take any odd $d\ge25$ and set
$$
  r=2,\qquad i=2\lceil\sqrt d\rceil,\qquad L=2^{d^2},\qquad
  a=(i+1)L-2(d-1),\qquad b=a+d-2,\qquad c=a+d-1 .
$$
Use
$$
                  \lambda=(c+L,(c+i)^L,c^{a-3-L},0^2).
$$
The area is $ab$ since $J=(i+1)L=a+2(d-1)$. Here $c$ is even, $E=0$, and
$$
         \frac{H_d}{a}=\frac{L+(d-1)i}{a}\longrightarrow0,\qquad
         \frac{dL}{a}\longrightarrow\infty .
$$
The fraction of the excess above any fixed extra width tends to one. Also $d=o(\log b)$ and $J\sim a$. Thus (1) gives $T\ge a^{d^3}S$ for every sufficiently large odd $d$.

We show $S>0$ for every indicated $d$. On the binary core use $L$ sites of row degree $i$ with the first $i$ row letters and one site of row degree $L$ with all row letters. They commute, are highest in the row slots and give $\tau=((L+1)^i,1^{L-i})$. Use the [binary quadratic products](../quadratic-core/Proof.md#5-a-family-with-growing-excess-width-and-positive-source) of second parts two and four in symmetric degree $i+1$. Take $(d-1)/2$ of the latter and $(L-d+1)/2$ of the former. This gives a nonzero highest polynomial on the first $L$ sites of second part $L+d-1$ and weight difference $(i-1)L-2(d-1)>0$. The remaining site has core module $\operatorname{Sym}^{L+1}\mathbb C^2$. Its variable is independent since $i<L$. Combine by binary Pieri with one extra box in the second row. The resulting weight difference is
$$
                 (i-1)L-2(d-1)+L+1-2=iL-2d+1=a-L-1 .
$$
Pair with exactly that many empty variables by special linear duality. Since $i\ge10$, the empty degree is at least $8L-1$. The [projection from commuting sites](../beyond-pairs/Proof.md#3-passing-from-even-coordinates-to-solutions) applies with $L$ row letters and core dimension two. This proves positive source and completes the example.
