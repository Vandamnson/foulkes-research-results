# Keeping a scalar progression at large log fugacity

This note treats [the remaining case](Regular.md#3-remaining-case) of the regular comparison. It is a research draft awaiting independent review. We use (2)–(6) and all notation of [that argument](Regular.md), with
$$
        3\log N<W<\Lambda^{65},\quad \Lambda=\log a,\quad
        H=\delta\Lambda,\qquad a^\delta=N^{10^9},\qquad t,m\le N.
$$
The exponent in $N$ is fixed throughout any sequence. In particular $W\gtrsim\Lambda$, $W=N^{o(1)}$. The number $e^W$ can exceed every fixed power of $a$.

References D, P, Q and G denote the earlier [growing-rank](../durfee-interval/Interval.md), [power-width](../power-interval/Interval.md), [quantitative](../power-interval/Quantitative.md) and [growing-width](../growing-interval/Interval.md) arguments. The exponents below are chosen to permit direct use of their relative integral estimates.

## 1. Real scales

Write $p_0$ for the stationary point before the small diagrams are included. Subsets at distance $l\ge1$ from the exterior maximum $I_0$ have fugacity at most $e^{-(l-1)W}$, and all $|v_j|\ge W$. At $p_0$,
$$
 \begin{gathered}
       A=(1+o(1))e^W,\qquad Y\lesssim R,\qquad X=a/\Lambda^{O(1)},\quad
           \alpha a\gtrsim W\sqrt R,\qquad
            \beta_3\gtrsim W/R,\\
      0\le |v_j|-W\le H+O(\log\Lambda),\qquad
             \beta_i\le W+H+O(1)\quad (i\ge3).                               \tag{1}
 \end{gathered}
$$
For the first estimate use $m e^{-W}=o(1)$. For $Y$ the axes of price at most $W/4$ use the packing argument for (7) of the regular proof at $\eta=1$. The number of axes with $W/4<\beta_i<W$ is $O(a/X)=O((1+W)R)$, since the lines with one unit there and scalar exponent at most $X$ each supply $\gtrsim X$ sites of bounded positive occupation. Their geometric product is $1+o(1)$. Axes of price at least $W$ use $t e^{-W}=o(1)$. The scalar bounds follow from (6) of the regular proof. If $|v_j|>W+1$, the total occupation opposite that bit is at most $O(A X Y e^{-|v_j|})$ by first powers. Compare with $b_j\ge U_*$ to get the upper bound for the bit.

We will need
$$
                  n_*\gtrsim a/R,\qquad
                      \alpha n_*\gtrsim W R^{1/10}.                           \tag{2}
$$
The first bound follows from (6) there. Put $V_3=(1+W)/\beta_3$. If $V_3\ge R^{1/10}$ the occupied box proves the second. Otherwise $\beta_3\gtrsim W/R^{1/10}\gg\log\Lambda$ since $R\lesssim\Lambda^2$. The contribution to the third moment off the maximum is negligible. Indeed at all those subsets the conditional mean on the third axis is $O(e^{-\beta_3})$, including the symmetric subsets by geometric comparison. At the maximum it is $O(1+V_3)$ by the conditional bound in D Section 3. Hence $n_*\gtrsim q/(1+V_3)\gtrsim a/(R^{1/10}(1+\log R))$. Use $\alpha a\gtrsim W\sqrt R$.

## 2. Normalizing the marked factors

The precise marked coefficient $B_F$ is [P Section 3.1](../power-interval/Interval.md#31-products). Use
$$
         L_\pm=\sum_I z_I\sum_{|u|\le F-|I|\mp1} x^u.
$$
The factorization and bounds below hold also for the old shapes and the larger cap. At the real point $L_\pm\sim AXY$, by geometric summation since $X+t/(1-e^{-\beta_3})=o(a)$. On complex balls of radius $N^{-20}$ in the log coordinates $(s,w_0,\beta_i,v_j)$ with $w_0=w+\sum_{j\in I_0}v_j$ and $i\ge3$, both sums change relatively by at most $N^{-15}$. Indeed each subset changes relatively by $O((m+1)N^{-20})$, scalar exponents in $s$ cost $O(1)$, and summing first moments at the least real prices costs a further $O(t(1+R))$ relative factor. In particular
$$
                    a/N\le e^{-W}|L_\pm|\le aN .                              \tag{3}
$$
In size bounds on balls $W$ denotes the value at $p_0$.

Divide the two marked alphabets by $L_+,L_-$ as in [D Section 4](../durfee-interval/Interval.md#4-both-kinds-of-factors-at-the-cutoff). The four lists in [the joint root estimate](../durfee-interval/Roots.md#1-statement) are
$$
        (L_+ v)_{v\in\mathcal T},\quad(L_-/v)_{v\in\mathcal T},\qquad
                          (L_+ y_j)_j,\quad(L_-/y_j)_j,
$$
where $\mathcal T=(1,x,x_3,\ldots,x_t)$. Their moduli are at least $(1+\tau/4)h_*$. Here are the checks at the finite cap.

* The second list is immediate at the real point. For a later $x_i$ in the first list, if $e^W x_i\ge a^{-\delta/2}$, use (3). Otherwise every site with a unit there has weight below $a^{-\delta/2}$. Delete one unit, using the exact cap of $L_+$, to get $M'_i\le(1+O(a^{-\delta/2})) x_i L_+/(1-x_i)$. Use $M'_i\ge (1+3\tau)h_*$ and $a^{-\delta/2}=o(\tau)$.
* For the third list if $e^W y_j<a^{-\delta/2}$, toggle bit $j$ off on subsets containing it. The same leading terms are in the finite cap of $L_+$, so $h_j\le (1+O(a^{-\delta/2}))y_j L_+$. For the fourth list if $e^W/y_j<a^{-\delta/2}$, toggle on to get $n-h_j\le (1+O(a^{-\delta/2}))L_-/y_j$. All other cases use (3).

The margins cover the ball perturbations and increasing the cap. Centers above $a^3$ need no upper bound here. At a given point, put their factors into the extra series allowed in the joint root estimate. The log of this extra series has power-sum norm at $4D$ of order $O(ND/a^3)\le N^{-10^5}/10$ eventually, by the logarithmic series of the elementary or reciprocal factor. The contraction of the two alphabets contributes $O(D^2/(|L_+L_-|))\le N^{-10^5}/10$ as well. The product of the omitted content factors has log $O(ND/a^3)$. Thus the formula with all centers included has the same relative error, pointwise on the whole ball. The full content product itself is analytic. The division into bounded and larger centers is used only for the estimate.

In the site logarithm the linear terms now have coefficient one. At total marked degree $l\ge2$, cycle length $k\le l$, the first-power sum at the relevant cap is bounded by $O(e^W aN)$ even with enlarged caps, by extending the geometric sums. Its $k$-th power sum is at most this times $(2e^W)^{k-1}$. The normalizing factors give $(N/(a e^W))^l$, so the resulting power-sum norm at one is at most $N^{12l}a^{1-l}$ after all splits, using $e^{(k-l)W}\le1$. Thus the joint root estimate applies without a large exponential loss.

With $d_\gamma=f^\gamma/|\gamma|!$, similarly for $\xi$, it follows as in D (18) that
$$
 \begin{gathered}
        B_F=d_\gamma d_\xi L_+^{|\gamma|}L_-^{|\xi|}\exp(E),\qquad
                     |E|\le a^{1-2\delta}N^{40},\\
             |B_F^-/B_F|\le(e^{-W}a^{-\delta}N^5)^c .                         \tag{4}
 \end{gathered}
$$
Here $B_F^-$ uses the smaller deficit diagram, $E$ is analytic and real on the real domain. The relative error from the joint root formula is uniformly small, giving the analytic log by taking the branch near one. Each corner changes $E$ by $o(1)$ by the same formula on subshapes. Removing a row of $c$ boxes costs at most $D^c$ in the factorial-normalized tableau counts and gives $L_-^{-c}$. On tori at nearby real points the absolute value of $B_F$ is at most its real value times $\exp(a^{1-2\delta}N^{40})$, using the root majorant of [D, joint roots Section 2](../durfee-interval/Roots.md#2-a-uniform-majorant) at the positive normalizing sums there. The linear terms have modulus at most one with this normalization.

In the changed coordinates put $s,w_0$ and the $\beta_i, v_j$ with price $\beta_i$ or $|v_j|$ below $H/4$ in the first set, all other coordinates in the second. This definition permits $\beta_3$ in either set. Derivatives of orders one through three of $\log B_F$ on balls of radius $N^{-22}$ have norm at most $a^{1-\delta}N^{150}$ and at most $a^{1-5\delta/4}N^{150}$ when any derivative is in the second set. For this last estimate differentiate a linear sum once in that variable. It uses an extra unit on a large scalar axis or the opposite bit at fixed $w_0$, saving $O(N^{10}a^{-\delta/4})$ as a relative factor. Use Cauchy estimates on nested balls for all other derivatives and (4) for $E$. No derivative requires an absolute bound on the unnormalized $L_\pm$.

## 3. Keeping the upper scalar levels

Use the column groups and the selected symmetric orbits of [P Section 4](../power-interval/Interval.md#4-selecting-the-factors-to-expand) at $p_0$. Join adjacent log radii at gaps below $\omega_0=1/((m+1)^3\Lambda^2)$, select orbits meeting $z_I\ge e^{-1}$ and also the empty subset when $c=0$. The selected subsets other than this possible exception have $z_I\ge e^{-2}$ by the within-orbit bound. There are at most $O(1+a/X)=N^{o(1)}$ of them by the scalar means. The orbit of the empty subset is a singleton.

Fix once for both endpoints
$$
              L=\lfloor X\log\Lambda\rfloor,\qquad
              K_L(u)=\prod_{i=0}^{L}(1-u x^i)^{-1}.
$$
We have $\alpha L\sim\log\Lambda$ and $L=o(a)$ by (1). Factor
$$
              P_F=T_F\prod_{J\ {\rm selected}}\prod_{I\in J} K_L(z_I) .        \tag{5}
$$
Unlike the full scalar expansion in P, this leaves the levels above $L$ in $T_F$ on every symmetric subset. Its count derivative at $p_0$ is at least $n_*$. All ground factors removed in (5) are identical at the old cap.

### 3.1. Upper estimates

Both $\log T_F$ and $\log T_{F+e}$ are analytic on the balls of radius $N^{-20}$ with log size at most $aN^{10}$ and derivative bounds through order three of $aN^{100}$ on balls of radius $N^{-22}$. To check this, the symmetric sites kept have a real log gap from zero at least a constant times $\min(1,\beta_3)$, by selection, a positive later exponent or the cutoff $L$. The exterior sites may have large weights, but each real log is $O(1+W)$ for weights above one. At $p_0$ the sum of the real occupations is $O(a)$ for either cap. For the old cap this follows also from the diagonal estimate in Section 3.3, which uses only (1)–(2). At later energy $\sum_{i\ge3}\beta_i u_i\le4W$ the later total degree is $O(R)$ by (1), so the weights change relatively by $O((1+m+R)N^{-20})$. There are $O(a)$ sites of real weight at least $1/2$, and the smaller weights sum to $O(a)$ there by comparison to occupations. The log branches at the larger exterior sites stay close to the real branch after factoring out the monomial. Large symmetric weights have log size $O(1+\log\Lambda)$ by the gap.

For later energy greater than $4W$ charge half that energy to the tail, retaining at least one third for geometric summation if necessary. More precisely the perturbed real prices are at least $0.99$ of the old ones, so one can use $0.49$ of the original later energy for the tail and $0.5$ for summation. The product at half prices is $O(R)$ by the proof of (1) with $t e^{-W/2}=o(1)$. The subset sum is $O(e^W)$, so the absolute sum on this region is $O((1+X)R e^{-.96W})$. This proves the log bound up to the stated slack. Cauchy estimates give the derivative bounds.

### 3.2. Lower estimates

In the notation of Section 2 write $u_0,u_1$ for a real displacement in the first and second coordinate sets. For angular increments $\omega$ use the principal angles of the original coordinates, scaling the angle of $x$ by $-a$. At real points within $N^{-30}$ of $p_0$, for $Z=T_F$ or $T_FB_F$ and at either endpoint, we claim
$$
 \begin{aligned}
        u^{\mathsf T}(\log Z)''u&\ge
             N^{-100}\big(a^{1-\delta/4}\|u_0\|^2+a^{1-\delta}\|u_1\|^2\big),\\
        |Z({\rm i}\omega)|/Z(0)&\le
             \exp(-a^{1-\delta}N^{-100}\min(1,\|\omega\|^2)).
 \end{aligned}                                                               \tag{6}
$$
The second line uses increments about the indicated real point. We detail the directions since the lower bound from a unit on the third axis used in D may be too weak here.

For a site of positive real weight $r$ and phase $\phi$ the loss of log modulus in that factor is at least a constant times $\min(r,1/r)(1-\cos\phi)$ for an exterior site, and at least a constant times $r(1-\cos\phi)$ for a symmetric site with $r<1$. This follows by squaring the two-term factors. Use the following disjoint progressions with scalar exponent $v$. All intervals are chosen at $p_0$, have $\asymp X$ consecutive integers and fit either cap by $U=o(a)$.

* At $I_0$ take zero later tuple and $W\le\alpha v\le W+1$. Each factor has weight bounded above and below by absolute positive constants.
* At $I_0$ take a single unit on axis $i\ge3$ and $\max(0,W-\beta_i)\le\alpha v\le\max(0,W-\beta_i)+1$. The weight is comparable to $\min(1,e^{W-\beta_i})$.
* Toggle bit $j$ at $I_0$, use zero later tuple and $\log\Lambda+1\le\alpha v\le\log\Lambda+2$. These are symmetric sites **retained** in (5). Their weights are comparable to $\Lambda^{-1}e^{W-|v_j|}$.

These bounds persist up to constant factors on the real neighborhoods. By (1) the lesser weight in each progression is at least $a^{-\delta}N^{-o(1)}$, and at least $a^{-\delta/4}N^{-o(1)}$ for a direction in the first set. Here and below the subpower losses in $N$ can be bounded by fixed powers of $\Lambda$.

By the elementary geometric sum bound used in [P Section 4.1](../power-interval/Interval.md#41-bounds-on-the-remaining-sites), the first progression controls the squared principal angle of $x$ scaled by $a$, truncated at one, with cost at least a constant times $X(X/a)^2=aN^{-o(1)}$. For that scaled angle of modulus below one, removing its phase $v\arg x$ costs at most twice its modulus on each progression. By the triangle inequality for chordal distance, the first progression then controls the phase of $w_0$. Each of the other progressions has phase that of $w_0$ plus or minus one scalar or bit phase after removal of $v\arg x$. Subtract the $w_0$ phase to recover the latter angle. These deductions use squared means along each progression, so the estimates hold with the respective minimum weight times $X$ and a common loss at most $O((a/X)^2)$ per deduction. If the scaled angle has modulus at least one, the first bound already suffices for the global estimate.

Summing these separate estimates and recovering the angle of $w$ from $w_0$ loses at most $O((t+m+2)^4)$ by the triangle and Cauchy inequalities. For the Hessian at zero use the changed coordinates directly, keeping the weights of the two sets separate since the common $s,w_0$ bounds are the stronger ones. Thus (6) for $T_F$ holds even with $N^{-60}$ in place of $N^{-100}$. For $B_F$ on angles of norm at most $N^{-30}$ the changed coordinates do not wrap. Use the log Hessian estimates after (4), which are negligible on the corresponding blocks. Elsewhere its log modulus cost $a^{1-2\delta}N^{40}$ is $o(a^{1-\delta}N^{-120})$. This proves (6).

### 3.3. The cap changes

With $\alpha'=\Re s/a$ on the indicated balls, at unchanged small shapes we have
$$
    |\log(T_{F+e}/T_F)|+|\log(B_{F+e}/B_F)|
               \le \mathcal E:=a^{10}\exp(2W-\alpha'(F-D-m)).                 \tag{7}
$$
Indeed the new unmarked diagonals have tiny weights. Determine the scalar exponent from the total and sum using $A=O(e^W)$ and the product of the later geometric series at $\Re\beta_i-\alpha'$. The latter product is $O(R)$ by (1) and its half-price version. This estimate includes the new levels on symmetric scalar lines at real radii. For the normalized marked site log use the interpolation of [D (19)](../durfee-interval/Interval.md#4-both-kinds-of-factors-at-the-cutoff). Concretely multiply the added terms in each power sum by one complex parameter. At cycle length $k\le l$ in marked degree $l$ their unnormalized bound is
$$
        C_0^l e\, R\,\exp(kW-\alpha'(F-D-m))
$$
by determining the scalar exponent on each diagonal. Here $e$ is the integer cap change. On the parameter disk of radius $a^{-4}\exp(\alpha'(F-D-m))$ the singleton sums change relatively by at most $N^{-20}$ and the normalized homogeneous norms still satisfy the bound of Section 2, since $k\le l$. The radius tends to infinity by $\alpha'a\gtrsim W\sqrt R$. The log in (4) after subtracting its constant factorial terms has size $O(D(W+\Lambda)+a^{1-2\delta}N^{40})$ on this disk, using continued branches of the singleton logs. Cauchy's estimate gives (7). The argument also applies with the smaller shapes fixed.

For every fixed $A_0>0$ we have
$$
       \mathcal E=o(a^{-A_0}),\qquad
       \mathcal E e^{\alpha' r_0}=o(a^{-A_0})
            \quad\text{if }0\le r_0\le F-n_*/3 .                             \tag{8}
$$
Indeed $\alpha'(D+m)=o(1)$ and use (1)–(2) and $W\gtrsim\Lambda$. The restriction on $r_0$ will hold on all lists requiring a relative sign estimate.

## 4. Moving the contours and reading the signs

We check the remaining proof of [P Sections 5–7](../power-interval/Interval.md#5-characters-for-the-selected-orbits) at the present scales. In particular we must allow reciprocal factors with ratios larger than powers of $a$, and the paired ground counts have a new common cutoff.

### 4.1. The common point and the reciprocal factors

Let $p_*$ be a minimum near $p_0$ of the logarithm of $x^{-M'}z^{-n}y^{-h} P_F B_F$, and $H_*$ the value of this product there. Existence in the real ball of radius $a^{-\delta/8}$ follows as in [Q Section 4.2](../power-interval/Quantitative.md#42-moving-the-radii). The unperturbed product has zero log gradient at $p_0$. The extracted factors in (5) have convex log and diverge on their pole boundaries. Inside their domain (6) gives the lower Hessian bound on adding $B_F$. Absorbing the linear perturbation by half the curvature costs at most $a^{1-3\delta/2}N^{410}$ using the two derivative bounds after (4). The remaining quadratic cost on the sphere is at least $a^{1-5\delta/4}N^{-110}$. Hence there is an interior minimum with all moment equations for the perturbed product. In particular
$$
             \partial_w\log(T_F B_F)\ge (1-o(1))n_*                            \tag{9}
$$
there and within $a^{-2/5}$, since the change from the unperturbed derivative costs at most $O(a^{1-\delta/8}N^{160})=o(n_*)$.

The scalar and column orders at $p_*$ follow by transposition, with all later scalar axes treated alike. Here are details for the direction-dependent estimate. For a scalar transposition or a transposition within a column group, the unperturbed products are invariant and their log is convex on the whole segment to the transposed point. Use $P_F$ for the common point and $T_F$ for a list after (5). The latter has the required invariance under group permutations. If the midpoint is within $N^{-40}$, the perturbed log is strictly convex to it by (6) and has zero directional derivative there. Otherwise integrate the unperturbed lower Hessian on the first $N^{-40}$ of the segment. The resulting derivative bound is at least $a^{1-\delta/4}N^{-150}$ if a component of the unit interchange direction in the first set has absolute value at least $1/\sqrt2$, and at least $a^{1-\delta}N^{-150}$ otherwise. In the latter case the direction uses only second-set entries. In each case it dominates the corresponding perturbation derivative from (4). This orders the derivatives also for $T_F B_F$ at $p_*$. Different column groups retain their order by separation. Interchange of scalar prices means interchange among $i\ge3$ only. Each column group has constant membership in $I_0$ by $|v_j|\ge W$. All these statements hold in the nearby balls used for close lists.

For the reciprocal product $C(y)=\prod_{j,v}(1+y_j/v)^{-1}$ first split the later scalar axes into groups at gaps at least $N^{-4}$ in their log radii at $p_0$. Treat the two leading letters separately. Each column group and scalar group pair has total log-ratio variation $o(1)$. For each such pair use one orientation throughout. For $u=y_j/v$ use $u$ if its modulus at a representative is at most one, otherwise write
$$
                         (1+u)^{-1}=u^{-1}(1+u^{-1})^{-1}.
$$
The argument $v'$ of the remaining reciprocal has modulus at most two on the nearby tori. Approximate it by
$$
      (1+v')^{-1}\ \simeq\
          \frac1{1+L_0}\sum_{i=0}^{J_0}
                      \left(\frac{L_0-v'}{1+L_0}\right)^i,\qquad
                    L_0=a^{4\delta},\qquad J_0=\lceil a^{12\delta}\rceil .
$$
Keep the prefactor $u^{-1}$ exactly where present. This Laurent polynomial product $C_{\rm app}$ has relative error at most $\exp(-a^{7\delta})$ locally by the geometric remainder for $\Re v'\ge0$. Its global log modulus is bounded above by $a^{14\delta}$. It is symmetric within each column group and each of the scalar groups just defined. This suffices for all possible collisions in the alternating integral.

As in [P (19)](../power-interval/Interval.md#51-the-common-point), replacing $C(y)$ costs at most $H_*\exp(-a^{6\delta})$ in each original coefficient. Displace each column log radius downward by at most $a^{-5}$ to avoid all crossing radii by at least $a^{-7}$, possible since $t\le N$. These motions are justified by the cancellation in the full coefficient before replacement. The real log cost is bounded by the ground mean bound from the moment equations and the other derivative estimates. On the displaced tori the true reciprocals, alternants and staircase shifts together cost at most $\exp(N^5)$, since $W+H+\Lambda=N^{o(1)}$ bounds the individual log radii up to a fixed factor. The old integrand without roots at the real radii is bounded relative to $H_*$. At $c=0$ use $z<1$ and (7)–(8). At $c>0$ multiply the row-removal bound (4) by $|z|\le 2e^W$, obtaining $O((a^{-\delta}N^5)^c)$ even at $c=1$. On the local neighborhood of radius $a^{-4\delta}$ use the relative polynomial approximation and the modulus bound (6). Off that neighborhood (6) saves at least $a^{1-9\delta}N^{-100}$ in the logarithm, more than the global polynomial and Weyl costs. The polynomial integrals can then be moved back.

### 4.2. Lists and pairing

Use the column character lists of [P Section 5.2](../power-interval/Interval.md#52-extraction-by-groups). For clarity, write $\partial$ for the concatenation of descending column staircases, $V_y$ for their polynomial Vandermondes, and $C_{\rm ext}$ for the column Weyl factors between groups. Let $\mathcal V$ be the polynomial Vandermonde on all later scalar letters. For a selected orbit $J$ put $\mathcal Y_J=(\prod_{j\in I}y_j:I\in J)$, $k_J=|J|$, and $A_L=(1,x,\ldots,x^L)$. In (5) the selected product for this orbit is exactly
$$
                   \sum_{\ell(\pi_J)\le k_J}
                        z^{|\pi_J|}s_{\pi_J}(\mathcal Y_J)s_{\pi_J}(A_L).
$$
Use the lists $\mathcal L$ of shapes with $l=\sum|\pi_J|\le n$ and put $G_0=\prod_J s_{\pi_J}(A_L)$. Decompose the column characters as in P by the product of general linear groups. Their alphabets are weights of tensor products of exterior powers. For each occurring type $\sigma_0$ take each groupwise dominant $\kappa$ with tensor coefficient $c^h_{\sigma_0,\kappa}>0$, using rational characters as needed. Weight by the restriction multiplicity and this tensor coefficient. The list integral has main factor
$$
          H_{\mathcal L}=x^{-M'}z^{-(n-l)}y^{-\kappa-\partial}
                                          G_0 T_F B_F
$$
and remaining factors $\Delta_0 C_{\rm app} C_{\rm ext} V_y\mathcal V$, where $\Delta_0=(1-x)\prod_{i\ge3}(1-x_i)(1-x_i/x)$. The column decomposition is exact since the rest after taking out the within-group Weyl products is symmetric on the column groups. As in P (21), the total weight of the lists is at most $\exp(N^5)$ and $H_{\mathcal L}(p_*)\le H_*\exp(N^5)$. Indeed $\sum k_J=N^{o(1)}$, the indexing entries and highest weights are bounded by fixed powers of $a$, and the Weyl dimensions have logarithm $O((m^2+\sum k_J^2)\Lambda)$. For the value bound $h-\kappa$ is a weight of $\sigma_0$, so the selected character product bounds $y^{h-\kappa}$. Use Cauchy and $|\partial\cdot v|\le N^3$.

Pair as in [P Section 5.3](../power-interval/Interval.md#53-pairing-and-localization). At $c>0$ the same list at old count $n-1$ gives a factor $z$, with zero coefficient if $l=n$. At $c=0$ the empty orbit has a single row of size $r_0$ and trivial column character. Pair by decreasing it by one, using zero old contribution if $r_0=0$. Every old list is paired. Crucially the ground cap $L$ is fixed. For $r_0\ge1$,
$$
        \frac{h_{r_0-1}(A_L)}{h_{r_0}(A_L)}
                  =\frac{1-x^{r_0}}{1-x^{r_0+L}},\qquad
        1-\frac{h_{r_0-1}(A_L)}{h_{r_0}(A_L)}
                  =x^{r_0}\frac{1-x^L}{1-x^{r_0+L}}.                         \tag{10}
$$
The second expression equals one at $r_0=0$ as required. Its last ratio is $1+o(1)$ on the local complex balls since $\alpha L\sim\log\Lambda$. The relative change in the unselected product on increasing the cap must still be accounted for.

Call a list close if its log gradient at $p_*$ has norm at most $a^{11/20}$. On a ball of radius $a^{-2/5}$ the log Hessian of $H_{\mathcal L}$ in the original coordinates is between $a^{1-\delta}N^{-110} I$ and $aN^{160} I$, with the upper bound valid also for the third derivatives on balls of radius $N^{-40}$. Use (6) and the principal specialization as in [Q Section 4.2](../power-interval/Quantitative.md#42-moving-the-radii). In detail $L\gg\sum k_J$, the initial power of $x$ has exponent at most $n\max k_J$ and the hook-content products have at most $2n$ numerator and denominator factors of the form $1-x^v$ for $1\le v\le 3a$. Their first three log derivatives in $s$ are uniformly bounded, using the removable singularities of the scaled derivatives at zero. Real log convexity follows from tableaux.

Move nonclose lists by $a^{-23/50}$ against the gradient. The saving in the log is at least $a^{9/100}-a^{8/100}N^{160}$. Only the unselected thermal constraints remain, with the gap from Section 3.1. The old to new ratios without roots stay bounded before localization by (4), (7)–(8) and (10). Off the local domain use the two real products separately by tableau positivity and (6). The nonclose lists together cost at most $H_*\exp(-a^{7/100})$ as in P (24).

Close lists have stationary points within $a^{-9/20+\delta}N^{120}$ by the lower Hessian bound. The staircase targets give strict order within the column groups and on all later scalar axes, with log gaps at least $a^{-1}N^{-170}$ by the interchange proof of Section 4.1 and the upper Hessian bound when the midpoint is nearby. At each such point (9) gives $n-l\ge(1-o(1))n_*$. Thus for $c=0$, $F-r_0\ge n_*/2$, using (3) of the regular proof and $n_*\gtrsim a/R$. By (4), (7)–(8) and (10) the multiplier $\mathcal W$ of the paired difference against the new integrand satisfies
$$
             \mathcal W=1+o(1)\quad(c>0),\qquad
             \mathcal W=x^{r_0}(1+o(1))\quad(c=0).                            \tag{11}
$$
These relative estimates hold on complex balls of radius $N^{-40}$, and $\mathcal W$ is positive at the real point. The old factor at $l=n,c>0$ is irrelevant for close lists since $n-l>0$ there.

### 4.3. The alternating integral

For a close list with point $p$ and log Hessian $\mathcal H$ as above, its difference before the positive list weight is
$$
    (1+o(1))\frac{H_{\mathcal L}(p)
         \Delta_0(p) C_{\rm app}(p) C_{\rm ext}(p)\mathcal W(p)
                    V_y(p)\mathcal V(p)}
                             {a(2\pi)^{(t+m)/2}\sqrt{\det\mathcal H(p)}} .      \tag{12}
$$
All displayed factors are positive. We check the applicability of [P Section 6](../power-interval/Interval.md#6-the-local-integral-and-its-sign) with the estimates in [Q Section 5](../power-interval/Quantitative.md#5-the-sign-and-the-lower-bound).

* At the real point the product of all factors outside $H_{\mathcal L}$ has log bounded in absolute value by $N^6$. In particular even exponentially small radii have log size $O(W+H+\Lambda)=N^{o(1)}$, and each ordered difference has that log cost plus $O(\Lambda)$ by the log gaps. For (11) use $\alpha r_0\le O((1+W)R)$. For the exterior factors involving $x$ use $1-x\asymp\alpha$ and $\beta_3\gtrsim W/R\gg\alpha$. Outside the cube of radius $a^{-2/5}$ use (6) separately on both products. The log loss at least $a^{1/5-\delta}N^{-100}$ beats the polynomial approximation cost $a^{14\delta}$.
* On complex balls of radius $2a^{-4\delta}$ the Hessian varies relatively by at most $a^{-3\delta}N^{280}$ by the third derivative bound, so its determinant-normalized absolute Gaussian integral is $1+o(1)$ by Q. The cubic error on the cube is at most $a^{-1/5}N^{170}$. Outside the Vandermondes the relative derivatives of the remaining factors in (12) after the main exponential cost at most $N^{60}$ using (11) and Cauchy's estimate, the intergroup gaps and the local relative approximation of the true reciprocals. Each true reciprocal has bounded log derivatives of order one, also for ratios above one.
* For the analytic quotient in P (27), a later scalar equality within the ball can occur only within one of the scalar groups of Section 4.1. There the Laurent approximation is symmetric. Column symmetry within the column groups also holds. The centered integral therefore vanishes on every relevant equality hyperplane by simultaneous interchange with the corresponding angles. The square root continues from the real point by the Hessian bound. Thus the quotient by both Vandermondes extends there. Use exactly the nested rectangles of P, joining across gaps below $a^{-6\delta}$, of displacement at most $O((t+m+1)^{3/2}a^{-6\delta})$. On their product boundary the relative variation of the Vandermondes on the cube is $O(a^{-2/5+6\delta}N^4)$ by dividing by the larger modulus in each pair. This estimate uses the separation of the logs and is independent of the absolute size of each radius.

The relative Gaussian estimate and the maximum modulus argument of P (27) now give (12). The far and near estimates cover a group of size one or an empty list with the empty product convention.

### 4.4. One close list of sufficient size

Use [P Section 7](../power-interval/Interval.md#7-one-list-and-the-conclusion), with the common $L$ throughout. At $p_*$ each selected subset has a ground count with probabilities $z_I^b h_b(A_L)/K_L(z_I)$. Its mean is $O(a)$ by the count equation and the derivative estimate for $B_F$. In particular $(1-z_I)^{-1}=O(a)$. The [one-variable rounding estimate G (26)](../growing-interval/Interval.md#71-ground-counts) uses just these bounds and $\alpha L\to\infty$, both valid here. At the nearest integer the probability is at least $a^{-C_1}$ and its fixed-count log derivative in $s$ has magnitude $O((1+\Lambda)/s)$. The same rounding convention is used on ties.

Order the subsets of each orbit by decreasing $y_I=\prod_{j\in I}y_j$, breaking ties by increasing lexicographic order on the ordered index tuples. The rounded counts decrease in this order and give $\pi_J$. The flag of the ordered wedge basis is preserved by the upper triangular groups within the column groups. Thus the sums $\sigma_{0,j}$ of the rounded counts over selected subsets containing $j$ give an occurring highest weight. Sorting $h-\sigma_0$ within each group gives an allowed $\kappa$ by the PRV argument in P Section 7, with determinant shifts. Since the unsorted entries differ by at most $\sum k_J$ from the ordered column derivatives of $\log(T_F B_F)$, sorting changes each by at most $2\sum k_J$. By (9) the rounded total $l$ is below $n$.

For the principal specializations in this list, the argument of [G (27)](../growing-interval/Interval.md#72-the-two-kinds-of-character) still applies. The numerator intervals in each row differ by shifts of size at most $k_J$, and only $O(\sum k_J^2)$ factors at indices at least $L-\max k_J$ can differ. They are bounded away from zero since $\alpha L\to\infty$ and $\alpha\max k_J=o(1)$. The initial power costs $O(\alpha n\max(1,\max k_J))$ in the log, and pair factors cost at most $O(\Lambda)$ each. The derivative error in $s$ costs $O((n/a)(1+\sum k_J)+\sum k_J^2)$ by the same interval cancellation. This gives, including the staircases and $|\log y_j|\le W+H+O(\log\Lambda)$,
$$
            \|\nabla\log H_{\mathcal L}(p_*)\|\le N^4,\qquad
                       H_{\mathcal L}(p_*)\ge H_*\exp(-N^5).
$$
The later scalar derivatives are unchanged. All these estimates allow empty selection as well. Moving to its close point costs $o(1)$ in log value by the lower Hessian bound. Thus (12) gives a contribution at least $H_*\exp(-N^7)$ with positive weight. This dominates the replacement and nonclose errors since $N^7=o(a^{6\delta})$. All close differences have positive sign. The step strictly increases the multiplicity, contradicting its choice. This completes the large log fugacity argument. $\square$
