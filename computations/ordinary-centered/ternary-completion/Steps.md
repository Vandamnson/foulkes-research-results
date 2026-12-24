# Measuring deviations through row a in the ordinary Foulkes comparison

Research draft of 23 December 2026. This is a separate deduction from [the completion argument](Completion.md) and the earlier asymptotic comparison drafts cited below. All require independent mathematical review. We work in characteristic zero.

## 1. Results

Let $b>a$, $g=b-a$ and $\lambda=(A,B,q,\ldots)\vdash ab$, with zeros appended. Write
$$
 \begin{aligned}
     S&=[s_\lambda] h_a[h_b],& T&=[s_\lambda] h_b[h_a],\\
     d_r&=\sum_{j=4}^a|\lambda_j-r|,&
     U_0&=\min\{a,\max((Bq)^{1/3},a/(\log a)^{2/3})\}.
 \end{aligned}
$$
Use natural logarithms. If $\ell(\lambda)>a$, then $S=0$ by Pieri.

**Theorem 1.** For some absolute $\epsilon>0$ and all sufficiently large $a$, either of the following implies $S\le T$ for every $b>a$.
$$
 \boxed{
 \begin{array}{ll}
   d_r\le\epsilon a &\text{for some positive odd integer }r,\\
   d_r\le\epsilon U_0 &\text{for some positive integer }r .
 \end{array}}                                                               \tag{1}
$$
The first three rows and the gap are unrestricted, and $r$ may grow. With at most $a$ rows, the previous cost through row $b$ was $D_r=d_r+rg$. We remove the entire $rg$ term. In particular $d_r\le\epsilon a/(\log a)^{2/3}$ suffices for both parities. The [separate bound with no charge for missing rows at base one](Completion.md#1-results) remains available.

**Theorem 2.** Fix $0<\delta<1$. For some $\eta_\delta>0$ and all sufficiently large $a$ depending on $\delta$, take any positive odd $r$ with $n_s=a-d_r>0$. If
$$
    \min\{r,d_r\}\le(1-\delta)a,\qquad
                       Bq\le(2/9+\eta_\delta)n_s^3 ,                           \tag{2}
$$
then $S\le T$. In particular $r\le a/2$ suffices for the first restriction with $\delta=1/2$. Compare [Corollary 4 of the completion argument](Completion.md#9-a-uniform-product-interval), which uses $b-D_r=n_s-(r-1)g$ in place of $n_s$ and has no first restriction.

All these constants are existential. Neither conclusion gives the unrestricted comparison.

### The comparison path

The rectangle of width $r$ requires $r$ new deficit letters each time the outer degree rises by one. We allow the inner degree to drop by several units at that step. Only a small fraction of the new rows must be paid for before reaching inner degree $a$. The remaining changes follow by multiplication by a pure highest vector. The point of this note is to verify that the earlier coefficient estimates apply to these unequal changes of degree.

## 2. Restrictions on a sequence of failures

For (1) suppose there are failures with $a\to\infty$ and $d_r=o(a)$ at odd $r$, or $d_r=o(U_0)$ at even $r$. For (2) suppose there are failures satisfying the stated first restriction with fixed $\delta$ and $Bq\le(2/9+o(1))n_s^3$. When proving (2) we may take $r\ge3$ by Corollary 4 just cited, since $n_s=b-D_1$ at $r=1$.

By the [relative gap](../relative-gap/Ratio.md#1-main-assertion-and-inputs) and [second row](../quadratic-second/Second.md#1-result-and-outline) estimates, $g=o(a)$ and $B=o(a^2)$. The [full column comparison](../three-blocks/Comparison.md) gives $\lambda_a<6g$ on a failure, also for $g\le3$ by the small gap results cited there. Consequently
$$
                   r\le\lambda_a+d_r<6g+d_r .
$$
In (1) this gives $r=o(a)$, and in (2) it gives $r\le(1-\delta/2)a$ eventually if the restriction is on $d_r$. The same upper bound is immediate if the restriction is on $r$.

In (1) the height is $a-o(a)$ and in (2) it exceeds $2a/3$, by counting missing rows through $a$. Thus $q\gtrsim a$ by [the height estimate](../tail-prefix/Prefix.md#2-two-previous-estimates-and-a-short-initial-sum). The area $p$ below row two satisfies
$$
                  (a-3)r-d_r\le p\le q+ar+d_r .
$$
Since $q\le B=o(a^2)$, the upper bound on $r$ gives $A\gtrsim a^2$ in both cases. Apply [the first row estimate](../binary-minors/Minors.md#1-the-first-row) and [redistribution](../redistribution/Comparison.md#1-the-proposed-bound) to obtain
$$
 \begin{gathered}
       p<a^{9/5}(\log a)^5,\qquad B\gtrsim a^2/(\log a)^2,
            \qquad r=O(a^{4/5}(\log a)^5),\\
       M=B-r\sim B,\qquad Q=q-r\sim q,\qquad
             Q=o(M),\quad W=(MQ)^{1/3}\gtrsim a/(\log a)^{2/3}.               \tag{3}
 \end{gathered}
$$
In particular $q>r$, $r=o(\min(a,W))$, and the area outside the first row is $o(a^2)$. Every intermediate degree pair with both entries asymptotic to $a$ therefore gives a legal adjusted first row.

For odd $r$ the [exterior support estimate](../ternary-exterior/Exterior.md#2-the-discrete-minimum) at the source gives
$$
                   (M+n_s/2)(Q+n_s/2)\ge2n_s^3/9.                             \tag{4}
$$
In (1) we have $n_s\sim a$, hence $M/n_s^2\to0$. In (2), $n_s\gtrsim W$ and $M/n_s^2\lesssim (M/Q^2)^{1/3}=o(1)$. In either case $Q/n_s\to\infty$ by (4), and $\liminf MQ/n_s^3\ge2/9$. In (2) the ratio tends to $2/9$. In (1) we pass either to this limit or to a subsequence with $\liminf MQ/a^3>2/9$.

## 3. Steps and their parameters

Keep all parts after the first fixed and adjust the first to the new total degree. For a step
$$
          (n,c+e)\longrightarrow(n+1,c)
$$
let $S_i,T_i$ be the corresponding multiplicities at the two ends, in that order. The step index $i$ starts at zero, with $n=a+i$, $c\ge a$ and $n,c\sim a$. Let $\gamma,\mu$ be the positive differences and reversed positive deficits from $r$ among rows four through $a$. The step uses
$$
 \begin{gathered}
   \mu_i=(r^i,\mu),\qquad \mu_{i+1}=(r,\mu_i),\\
   D_i=|\gamma|+|\mu_{i+1}|=d_r+(i+1)r,\qquad
          N_i=n+1-D_i=n_s-(i+1)(r-1).
 \end{gathered}                                                               \tag{5}
$$
Whenever $r=1$ in (1) the [first theorem of the completion argument](Completion.md#1-results) already applies, since $d_1=o(a)$ forces $\ell(\lambda)\sim a$ and $m=o(a)$. In the rest take $r\ge2$.

Choose a real scale $H$ and use $J=\lceil gH/(ar)\rceil$ steps, splitting $g$ into $J$ positive integers $e$ as evenly as possible. Our choices below have $0<H\le a$, so $1\le J\le g$ and
$$
                 Jr\le r+gH/a,\qquad e\le1+ar/H.                             \tag{6}
$$
This reaches $(a+J,a)$. Subsequent increases in outer degree reach $(b,a)$ by multiplication by a pure highest vector.

* For (1) at odd $r$ use $H=a$. Then $D_i=o(a)$ and $e\le 1+r$.
* For (1) at even $r$ use $H=\min(a,W)$. By (3), $U_0\asymp H$, so $D_i=o(H)$ and $e=O(ra/H)$.
* For (2) take $H=n_s$. Then $r=o(n_s)$ by (3), $Jr=o(n_s)$, $N_i\sim n_s$ and $e=O(ra/n_s)=O(rQ/n_s)$.

We will show $S_i\le o(1)T_i$ along every sequence of selected steps under these hypotheses. If a violating step occurred infinitely often, selecting it would give a contradiction. This proves both claims once the three estimates below are established.

## 4. The critical odd case

Assume $r\ge3$ odd and $MQ/n_s^3\to2/9$. In either theorem, $N_i\sim n_s$ by (5)–(6). Thus with $X=M/N_i$, $Y=Q/N_i$,
$$
     X Y/N_i\to2/9,\quad Y\to\infty,\quad Y=o(X),\quad
                    a/N_i=O(Y),\quad e=O(rY).
$$
Use [the two-color proof in the completion argument](Completion.md#32-larger-odd-lengths) at the following parameters.

| Input | Here |
|---|---|
| Outer degrees | $n,n+1$ |
| Parameters of the unmarked products $V$ | $C+e,C$ where $C=c-r+1\sim a$ |
| Deficit partitions | $\mu_i,\mu_{i+1}$ |
| Baseline count at the target | $N_i$ |
| Extra labels and extra unmarked count at the source | $l_0=r$, $s_0=r-1$ respectively |

These values follow by the same character identity, since the inner degree enters only through its cap after removing $r$ columns. In particular the count shift is $r-1$ regardless of $e$. Sections 2–5 of that argument use $C\asymp a$, $C\gtrsim N_i$, $r\le 3(r-1)/2$ and the displayed scales. The support test and each ordered insertion are unchanged. The cost of every additional marked site of degree $j$ is at least $C-j$.

In [Section 6.2](Completion.md#62-additional-marked-sites-and-the-larger-odd-source), replace the number of new diagonals by $e$. At the completed radii $\alpha N_i\asymp wY$, $\beta\asymp w/Y$, $w\to\infty$. The unmarked extra product and the sum over all additional marked profiles now have log upper bounds of order at most
$$
             e(1+Y/w)\exp(w-c_1 wY)=o(r)
$$
with $c_1>0$, because $e=O(rY)$. They are absorbed by $\exp(-w(r-1)/2)$ from the extra count. The estimate for the corrections on the target side needs no change. Consequently $S_i\le o(1)T_i$, including the case of a vanishing principal sum.

## 5. The regular odd case

This case occurs in (1) when $\liminf MQ/a^3>2/9$. We give the parameter changes in [the regular exterior estimate, Proposition 4](../ternary-exterior/Exterior.md#4-the-exterior-calculation-above-the-threshold), denoted O. Use $X=M/a$, $Y=Q/a$, $\rho=a/(XY)$ and the radii
$$
           x=\exp(-s/X),\quad u=\exp(-t/Y),\quad z=\rho\exp(w).
$$
We have $Y\to\infty$, $Y=o(X)$, $X=o(a)$, and on subsequences $\rho\to\rho_0<9/2$ including zero. Write $V_d^-,J_{d,\eta}^-$ for O (4), with $d=c-r$. Use
$$
             U_T=V_d^- J_{d,\mu_{i+1}}^-,\qquad
             U_S=V_{d+e}^- J_{d+e,\mu_i}^- .
$$
The expressions for $S_i,T_i$ use $z$ powers $n,n+1$. The proof of O (8)–(9) applies separately at either cap since $d,d+e\sim a$, $D_i=o(a)$, $zXY\asymp a$, and the single-site terms at positive degree have the same sign in both products. In particular the log correction of the marked factor is $O(D_i(D_i+1)/a)$ with the same analytic bound, and changes by $O((D_i+1)/a)$ upon adding one box.

At the target minimize $a(s+t)+\log U_T-(n+1)\log z$. Subtract the parameter-independent term $\log(f_\gamma f_{\mu_{i+1}} a^{D_i})-(n+1)\log\rho$, where $f_\nu$ denotes dimension divided by $|\nu|!$. The limit after division by $a$ is O (11) since $(n+1)/a\to1$. In particular at $\rho\to0$ the actual count multiplies $\log\rho$ in the subtraction. Thus the same compactness and derivative arguments give an interior minimum. The Fourier rectangle and the exceptional error in O (13) depend on the scales and $D_i$, with both caps containing the rectangle $[X,2X]\times[Y,2Y]$. The target has all three stationary phases. The source only needs the absolute upper bound. Hence O (14) gives
$$
                 T_i>0,\qquad S_i/T_i\lesssim z U_S/U_T .
$$
The power of $z$ here is one.

The real log cost of adding $e$ diagonals in the unmarked product is $O(e zY\exp(-c_2 a/X))=o(r)$ since $zY\asymp a/X$ and $e=O(r)$. On the marked product the diagonal interpolation in O (8) costs $O(D_i e\exp(-c_2 a/X)/X)=o(r)$. Its small parameter $e\exp(-c_2 a/X)/X$ tends to zero since $e=O(r)=o(a)$. Adding the $r$ boxes at fixed cap, the real product ratio therefore satisfies
$$
      \frac{U_T}{U_S}=
          \frac{f_{\mu_{i+1}}}{f_{\mu_i}}
                 (z H_{d+1})^r\exp(o(r))
         \ \ge\ (c_3 a/D_i)^r\exp(o(r)),                                     \tag{7}
$$
where $H_j=\sum_{v+l\le j} x^v u^l$. We used $zH_{d+1}\asymp a$ and branching, since $f_{\mu_{i+1}}/f_{\mu_i}\ge D_i^{-r}$. As $z$ is bounded above and $D_i=o(a)$, this proves the desired estimate.

## 6. The even case

Use [the even block argument](../ternary-deviations/Deviation.md), denoted E. Its formulas (4)–(5) apply with target data $(n+1,d,\mu_{i+1})$ and source data $(n,d+e,\mu_i)$, where $d=c-r\sim a$. In particular at count $k$ the two scalar factors are $G_d(n+1-k;x)$ and $G_{d+e}(n-k;x)$, respectively. Use $D_i$ for the upper bound on the number of exceptional labels. Pass to a subsequence where $W/a\to0$ or $W\gtrsim a$.

### 6.1. When $W=o(a)$

As in E, Sections 3–7 take $X=M/W$, $Y=Q/W$. Thus $XY=W$, $Y\to\infty$, $Y=o(X)$ and $D_i=o(W)$. The one-orientation minimum and coefficient equivalent E (14)–(21) hold separately at either endpoint. Indeed both outer degrees and caps are asymptotic to $a$. The maximum there uses counts up to $K_0 W=o(a)$, so the scalar argument stays asymptotic to $a$ throughout. The cap in the geometric sums satisfies $d/X\sim a/X\to\infty$ and the real and complex bounds on the exceptional factor use $D_i=o(W)$. The limiting Hessian and the limit $s,t\to\tau=\zeta(3)^{1/3}$ are common to both endpoints.

For comparison of the minima, $e=O(ra/W)$ and $a/X=(a/W)Y$. Thus the three bounds for changing the cap in [E, Section 7](../ternary-deviations/Deviation.md#7-comparing-the-minima) become
$$
      O(eY\exp(-c_4a/X)),\qquad
      O(D_i e\exp(-c_4a/X)/X),\qquad O(e\exp(-c_4a/X)),
$$
respectively for the unmarked factor, marked factor and scalar maximum. Each is $o(r)$ by the preceding scale identities. The interpolation parameter $e\exp(-c_4a/X)/X$ tends to zero since $r=o(W)$. Changing outer degree by one in the maximum costs $O(\exp(-c_4 a/X))$ by E (13). The one-box changes still cost $O(r(D_i+1)/W)=o(r)$ in total for the log correction. Evaluating at the two minimizers as in E gives
$$
          T_i/S_i=\frac{f_{\mu_{i+1}}}{f_{\mu_i}}
                     (W/\tau^2)^r\exp(o(r)).
$$
Both coefficients are positive eventually by E (21). Since $D_i=o(W)$, the ratio tends to infinity.

### 6.2. When $W\gtrsim a$

Here $e=O(r)$, $D_i=o(a)$. The hypotheses E (24) hold by (3) and $W^3=MQ\gtrsim a^3$. Use $X=M/a$, $Y=Q/a$. As in [E, Sections 9–11](../ternary-deviations/Deviation.md#9-when-the-number-of-sites-constrains-the-main-product), use the target maximum over $0\le k\le n+1$ with scalar factor $G_d(n+1-k;x)$. In E (26)–(28) replace the outer degree $b$ by $n+1$ in all count terms, including its multiple of $\log\rho$ in the constant subtraction. The scale in the two spatial terms remains $a$ since $M/X=Q/Y=a$. The limits, the stationary point and the Fourier estimates are unchanged, since $(n+1)/a\to1$, $d/a\to1$, and $D_i=o(a)$. The estimates for the scalar factor in E (31)–(34) only concern this target. In particular the lower bound E (35) still holds.

In the source bound E (36), monotonicity of the Gaussian polynomial for real $x$ gives, for $k\le n$,
$$
       |G_{d+e}(n-k;x')|\le G_d(n+1-k;x)\exp(C e\exp(-c_5 a/X))
$$
for $|x'|=x$. Increase the count and then bound the last $e$ product factors, using $d\sim a$. This gives the same upper estimate with $\exp(o(r))$ in place of the scalar comparison factor. The source Fourier bounds there require no source centering. The cap changes in the remaining two products have the same order as those preceding (7), since $zY\asymp a/X$ also in this regime. The $r$ one-box estimates and branching again yield the lower bound in (7) for the ratio of the corresponding real products in E. By E (35)–(36), $S_i/T_i\to0$. This proves (1)–(2). $\square$

## 7. A growing gap for both parities

Let $a\to\infty$ and take either of the two consecutive integers $r=\lfloor a^{1/3}\rfloor,\lfloor a^{1/3}\rfloor+1$. Set
$$
 \begin{gathered}
 g=\lfloor a^{3/4}\rfloor,\quad b=a+g,\quad h=\lfloor a/\log a\rfloor,\quad
 M=\lfloor a^2/\log a\rfloor,\quad Q=\lfloor a\log a\rfloor,\\
       \lambda=(A,M+r,Q+r,(r+1)^h,r^{a-3-h}),\qquad |\lambda|=ab .
 \end{gathered}
$$
These are legal partitions eventually. Then $U_0\sim a$, $d_r=h=o(a)$, while $D_r\sim a^{13/12}$. In fact the unique median of rows four through $b$ is $r$, so no other width reduces $D_r$. The grouped estimates of Sections 5 and 6.2 apply directly since $MQ/a^3\to1$. They give $T>0$ eventually and $S/T\to0$. Here the target of the first step is positive by the corresponding lower bound, and pure highest weight multiplication and the remaining comparisons preserve that lower bound for the final target.

### 7.1. An individual step can decrease at small degrees

With fixed tail $(5,4)$ the step from $(5,5)$ to $(6,4)$ **decreases** the multiplicity from three to two. For example, the [exact calculation](steps.py) gives
$$
\begin{array}{c|c|c}
 (n,c) & \text{partition} & [s_\lambda]h_n[h_c]\\ \hline
 (4,7)&(19,5,4)&1\\
 (5,5)&(16,5,4)&3\\
 (6,4)&(15,5,4)&2\\
 (7,4)&(19,5,4)&3
\end{array}
$$
The original endpoints satisfy the ordinary comparison. These values can be computed by multiplying $\prod_{v+i\le c}(1-zx^v u^i)^{-1}$, multiplying by $(1-x)(1-u)(1-u/x)$, and extracting $z^n x^5 u^4$. Thus no argument here gives monotonicity of every finite grouped step.
