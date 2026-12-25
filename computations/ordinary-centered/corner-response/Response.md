# A correction to the content bound in a character calculation

Research draft of 24 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. This is a proposed lemma for the ordinary Foulkes comparison. It uses the [earlier pattern recurrence](../cycle-roots/Characters.md), and awaits independent review. The [application to finite caps](Letters.md) explains why the sign of the content matters.

## 1. Statement

Fix $0<\sigma\le10^{-7}$, $\sigma/10^{18}\le d\le\sigma/10^6$. Put
$$
 H=a^{1-\sigma},\qquad a^{-6\sigma/5}\le\tau\le a^{-\sigma},\qquad \Lambda=\log a,\qquad
 K=\lceil a^{20\sigma}\rceil .
$$
Use one or two colors, each designated large or small, as in [the earlier character estimate](../cycle-roots/Characters.md#1-statement). In color $i$ take a shape $\nu_i$ of size $D_i$, width $w_i$ and height $b_i$, both sides at most $1.1H$, with zero sides allowed. Write
$$
 B_i=\begin{cases}
  8a\Lambda^{10} &\text{large},\\
  8a^{1-10^5d} &\text{small},
 \end{cases}\qquad D_i\le B_i/8.
$$
For power sums $q_{ik}$ of degree $k$ let
$$
 d_\nu=f^\nu/|\nu|!,\qquad
 {\cal P}(U)=\left(\prod_i d_{\nu_i}^{-1}[s_{\nu_i}]\right)
                  \exp\left(\sum_i q_{i1}\right)U,\qquad
 Z={\cal P}(e^G),\qquad \langle U\rangle= {\cal P}(U e^G)/Z.
$$
Take $G$ with homogeneous parts $G_l$ for $l\ge2$ of coefficient sum in absolute value at most $a^{1-l+150dl}$. Only small colors may have singletons $q_{i1}$ in these terms. In addition allow a degree-two polynomial of norm $\le a^{-2+300d}$ without this restriction. Use the full $G$ including that polynomial in the following definitions.
$$
 A_i=1+\langle\partial_{q_{i1}}G\rangle,\qquad
 B_i^*=2\langle\partial_{q_{i2}}G\rangle,\qquad
               r_i(c)=\frac{c}{A_i+(B_i^*/A_i)c}.                            \tag{1}
$$
Here and below the asterisk distinguishes a coefficient from the dimension bound $B_i$. We will prove $A_i=1+o(1)$ and $|B_i^*|\le a^{-1+500d}$. We use only terms of finite degree at each extraction. In particular coefficients can be truncated beyond $2\sum_i B_i$ in (1).

In color $i$ choose $U_i\in[.9H,1.1H]$. Allow a total of at most $a^{3\sigma}$ factors of the two forms
$$
       \prod_{x\in X_i}(1-zx/C),\qquad \prod_{x\in X_i}(1+zx/C)^{-1}.
$$
Write $R(z)$ for their product. Suppose for every color and each of its centers
$$
       \max\{|r_i(w_i)|,|r_i(-b_i)|\}\le(1-8\tau)U_i,\qquad
                              |C|\ge(1+4\tau)U_i.                             \tag{2}
$$

**Theorem 1.** For large $a$ and $|z|\le1+\tau$ there is a holomorphic log
$$
     J(z)=\log\langle R(z)\rangle,\qquad J(0)=0,\qquad |J(z)|\le a^{8\sigma}.
                                                                                \tag{3}
$$
It is real for real data and real $z$. For a corner deletion in color $i$ of content $c$ (column minus row), writing a minus sign for the smaller shape, we have
$$
 \frac{Z}{Z_-}= A_i+(B_i^*/A_i)c+O(a^{-17\sigma/10}),\qquad
                        |J(z)-J_-(z)|\le a^{-1/2}.                            \tag{4}
$$
All arrays and centers are held fixed. For $J_-$ use the same disk, even if (2) is met with equality for the larger shape. The proof works with $7\tau$ in place of $8\tau$ in (2) for an individual log. More precisely if $F(z)=\langle R(z)\rangle$, then
$$
              \sum_{j>K}|[z^j]F|(1+\tau)^j\le \exp(-a^{15\sigma}).            \tag{5}
$$

For comparison the [uncorrected argument](../cycle-roots/Characters.md#4-weights-for-short-patterns-in-the-full-series) requires space between the side lengths and all centers that absorbs the ordinary effect of a transposition. Here the correction $B_i^*c/A_i$ can exceed $\tau$. One must use both signs of $c$ in (2). The estimate concerns the normalized Schur coefficient at fixed auxiliary variables. It does not estimate a subsequent integral over those variables.

## 2. Insertions normalized on the full set

Use a distinguished label of color $i$ in the full product of symmetric groups on the $D_i$ labels of each color, with $D_i>0$ in the chosen color. Let $S$ be the central sum for $\exp(\sum q_{j1}+G)R(z)$ as in [the block construction](../cycle-roots/Characters.md#2-permutations-with-a-distinguished-letter). Thus the scalar of $S$ on the full type is $ZF(z)$. The unused labels have weight one. The blocks have log
$$
            G+\sum_{j,k} u_{jk} z^k q_{jk},\qquad
             k|u_{jk}|\le a^{3\sigma}((1+4\tau)U_j)^{-k}.                    \tag{6}
$$
Use formal series in $z$ for now. Inversion of $Z$ is justified in Section 3.

Let $T_{l,\lambda}$ denote the sum with an inserted cycle of length $l$ **containing the distinguished label**, and a disjoint prescribed list $\lambda$ of ordinary cycles, divided by the full scalar $ZF(z)$. Use all injections on the ordinary positions, with the remaining labels carrying the same block sum. The distinguished position is prescribed, including for $l=1$. This differs from the previous $M$ by the factor $S_{\rm smaller}/S$ on each branch. The operators commute with permutations fixing the distinguished label. Restricted to a branch they are scalars by multiplicity-free restriction in that color. We work on a branch of content $c$, so the distinguished Jucys–Murphy sum acts by $c$. Write $T_l$ for an empty ordinary list, $q_\lambda$ for the monomial of a list, and allow a polynomial in the second subscript by linearity. Write $C_\lambda$ for the normalized **ordinary** insertion on the full set, without a distinguished letter. For a nonempty list with one specified cycle $(i,l)$, the trace formula is
$$
               C_\lambda=D_i\sum_c p_c T_{l,\lambda\setminus(i,l)}(c),
                   \qquad p_c=f^{\nu_i-\square_c}/f^{\nu_i}.                 \tag{7}
$$
Indeed one may choose any of the $D_i$ images of its first letter, then average over branches. This gives zero when no such label exists. Also $C_{\varnothing}=1$.

Put $P_{ik}=k\partial_{q_{ik}}G$, $V_{ik}=P_{ik}+ku_{ik}z^k$. Two identities are
$$
\begin{aligned}
 C_\lambda
    &=T_{1,\lambda}
       +\sum_{(i,h)\in\lambda} h T_{h,\lambda\setminus(i,h)}
       +\sum_{k\ge1} T_{k,q_\lambda V_{ik}},                                  \tag{8}\\
 c T_{l,\lambda}
    &=T_{l+1,\lambda}+\mathcal D_{l,\lambda}
        +\sum_{k\ge1} T_{l+k,q_\lambda V_{ik}}\qquad(l\ge1).                  \tag{9}
\end{aligned}
$$
In (8) the distinguished label is unused, named, or belongs to a block. Multiplicity in the middle sum counts every occurrence. For (9) apply [the marked recurrence (4)](../cycle-roots/Characters.md#2-permutations-with-a-distinguished-letter) before division, multiplying by the distinguished transposition sum. The collision sum $\mathcal D$ runs over each ordinary named position of that color in $T_{l,\lambda}$. A hit in the distinguished cycle splits off a closed cycle. A hit in a closed cycle joins it to the distinguished one. Each hit has coefficient one. In the last sum the transposition splices the struck cycle of length $k$ into the cycle of length $l$, including when $k=1$. These formulas use no inverses on the smaller sets.

For a direction $P$ in the site log, with $P$ held fixed during differentiation, write $\partial[P]$ for that derivative. Then
$$
 T_{l,q_\lambda P}=\partial[P]T_{l,\lambda}
                + T_{l,\lambda}(\langle P\rangle+\partial[P]J(z)).             \tag{10}
$$
Indeed differentiation inserts the extra disjoint positions, and the normalized denominator contributes the second term. Constants in $P$ multiply the insertion, so their directional derivative of either normalized object is zero. Finally
$$
              z\partial_z J=\sum_{i,k} k u_{ik}z^k C_{(i,k)}.                \tag{11}
$$
All four identities are on the **same full shape**, including (10). This allows the linear terms of (9) to be moved to the left with their signs.

## 3. Preliminary uniform bounds

Allow linear terms of norm $\le a^{-20000d}$ and coefficients with $200d$ in place of $150d$ in the degree bounds, also using $400d$ on the exceptional degree two. We first claim the following estimates on this enlarged class and on all subshapes.

1. With the crossing factors omitted the scalar $Z$ is nonzero, and the forward ratio on every edge is $1+O(a^{-17000d})$.
2. Put $J_0=\lceil a^{.01}\rceil$ and $j=l-1+|\lambda|$ in $T_{l,\lambda}$. For $j\le2J_0$, its Taylor coefficients through $z$-degree $K$, with norm given by the sum of absolute values weighted by $(1/2)^p$ at order $p$, are bounded by
$$
       3(1.3 H)^{l-1}\prod_{(s,h)\in\lambda} B_s(1.3H)^{h-1}.                \tag{12}
$$
This assertion needs only $|C|\ge.9H$, without (2). At zero crossing degree the same bound holds, and a closed pattern of one or more cycles has the bound from (7).

For the first claim use [the site estimate (5)](../cycle-roots/Characters.md#3-first-bound-with-the-crossing-factors-absent), with the site variable $u$ multiplying degree $h$ by $u^h$ on $|u|\le2$. In that argument the side bound gains a constant $1.1$, and an extra linear block costs at most $2a^{-20000d}$ both in the moving recurrence and in the forward ratio. These changes preserve the strict inequalities. For the second claim first use the [two weights for short patterns](../cycle-roots/Characters.md#4-weights-for-short-patterns-in-the-full-series) with $H_0=1.3H$, $u$-radius two, $z$-radius $1/2$ and total-degree cutoff $L=\lceil a^{.04}\rceil$. The cost of shortening and collisions is at most
$$
       1.1/1.3+O\big(L\max_i(B_i/H^2+1/B_i)\big)<.9.
$$
A block of total degree $h$ with $s$ cycles, struck in a chosen cycle, costs its coefficient times that cycle's length times
$$
                         H_0^{h-s}\prod_{\rm unstruck} B_i .                 \tag{13}
$$
The contribution of the ordinary array of degree at least two is $O(a^{-19000d})$ as in that proof. Indeed each extra position costs $H_0/a\le a^{-\sigma+d}$, each unstruck singleton costs at most $a^{-10^5d+d}$, and an unstruck moving cycle can absorb $B_i/a\le a^d$ in an extra position. The exceptional pair costs $O(a^{-1+402d})$ and the root sum costs $O(a^{3\sigma}/H)$ by a geometric series. This proves the truncated bound through total degree $L-j$ there. Changing to full normalization multiplies by the inverse forward ratio of truncated norm at most two.

Here and later we explain why a polynomial approximation in the **site** variable can be used even though the array will be evaluated at $u=1$. At $|u|\le2$ the coefficients through order $K$ in $z$ of $T_{l,\lambda}$ have absolute values at most $\exp(O((j+K+1)\Lambda))$. Indeed first divide the inserted numerators by the site scalar at the full shape. Each named position or additional root position has at most $2a\Lambda^{10}$ choices of label. The unassigned site sum divided by the original one costs at most $2^{j+1+K}$ by the first claim, on all restriction types. The number and weight of the terms at crossing degree $p$ in the exponential of (6) cost at most $\exp(O(p\Lambda))$ by expansion, also for its scalar with no named positions. Inverting the latter normalized series costs the same order by summing ordered compositions of $p$. These estimates prove the assertion. Cauchy in $u$ now bounds the tail at $u=1$ beyond $L-j-K$ by $\exp(-c_0 L)$ in the indicated ranges, for an absolute $c_0>0$. This proves (12). The same estimate after truncating at $L$ holds for $J$ through $z$-degree $K$ by (11).

### 3.1. Sizes and changes of the two coefficients

Apply (12) at $z=0$ and (7) to the expectation of each monomial of $P_{ik}$. This gives, on the enlarged class,
$$
             A_i=1+O(a^{-17000d}),\qquad |B_i^*|\le a^{-1+500d}.               \tag{14}
$$
For clarity, in the sum (13) for $k=1$ the extra weights beyond the struck position are exactly those of the ordinary insertion. For $k=2$ remove one factor $H_0$, so the pure transposition term costs at most $2a^{-1+400d}$. Each additional unstruck position gives the savings just used in (13). In either case for degrees larger than $J_0$ use instead the moving-position bound (5) of [the site estimate](../cycle-roots/Characters.md#3-first-bound-with-the-crossing-factors-absent) on closed patterns. It saves $a^{-10000d}$ per moving letter and the stronger small-size factor at singletons, so the omitted sum is exponentially small in $J_0$. If $i$ is large and the original linear term vanishes, only the exceptional quadratic term can contribute to $A_i-1$, giving $O(a^{-1+402d})$.

At the original array (without added linear terms), deleting a corner in **either** color changes $A_i,B_i^*$ by at most
$$
                       a^{-1+23000d},\qquad a^{-2+23000d},                    \tag{15}
$$
respectively. For large $i$ the first bound can be improved to $a^{-2+23000d}$. Indeed an expectation difference of $P_{ik}$ equals the directional derivative of the log forward ratio. Ignore the constant term in that direction. For $k=1,2$ we can multiply the remaining direction by any complex scalar of modulus $a^{k-22000d}$ within the enlarged class. A derivative coming from degree $h+k$ has norm at most $(h+k) k a^{1-h-k+150d(h+k)}$ in degree $h$ before multiplication. This fits the degree-$h$ budget by the slack $50dh$ for $h\ge2$, and the linear budget for $h=1$. The exceptional pair gives only linear or constant terms. For large $i$ with $k=1$ the nonconstant direction comes exclusively from the exceptional pair and permits radius $a^{2-22000d}$. Apply Cauchy and the first claim above. This proves (15).

### 3.2. Differentiating a short pattern

Use a coefficient space with norm given by the maximum degree-wise ratio to the budgets above, using $180d$ for ordinary degrees, $360d$ for the exceptional pair and $a^{-20000d}$ for linear terms. Separate the exceptional terms as independent coordinates. Use finite arrays through degree $\lfloor 2\sum_i B_i\rfloor$ and retain only the permitted monomials. Around the original $G$ take the closed ball $\mathcal B$ of radius $a^{-10\sigma}$ in this norm. It lies strictly inside the enlarged class. By (14) and Cauchy on a ball of fixed radius there, the variations of $A_i,B_i^*$ on $\mathcal B$ are $O(a^{-10\sigma})$ and $O(a^{-1+500d-10\sigma})$ respectively. In particular even with $7\tau$ in (2) the values of $|r_i(c)|$ throughout $\mathcal B$ are at most $(1-6\tau)U_i$ for $-b_i\le c\le w_i$. In fact $|r_i(c)|$ is increasing in $|c|$ for either fixed sign by (14), as seen by differentiating its squared modulus.

Let $\|\,\cdot\,\|_s$ sum the absolute values of coefficients through order $K$ in $z$ with weights $s^p$, $0\le s\le1+2\tau$. For $Y=T_{l,\lambda}$ with $j\le2J_0$, or $Y=J$, we have on $\mathcal B$, in any direction $P$,
$$
 \|\partial[P]Y\|_s\le
        \|P\|_{\rm coeff}\left(a^{.10}\sup_{\mathcal B}\|Y\|_s
                                     +\exp(-c_1 L)\right).                    \tag{16}
$$
To see this, use the approximation above by truncating at $u$-degree $L$ in the site variable. The coefficients are polynomials of ordinary degree at most $L$ in the array because at $u=0$ there is no site perturbation. The tails at $u=1$ are bounded exponentially even on a fixed enlargement of $\mathcal B$ by the preceding Cauchy bound, so the same holds for their first derivatives by Cauchy. For the polynomial, center the ball at the origin. Dilation of the radius by $1+1/L$ increases the supremum norm by at most $(1+1/L)^L$ by applying the exterior polynomial bound on each radial complex line. This applies to the sum norm by duality, including just the constant term when $s=0$. A Cauchy derivative on the added radius costs at most $e L a^{10\sigma}\le a^{.10}$. This proves (16) with $c_1>0$.

In (10) we will only differentiate in the directions $P_{ik}$ from the ordinary array, with $k=1,2$ and the original degree restricted to $h\le J_0$. After dropping constants these directions have coefficient norm $\le a^{-k+.02}$ uniformly on $\mathcal B$. Indeed differentiation costs at most $2h$ choices and a factor $a^{-k+180dk}$ in the degree budgets plus $a^{20000d}$ if the output is linear. The exceptional degree-two array also fits. Constants act by multiplication in (10). The use of (16) avoids having to estimate an analytic continuation of an inverse on the whole $z$ disk in advance.

## 4. The signed estimate for short cycles

Apply (8)–(11) on $\mathcal B$. For each pattern use
$$
 W_{l,\lambda}=U_i^{l-1}\prod_{(v,h)\in\lambda}B_v U_v^{h-1},\quad
 j=l-1+|\lambda|,\quad
 \|Y\|_{s,j}=\sum_{p=0}^K |[z^p]Y|s^p\,2^{-(j+p-J_1)_+},\quad
 J_1=\lceil a^{.004}\rceil .
$$
Formula (16) applies unchanged with $\|\cdot\|_{s,j}$ because the extra factors are fixed in the parameter space and at most one. For $0\le s\le1+2\tau$ let $M$ be the maximum of one and $\|T_{l,\lambda}\|_{s,j}/W_{l,\lambda}$ over the ball, branches and $j\le2J_0$. These finite-order norms are continuous in $s$. The penalty in this definition is only to bound the effect of patterns that leave the range where we can use the recurrence.

A maximum larger than one must occur at $j<J_2=\lceil a^{.007}\rceil$. Indeed for $j\ge J_2$, (12) gives an upper bound
$$
                     3(1.3/.9)^j\,3^K\,2^{J_1-j}
$$
which is exponentially small in $J_2$. At a shorter pattern we need (8) or (9), and also (9) one step longer. The following rules bound the terms relative to the weight of $T_{1,\lambda}$ in (8) or of $T_{l+1,\lambda}$ in (9), including the respective norm with its index $j$.

* A shortening costs $1/U_i$ times its scalar multiplier. Collisions in (9) cost $B_i/U_i^2$ for a split and $1/B_i$ for a join. The named terms in (8) cost $1/B_i$ per named position. Their sums cost $O(a^{-.98})M$. In (8) the left side costs at most $M/8$ for a nonempty list by (7) and the one-position decrease. For the empty list it equals one.
* A root of degree $k$ increases the pattern index by $k-1$ and uses $k$ powers of $z$, so the penalty does not increase the estimate. Its weight ratio is $U_i^{k-1}$. The total from (6) costs $O(a^{3\sigma}/(\tau H))M\le a^{-1+6\sigma}M$.
* An ordinary block of degree $h\le J_0$ costs (13) with each $H_0$ replaced by the $U$ of its cycle, and an extra factor at most $2^{h-1}$ for the penalty. With coefficients included the cost of the full site sum is $O(a^{-17000d})M$ by Section 3, including the linear and exceptional terms. For strikes of length $k\ge3$ the bound is $O(a^{-19\sigma/10})M$, since the struck cycle itself has at least two extra positions. More explicitly it gives $(1.1H/a)^{k-1}$ against $a^{200dk}$ and a factor at most $k2^{k-1}$, with a summable geometric bound for every further unstruck position as in (13).
* Terms of degree $h>J_0$ cost at most $\exp(-c_2 J_0\Lambda)$, for some $c_2>0$ depending on $d$. To verify this use the expansion in crossing degree $p\le K$ as in the proof of (12), but bound the inserted numerators with the [moving-position estimate (5)](../cycle-roots/Characters.md#3-first-bound-with-the-crossing-factors-absent) at the actual site array. Upon expanding roots, their positions are extra closed cycles in a site insertion with the same distinguished letter. Passing from the smaller denominator to the full site scalar costs at most two. In the weight $\rho^{v}\prod B_i^{j_i}$ there, $\rho=a^{-10000d}$, each extra ordinary label of the struck block beyond the struck letter moves or is a small singleton. This includes a struck singleton in (9), since the struck letter itself is excepted. After the block coefficient and summation, the bound per degree is at most
$$
               a^{C_3(J_2+K+1)} a^{-8000d(h-1)} .
$$
Here we paid the crude label bound for the original pattern, struck letter and all root positions, as well as division by the series for $F$. We may discard all weight denominators in this estimate. Summation proves the claim since $J_2+K=o(J_0)$. This argument also bounds the corresponding tails in $\langle P_{ik}\rangle$ using the same site-only estimate.

### 4.1. Keeping the first two terms

From (7) and (11), integrating the formal logarithmic derivative through degree $K$ gives
$$
                  \sup_{\mathcal B}\|J\|_s\le a^{6\sigma} M,                  \tag{17}
$$
since the single cycles used have $k-1\le K\ll J_1$, $D_i\le a\Lambda^{10}$, and the cost is bounded by $\sum_i D_i a^{3\sigma}/(2\tau U_i)$. This estimate needs no information about the log at higher orders.

Assume provisionally that $M\le2$, or that $s=0$ where $J$ has norm zero. In (9) apply (10) to $k=1,2$. The derivative terms from (16) and (17) cost at most $a^{-.80}M$ after normalization. In detail for $k=1$ their cost is at most a constant times $a^{-1+.02+.10}(1+a^{6\sigma} M)M$ when $M\le2$. For $k=2$ use $a^{-2+.02+.10}$ instead and multiply by at most $2U_i$ for the extra position. Multiplication by $\partial[P]J$ uses the unpenalized norm on that factor, since raising $p$ only decreases the penalty. At $s=0$ only the derivatives of $T$ are needed.

Suppress the color and the unchanged ordinary list. Write $A=A_i$, $B=B_i^*$ in the next display only. Thus
$$
              cT_l=A T_{l+1}+ B T_{l+2}+E_l,\qquad
              \|E_l\|_{s,j}\le a^{-18\sigma/10}M W_{l+1,\lambda}              \tag{18}
$$
where $j=l+|\lambda|$. In (18) use the relation at $l+1$ to replace $T_{l+2}$ by $cT_{l+1}/A$. The additional cost from $T_{l+3}$ is at most $4|B|^2 U_i^2 M/|A|$ in relative weight. The extra error from $E_{l+1}$ costs $2|B|U_i/|A|$ times the previous error bound. These are within $O(a^{-18\sigma/10})M$. By (14), division by $A+Bc/A$ costs at most two. We obtain
$$
         \|T_{l+1}-r_i(c)T_l\|_{s,j}
                 \le a^{-17\sigma/10}M W_{l+1,\lambda}.                       \tag{19}
$$
At a maximum with $l+1\ge2$, (19) gives at most $(1-6\tau+a^{-17\sigma/10})M<M$. At a maximum with distinguished length one, (8) gives at most $\max(1,M/8)+O(a^{-17000d})M$. Thus $M<3/2$ at zero and it can never reach two by continuity. This proves (17)–(19) throughout the stated radius.

At zero crossing degree, (8) for the empty list has left side one and the same first two terms $A_iT_1+B_i^*T_2$ on the right up to $O(a^{-18\sigma/10})$ by (10). By (19), $T_2=(c/A_i) T_1+O(a^{-\sigma+501d}H)$ there. As $T_1(0)=Z_-/Z=1+o(1)$, this proves the first assertion of (4).

### 4.2. Effect of the crossing factors on one corner

For use after a corner deletion put $\widetilde T=T-T(0)$ and take the same maximum $M'$ of the normalized norms of $\widetilde T$ at $s=1+2\tau$, **without** a lower cutoff of one. Subtracting the recurrences at zero gives the homogeneous bounds times $M'$ with two changes.

1. The term for $\lambda=\varnothing$ on the left of (8) disappears. Root terms still use the bound $a^{-1+6\sigma}M$ with $M\le2$.
2. Terms of degree above $J_0$ and the boundary $j\ge J_2$ are still exponentially small. The derivatives of $\widetilde T$ obey (16) with its own supremum and an exponentially small additive error. The terms $T\,\partial[P]J$ have bound $a^{-.80}M$ after normalization as before.

Thus (8) at length one bounds the normalized differences by $(1/8+O(a^{-17000d}))M'+O(a^{-.8})$, and (19) at length at least two bounds them by $(1-5\tau)M'+O(a^{-.8})$. It follows that $M'\le a^{-.7}$. On the specified branch
$$
                 T_1(z)/T_1(0)=F_-(z)/F(z).
$$
Taking the formal log through order $K$, its ordinary sum norm at $1+2\tau$ is at most $4a^{-.7}$. This bounds the difference of the two Taylor logs, without assuming convergence yet.

## 5. Long strips and the actual function

At the original site array we will prove the absolute majorant (20).
$$
                \sum_{h\ge0}|[z^h]F|(1+2\tau)^h\le\exp(a^{7\sigma}).         \tag{20}
$$
In fact we can sum the absolute values separately over all Pieri chains and retain a loss of $\exp(-c_4\sum_i h_i^2/D_i)$ at prescribed total removals $h_i$ in each color, omitting empty colors. No inverse moments are included here.

Expand each crossing factor by Pieri as successive vertical strips for elementary factors and horizontal strips for complete factors. For a chain ending in shapes $\mu_i$ the dimension part is $\prod_i d_{\mu_i}/d_{\nu_i}$. The remaining scalar ratio is $Z_{\boldsymbol\mu}/Z_{\boldsymbol\nu}$. By (4) at zero, valid on **every** subshape, and (15), its absolute value is bounded by
$$
 \exp\left(C_5 a^{-17\sigma/10}\sum h_i+
    C_5\sum_i h_i\big(\sum h_j\big)
       \left(a^{-1+23000d}\mathbf1_{i\ {\rm small}}+
                            (1+H)a^{-2+23000d}\right)\right)
             \prod_{i,\square\ {\rm removed}}
                 |A_i+(B_i^*/A_i)c(\square)|^{-1}.                            \tag{21}
$$
Here the product uses the original full shapes for the two coefficients. Indeed at each deletion the current and original coefficients differ by at most the number of earlier deletions times (15). Contents are intrinsic to a box, and all denominators have modulus $1+o(1)$. In applying the first assertion of (4) to subshapes, that zero-degree proof only needs a uniform bound on $|r_i(c)|$. One may omit the roots and use $U_i=1.2H$ for those estimates, since $|c|\le1.1H$ and (14) holds. In (12)–(19) this larger choice only reduces the ratio in the upper boundary estimate and changes constants in (13). The second term in the exponent of (21) is $o(\sum h_i^2/D_i)$ by writing each $h_i h_j$ as $(h_i/\sqrt{D_i})(h_j/\sqrt{D_j})\sqrt{D_iD_j}$. For small $i$ we have $\sqrt{D_iD_j}\le a^{1-50000d}\Lambda^5$ and for all colors $H a^{-2+23000d}\max D_i=o(1)$.

### 5.1. A horizontal strip

Fix one color of original size $D>0$ and omit its subscript. At a horizontal strip cut the **current** shape after the rows longer than $H/3$. In these rows let the current lengths be $n_v$ and removals $m_v$. There are at most $3D/H$ rows above the cut. Cut the new shape after the same indices, even if a length drops below the threshold. The ratio of hook products for these rows is at most
$$
          \exp(C_6(D/H)^2\log(2D))\prod_v (n_v)_{m_v},                       \tag{22}
$$
where $(n)_m=n!/(n-m)!$. Indeed in a row of length $n>H/3$ the row-only product is $n!$. In the first half its additional log cost is at most $2D/n$ by summing column lengths. In the second half each column length is at most $2D/n$, so the additional log cost is at most $(2D/n)\sum_{j\le n}1/j$. In the new shape use just the row-only lower bound. This proves (22). Below the cut the hook products are intrinsic to the two remaining subdiagrams.

Pair the falling factorial in (22) with the box factors in (21). At position $j$ in one of these rows the paired factor is
$$
       \frac{j}{|A+(B^*/A)(j-v)|}
             \le |r(j)|\exp(O(a^{-1+500d}D/H)).
$$
The error is $\exp(o(\tau))$ per box. For $0<x\le w$ the logarithmic derivative of $|r(x)|$ in $x$ is at least $1/(2H)$ by (14). Hence (2) and the crossing denominator at $|z|=1+2\tau$ give the bound
$$
             \exp\big(-4\tau-(w-j)/(2H)\big)                                 \tag{23}
$$
per such removal, including the first error in (21). This is valid also with $7\tau$ in (2).

Below the cut take all the remaining removals in this strip together. The reciprocal denominator including (21), apart from its quadratic error, costs at most $1/(.8H)$ per box for large $a$. Retain a loss of $\exp(-.1)$ per box and majorize the rest by $1/(.6H)$. The sum of the lower dimension ratios with this last weight is at most
$$
          \prod_v (1-\theta_v/(.6H))^{-1}\le \exp(C_7 D/H)
$$
by [the single complete factor bound](../short-suffix/Dual.md#2-a-single-inverse-factor), with $\theta$ the lower shape before this strip and $\theta_1\le H/3$. We may drop compatibility with the upper removals when taking this bound.

### 5.2. Successive strips

For a vertical strip transpose throughout Section 5.1, replacing $r(j)$ by $r(-j)$ and $w$ by $b$. The content is now $v-j$ in original coordinates. Both logarithmic derivatives have the stated lower bound along their respective rays.

Call the removals above the current cut in either orientation long, the others short. Let $h_L,h_S$ be their combined counts in this color. The long removals across **all** strips use at most $6D/H$ original row or column indices, counting the orientations separately. Within any one such index used $l$ times, the positions removed are distinct, so the sum of $w-j$ or $b-j$ is at least $l(l-1)/2$, even if intervening strips belong to the other orientation. By Cauchy–Schwarz, the loss from the distances in (23) is at least
$$
                     h_L^2/(24D)-h_L/(4H)
$$
in negative log, also when there are no long removals. The linear error is absorbed by $4\tau h_L$. For short removals $.1 h_S\ge .1 h_S^2/D$. This proves a combined loss at least $(h_L+h_S)^2/(48D)$, which absorbs the quadratic error in (21) for sufficiently large $a$ with room left.

After taking out this uniform loss, each strip has at most $(D+1)^{3D/H}$ possible upper lists of removals. Use the lower sum bound successively, since it holds for every starting shape. Together with (22), the total log cost over all colors is at most
$$
            C_8 a^{3\sigma}\sum_i
             (D_i/H+(D_i/H)^2)\log(2+D_i)\le a^{6\sigma}
$$
eventually. This establishes (20) with the stated extra loss for prescribed degrees. It also proves (5) by bounding the tail with $((1+\tau)/(1+2\tau))^{K+1}$.

## 6. Completion

Let $J_K$ be the Taylor log through degree $K$. By (17) its absolute coefficient norm at $1+2\tau$ is at most $2a^{6\sigma}$. The two functions $F$ and $\exp J_K$ agree through degree $K$, and by (20) their absolute coefficient norms at this radius are at most $\exp(2a^{7\sigma})$. Consequently on $|z|\le1+\tau$ they differ by at most $\exp(-a^{16\sigma})$. Division by $\exp J_K$ still leaves an exponentially small error. Taking the log near one proves (3). For real coefficients the continuation is real on the real segment. By (15), the changes of $A_i$ and $H B_i^*$ in a single deletion are $o(\tau)$, and the sides can only decrease. This justifies applying the same argument to the smaller shape with $7\tau$. Section 4.2 now gives the claimed bound for the actual difference of the logs in (4). This proves Theorem 1. $\square$
