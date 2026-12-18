# Exact first coefficients at the exterior boundary

Local research draft, 15 December 2026. This sharpens the weight separation in [the earlier edge comparison](../binary-holes/Edge.md). Work in characteristic zero. No parameter is required to stay fixed.

## 1. A finite criterion

Let $2\le a<b$, $q=b-a$, $\lambda\vdash ab$ of height at most $a$, with $\lambda_2\ge1$. Pad by zeros to $a$ rows. Let $l$ be the number of zeros, and let $\rho$ be the list of positive differences $\lambda_i-1$ for $i\ge3$, in the given order. Write
\[
 p=|\rho|,\quad w=\rho_1,\quad R=a-p-l,\quad
 W=\max(w,2w-3),\qquad
 J=\lambda_2-1-\binom R2-\sum_i\binom{\rho_i}{2}.
\]
Take $w=0$ for the empty list. Set $S=[s_\lambda]h_a[h_b]$, $T=[s_\lambda]h_b[h_a]$. At $p=0$ we have equality by [the column identity](../binary-holes/Edge.md). For $p>0$ assume
\[
                           R>W,\qquad J<R-W .                      \tag{1}
\]
Then **$S\le T$**, with **strict inequality exactly when $J\ge l+1$**. In particular both coefficients are zero at $J<0$. At $J=l+1$ in this range the difference is one.

More precisely let $Q_j=\prod_{i=1}^j(1-t^i)$ and
\[
        P_{\rho'}(t)=\prod_{u\in\rho'}(1-t^{\operatorname{hook}_{\rho'}(u)})^{-1}.
\]
Then
\[
 \begin{split}
 S&=[t^J]\,\frac{(1-t)P_{\rho'}(t)}{Q_{p+l+q}Q_l},\\
 T&=[t^J]\,\frac{(1-t)P_{\rho'}(t)}{Q_{p+l}Q_{l+q}}.                  \tag{2}
 \end{split}
\]
The right sides are interpreted as zero for negative $J$. The condition is independent of the gap. Indeed one may take $q$, $p$ and the number of changed rows all large. For example take $a=4u+4$, $l=0$, $\rho=(1^u)$ and $\lambda_2=2+\binom{3u+4}{2}$ at any $u\ge1$, setting $\lambda_1$ by the area. This is always a partition for $b>a$, since at $b=a+1$ one has $ab-2\lambda_2-(a-2+u)=7u^2+10u+2$ by expansion. Here $J=1$, so $T-S=1$.

## 2. The maximum binary weight

Use [the exact character separation](../binary-holes/Comparison.md) at $c=1$. The small positive label is $\rho$ and the deficit is a column of length $y=l$ on the source and $y=l+q$ on the target. As there, let $n,f$ be the site number and degree, $(a,b-1)$ or $(b,a-1)$. Write $E=p+y$ and $H=f+1-n+E$. Both sides satisfy
\[
                       n-E=f+1-H=R .
\]
Thus the maximum $E$ of the number of colored sites is at most $n$. At this maximum the binary term is exactly
\[
             \bigwedge^{H}U_f\ \otimes\
                    \mathbf S_{\rho'} U_{f-1}\ \otimes\
                    \operatorname{Sym}^{y}U_{f+1}.
\]
The Schur factor exists since $w\le p\le a-1\le f$. Its maximum weight, combined with the other two, gives
\[
      M=H(f+1-H)+Ef-p+y-2n(\rho'),\qquad
                      n(\rho')=\sum_i\binom{\rho_i}{2}.
\]
On both sides $M=(2(p+l)+q)a-(p+l)^2-2p-2n(\rho')$. If $k=\lambda_1-\lambda_2$, the area equation gives
\[
                              M-k=2J.                              \tag{3}
\]

We show that every term using $s=E-t$ colored sites with $t\ge1$ has weights at most
\[
                         M-t\big(2R-1+t-2W\big).                   \tag{4}
\]
One may use separate components of the exterior and contraction prefactors at fixed small degrees. These are signed genuine characters. Coefficients in the two small alphabets can be taken by the usual decomposition of tensor products. In each nonzero such contribution the uncolored binary factor is $\bigwedge^{H-t}U_f$, interpreted as zero for negative exponent. The loss in maximum from replacing $H$ by $H-t$ is $t(f+1-2H+t)$, which by itself could be negative.

Let $r_P,r_Y$ be the numbers of small positive and deficit letters supplied by the prefactor in (1) of [Comparison](../binary-holes/Comparison.md). Let $i_P,i_Y$ be those supplied by its two products crossing a binary letter. The remaining product uses equal numbers of each kind, so $r_P-r_Y=i_P-i_Y$. The binary weight of the prefactor is at most $i_P+i_Y$. The colored degrees total $p-r_P,y-r_Y$. Ignoring exterior restrictions the colored binary weights therefore sum to at most $s f-p+y+r_P-r_Y$. After including the prefactor this gives
\[
                           s f-p+y+2i_P .
\]

There is an additional loss on the group of sites with exactly one small positive letter and no deficits. By exterior Cauchy their small positive label $\delta$ forces the binary factor $\mathbf S_{\delta'} U_{f-1}$. This subtracts $2n(\delta')$ from the last bound. We have $\delta\subseteq\rho$ because every other small positive factor is polynomial and the total label is $\rho$. Write
\[
            \Delta=(p-r_P)+(y-r_Y)-s=t-r_P-r_Y\ge0 .
\]
For a site with $i$ small positive and $j$ deficit letters, $i+j\ge2$, the small positive type is a symmetric power of degree $i$. Indeed the group of identical site types embeds in its tensor power, so each such site can be separated for an upper bound. By Pieri its contribution to growing $\delta$ toward $\rho$ is a horizontal strip, using distinct columns. The contribution of each added box to $n(\rho')-n(\delta')$ is its column index minus one. Thus the strip contributes at most
\[
                 i w-i(i+1)/2\le W(i+j-1).
\]
For $i\le1$ this is immediate. For $i\ge2$ one has $w\ge i$, and subtracting the left side from $(2w-3)(i-1)$ gives $(i-2)w+(i-2)(i-3)/2\ge0$. The prefactor's $r_P$ boxes contribute at most $(w-1)r_P$, since all its polynomial factors can be added last. Summing the strip bounds gives
\[
           n(\rho')-n(\delta')+i_P\le W\Delta+w r_P\le W t .
\]
Combining the uncolored and colored bounds gives a loss of at least $t(f+1-2H+t)+tf-2Wt=t(2R-1+t-2W)$, as claimed. Each term is therefore at least $2(R-W)$ below $M$ in maximum weight. By (1) and (3), none can contribute to the required binary Weyl difference. This proof makes no size estimate on a character expansion.

## 3. The coefficient calculation

At $J\ge0$ in (1), all numerator factors in the principal specializations of the three surviving characters start above $J$. Indeed for the exterior factor the first possible numerator degree is $f+2-H=R+1$. For the symmetric power it is $f+2$. For the Schur factor it is at least $f+1-w\ge a-w\ge R$. The normalized denominators are $Q_H,Q_y$ and the hook product, respectively, by the formulas in [Edge](../binary-holes/Edge.md). Multiplication by $1-t$ gives the binary Weyl difference, proving (2).

Telescope from $(l,p+l+q)$ to the sorted pair with entries $(p+l,l+q)$. A step from $(u,v)$ to $(u+1,v-1)$ contributes
\[
           \frac{t^{u+1}(1-t)(1-t^{v-u-1})P_{\rho'}(t)}
                                     {Q_{u+1}Q_v}.
\]
The two numerator factors after $t^{u+1}$ cancel a factor of $Q_{u+1}$ and one of $Q_v$, respectively. There is at least one step since $p,q>0$. The first starts in degree $l+1$ with coefficient one and no later step starts as early. Since the nonempty partition $\rho'$ has a hook of length one, that first step is positive in every degree at least $l+1$. This proves all assertions.

