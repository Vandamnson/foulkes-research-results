# Removing the high crossing degrees after coefficient extraction

We work with [the cut and real point](Cut.md) and [the exact coefficient](../cycle-roots/Marks.md#1-exact-extraction). In the two residual alphabets multiply degree $l$ of the **crossing factors only** by $z_0^l$. This variable is independent of count $z$. Keep the contraction unchanged. Use $Q^{[h]}$ for the coefficient of $z_0^h$ in $Q$, and $Q^\circ=Q^{[0]}$. Set
$$
        K=\lceil a^{20\sigma}\rceil,\quad
        H_*=(\mathcal F Q_F^\circ)(P_*),\quad C_\nu=\prod_{\rm large} f^{\nu_i}
                                            \prod_{\rm small} d_{\nu_i}.
$$
Here $P_*$ is the minimum **without** auxiliary crossings, for the new shape. In estimates use $a^{-6\sigma/5}\le\tau=a^{-\sigma-\eta}$, $N=a^{2\sigma}$, $H=a^{1-\sigma}$, and $d$ as in (1) of the cut calculation.

**Lemma 2.** For either endpoint the sum of the absolute values of the **extracted** contributions of degrees $h>K$, divided by the new $C_\nu$, is at most
$$
                          H_*\exp(-a^{17\sigma}).                            \tag{1}
$$
This estimate permits the entire residual diagram to be removed.

## 1. Moving a coefficient of fixed crossing degree

The [pole cancellation](../ternary-interval/Interval.md#3-the-exact-coefficient) at a column variable $y_j=-v$, $v$ a scalar, still holds coefficientwise in $z_0$. Indeed the two terms of the crossing log for each color at each $l$ cancel there, with the same factor $z_0^l$, by [the lists in formula (1)](../middle-columns/Marks.md#1-exact-identity). All site cancellations and the contraction are unchanged. After the other denominators cancel against alternating factors the crossed exponent is still at most $-h_j+O(t+m)$. This is a statement **after** extracting count and marks and before separating strips. Thus for any fixed total degree $h$ we can use one set of real radii chosen for that degree. The same is true for the sum through $K$.

Use $P_*$ from the new coefficient as origin. Denote the four center lists there by $C$ with their signs of alphabet specified as in [Cut, Section 4](Cut.md#4-separation-at-the-corrected-point), using the new stationary scales. For every center with $C\le2H$ increase the corresponding hit variable by a log displacement $\delta\ge0$, the same for all such centers. These are later scalars, height bits with small $y_j$, and deficit bits with small $1/y_j$. Indeed the scalings are $O(e^{-W}a^{-1}\mathfrak p)$ there. No variable is hit in both directions, and the choices agree with the base count convention at $P_0$. Hold $w_0$ fixed along with all other coordinates, including the numerical marks. Write $P_\delta$ for this point. We use $\delta\le a^{-100d}$. Every changed variable satisfies $e^W t_j\le a^{-\sigma}\mathfrak p$ at the starting point. Each affected unmarked site has a hit and small weight, so symmetric poles are avoided in the real domain. Unaffected sites keep their weights.

Finally displace all column logs down by at most $a^{-5}$ at fixed $w$, avoiding scalar log radii by at least $a^{-7}$. As in [the previous pole estimate](../strip-moments/Sign.md#1-exact-expansion-and-negligible-errors), the Weyl factors, staircases and $C(y)$ then cost at most $\exp(N^6)$. The infinitesimal displacement decreases positive site products and costs $o(1)$ in other log bounds, using target sizes and the auxiliary derivatives. For the estimates below it may be included in $P_\delta$, with an extra $O(a^{-4})$ inside displacement bounds for auxiliary quantities and $o(1)$ in the final log cost.

At these real radii the new product without crossings satisfies
$$
      (\mathcal F Q_F^\circ)(P_\delta)
                      \le H_*\exp(a^{1+10d}\delta^2+o(1)).                    \tag{2}
$$
Indeed its first derivative vanishes at $\delta=0$. For the second derivative, the site terms with any changed hit have log curvature bounded by twice the first weight, times the square of the number of changed hits. The unrestricted sum of this bound is $O(a\mathfrak p)$ by independence, the weight sum and the extra $e^{-W}$ in each hit mean. Marked terms have first weights. The log of $Q^\circ$ has the stated derivative bound on the maximum-norm boxes by directional Cauchy. This proves (2). The real old product including its $C_{\nu^-}/C_\nu$ and the changed targets is at most a constant times the same right side by [the cap and row estimates](../strip-moments/Coefficients.md#1-statement) with no auxiliary crossings and the cap bound for the unmarked factors. At $c>0$ the factor $|z|\le2e^W$ is absorbed by the removal estimate. At $c=0$ the symmetric empty subset gives $z<1$.

## 2. A comparison for a smaller shape

Fix either endpoint and its cap. Write $D_i$ for its sizes until the end of this note. Expand $R$ by Pieri. A chain with $h_i$ removals in each color, ending at $\mu$, contributes, apart from the elementary or complete center multipliers before scaling,
$$
                   C_\mu Q^\circ(\mu)\prod_{\rm large}p_i^{h_i}.              \tag{3}
$$
In fact for a large color at the inverse variable $t_i=D_i u_i$ the strip uses the dimension ratio $d_{\mu_i}/d_{\nu_i}$ and $(p_i/t_i)^{h_i}$. Multiplication by the density $e^{-t_i}t_i^{D_i}/D_i!$ changes it to the density of shape $D_i-h_i+1$ with the factorial ratio $(D_i-h_i)!/D_i!$. The small sign simply lowers the Schur target. This proves (3), including deletion to the empty diagram. For the old endpoint use its own starting shape in this formula.

First take
$$
                   K<h=\sum h_i\le a^{1-50d}.                               \tag{4}
$$
All large sizes remain at least $\tfrac12a^{1-d}$. The [site estimates without crossings](Cut.md#4-separation-at-the-corrected-point) apply to every such subshape, using the original designations and real coordinates. The scale $p_i/D_i$ changes relatively by $O(a^{-49d})$ at most. Only a bounded factor in the site coefficient estimates is needed, as no root separation is used in these bounds. Thus on arbitrary phases the modulus of $P_{d_0}e^{A_{d_0}}Q^\circ(\mu)$ is bounded by its real value there, by [the angular estimate (2)](../strip-moments/Angles.md#2-the-angular-inequality) and the positive removed factors. Here $d_0$ denotes the selected cap. The curvature test for the sites uses the original scalar and mark weights, and the uniform log and two derivative gains for the residual part hold with the changed shapes. For example the central gamma disk is around $u=1$ at the new size and all scaled site coefficients obey the same bounds there. The first sums, their perturbation estimates and hit-variable disks are independent of the residual shapes.

At the real point $P_\delta$ put $\omega_i=p_i/(D_i u_i^\star)$ on large colors at the starting shape's gamma saddle, and $\omega_i=1/L_i$ on small colors. Use these scales on both shapes in the next ratio $Z_\mu/Z_\nu$. The ratio of (3) to $C_\nu Q^\circ(\nu)$ at this endpoint is
$$
       \left(\prod_i\frac{d_{\mu_i}}{d_{\nu_i}}\omega_i^{h_i}\right)
       \left(\prod_{\rm large}\frac{D_i^{h_i}}{(D_i)_{h_i}}\right)
       \frac{Z_\mu}{Z_\nu}
                      \exp\!\left(O(1)+O(a^{-4000d}h^2/a)\right).            \tag{5}
$$
Here $(D)_j=D!/(D-j)!$ and the scalars are positive.

To verify the error, use [the stationary gamma formula (7)](../cycle-roots/Marks.md#5-two-or-fewer-gamma-variables). For $u$ near the starting saddle put $E_\nu(u)=\log Z_\nu$ at scales $p_i/(D_i u_i)$, with the small scales fixed, and use $E_\mu$ at these **same** scales. Both have derivatives through second order $O(a^{1-15000d})$ there, and the derivatives of their difference through order two are $O(h a^{-16000d})$ by the corner bound and Cauchy on the $a^{-100d}$ disk. The new size in $E_\mu$ replaces $u_i$ by $(1-h_i/D_i)u_i$. Evaluate both exponents first at $u^\star$ and expand $E_\mu$ in that substitution. The derivative of $E_\nu$ in $\log u_i$ is $D_i(u_i^\star-1)$ by stationarity. Thus the linear term combines with the change of gamma density as
$$
        -h_i(u_i^\star-1)-h_i(\log u_i^\star-u_i^\star+1)
                           =-h_i\log u_i^\star.
$$
The second-order errors, including the derivative difference, are $O(a^{-14000d}h^2/a)$ since $h_i/D_i\le 2h a^{-1+d}$. The new gradient there is $O(h a^{-14000d})$ by the same derivative bounds, $u_i^\star=1+O(a^{-14000d})$, and the changed density. The loss from moving to the new stationary point is $O(a^{-10000d}h^2/a)$ by the negative gamma Hessian of magnitude at least a constant times $a^{1-d}$ on the real box. This proves (5) after using the factorials, with $O(1)$ more than sufficient for the two relative errors of the stationary formula. No small color requires an inverse moment.

## 3. Retaining the factorial loss on the long portions

For (4) take
$$
                              \delta=a^{-100d}h/a .
$$
We claim that the sum of the absolute strip multipliers times (5), at the displaced real point and with prescribed $h_i$, is bounded by
$$
        \exp\big(a^{9\sigma}-\tau h-\delta h/4\big).                           \tag{6}
$$
The multipliers before scaling contribute a reciprocal hit variable per box on their own strip, with the reciprocal convention of the four lists for the other centers. They have the same absolute values at arbitrary phases.

First freeze the scales and $A_i,B_i^*$ at the starting point of this endpoint before displacement. Each near center gains the factor $\exp(\delta)$ in its denominator. An unmoved or oppositely moved center was larger than $2H$ at the new endpoint, and remains above $1.5H$ even after a loss $\exp(2\delta+o(1))$. The original separation with $20\tau$ is available by [Cut, Section 4](Cut.md#4-separation-at-the-corrected-point). In the actual displaced calculation the following costs suffice, in addition to the changes along a chain in (21) of [the strip estimate](Response.md#5-long-strips-and-the-actual-function).

* In a large color the change of $\log\omega_i$ with $\delta$ costs $O(a^{-1000d}\delta)$ by the holomorphic displacement $u^\star-1=O(a^{-14000d})$ and Cauchy along the chosen vector on the $a^{-d}$ box. A small color pays $O(a^{2d}\delta)$ by the perturbation of its shifted sum.
* In the single-corner factors (21) there, movement of $A_i,H B_i^*$ from varying the radii costs $O(a^{-1000d}\delta)$ by (14) of that argument and the same Cauchy estimate. The implicit gamma and the shifted scales satisfy the site bounds on that box. All estimates allow $o(1)$ total for the final infinitesimal displacement.
* Write $h_S^{\rm col}$ for the number removed in small colors, reserving $h_S$ below for short portions in either class. The quadratic error from the changes along a chain in (21) is bounded by
$$
         O\big(a^{-1+23000d}h_S^{\rm col}h+
                            a^{-1-\sigma+23000d}h^2\big).
$$
The second term is $o(\delta h)$. The first and the small-scale cost $O(a^{2d}\delta h_S^{\rm col})$ are together
$$
              o(\delta h)+o\left(\sum_{\rm small} h_i^2/D_i\right)
$$
by $2xy\le x^2+y^2$, since $D_i\le a^{1-10^5d}$ on small signs. Empty colors contribute zero throughout. The error $O(a^{-4000d}h^2/a)$ in (5) is $o(\delta h)$.

For small colors now use [the long and short portion estimate](Response.md#51-a-horizontal-strip), retaining a loss of $2\tau h_i$ and $c_1 h_i^2/D_i$ in the log for an absolute $c_1>0$, in addition to the displacement gain. For example in (23) there, reserve $2\tau$ per box and use the remaining $2\tau$ to absorb the loss $h_L/(4H)$. A fixed positive loss is available on short portions. These estimates absorb the small-color errors above.

For a large color write $D=D_i$, $r=h_i$, and consider its long removals across all strips. Use the original length $n_v$ of each index $v$ in its orientation, counting rows and columns separately. In the bound (23) of the same reference replace the distance term by retaining a falling factorial as follows. For a position $j$ in a long horizontal removal,
$$
              \frac{|r_i(j)|}{|r_i(n_v)|}
                           \le (j/n_v)^{1-\kappa},\qquad
                        \kappa=a^{-\sigma+1000d}.
$$
Indeed the derivative with respect to $\log j$ of $\log|r_i(j)|$ is $1+O(H a^{-1+500d})$ by (14) there. Use $r_i(-j)$ for the transposed argument. The index shift of the content in each position costs $o(\tau)$ in log, as in (23). Retain at least $2\tau$ per box in addition to the displacement gain, paying also for the $O(a^{-17\sigma/10})$ corner error. Each index has distinct removed positions, so the product of the displayed ratios for $l_v$ long removals is at most
$$
                         ((n_v)_{l_v}/n_v^{l_v})^{1-\kappa}.
$$
This estimate includes a whole row or column disappearing in one strip. For the other $r_S$ short removals pay as in Section 5.1 there, keeping a fixed loss of $.05r_S$ in log.

The original long row and column bins have combined size at most $D+(3D/H)^2$ because only the intersections are counted twice. Adjoin a bin of zero removals when necessary so that their total $D'$ lies between $D$ and $D+(3D/H)^2$. With $I(v)=v+(1-v)\log(1-v)$, $I(1)=1$, the [falling factorial calculation](../strip-moments/Strips.md#1-a-dimension-ratio) and convexity give
$$
     \sum_v\log((n_v)_{l_v}/n_v^{l_v})
                 \le -D'I((r-r_S)/D')+O((1+D/H)\Lambda).
$$
The empty list gives the same bound with zero on the left. Replacing $D'$ by $D$ costs $O((D/H)^2)$ since $r/D=O(a^{-49d})$ in (4), and replacing $r-r_S$ by $r$ costs $O(a^{-49d}r_S)=o(r_S)$ by $I'(v)=-\log(1-v)$. The latter cost is paid by the short removals. The loss $D I(r/D)$ cancels the log of $D^r/(D)_r$ in (5) up to $O(\Lambda)$, leaving at most
$$
                    O(\kappa r^2/D)=o(\delta h)
$$
from $1-\kappa$, since $D\ge\tfrac12 a^{1-d}$. The estimates for summing over all chains, after taking out these uniform factors, cost at most $a^{7\sigma}$ in log by [Section 5.2](Response.md#52-successive-strips). This includes the hook errors (22) there. Thus the retained gains imply (6).

By (2) the displacement costs at most $a^{-90d}\delta h+o(1)$ in log. The pole and staircase cost is at most $N^6$, the number of degree pairs is polynomial, and $\tau K\ge a^{18.8\sigma}$. This proves (1) over (4) with room to spare.

## 4. Larger removals

For $h>a^{1-50d}$ take $\delta=a^{-100d}$. We give the estimate directly under the original inverse moments, allowing deletion of the whole diagram. At arbitrary phases normalize each small color by its positive shifted sum and each large color by $D_i/p_i$ in modulus at gamma variable one. With these scalings every center in modulus is at least
$$
                               \max(w_i,b_i)\exp(\delta/2)                           \tag{7}
$$
for sufficiently large $a$. To see this, at the original point the corrected side factors differ from their raw counterparts relatively by $O(a^{-17000d}+Ha^{-1+500d})=o(\delta)$, and $u^\star-1=o(\delta)$. At near centers we gain $\delta$ in log. For **small** colors the shifted sum also changes. Its unrestricted terms at the positive radii are nondecreasing because a hit displacement at fixed $w_0$ has nonnegative exponent on every term, including after imposing a shifted cap. Thus $L_i$ cannot decrease apart from the infinitesimal final displacement. Large scalings at gamma variable one do not change. All other centers exceed $1.5H$ even with the displacements. This proves (7), including both endpoints.

Expand the strips before estimating any inverse moments. By [the dimension bound for arbitrary strips](../strip-moments/Strips.md#1-a-dimension-ratio) on each color, the product of the dimension ratios, the center terms and the full inverse moments of the removed degrees is bounded by
$$
                           \exp(2a^{.8}-\delta h/2).
$$
Use side bound $\max(w_i,b_i)$ for each nonempty color. Small colors have no inverse moments, which only decreases the majorant. The remaining site scalar on each subshape, on inverse disks of radii $a^{1000d}$, is bounded by $\exp(a^{1-10000d})$. Indeed the [unscaled coefficient bound (5)](../cycle-roots/Marks.md#4-site-estimates-and-the-tails-of-the-integrals) incurs $a^{1000dl}$ on degree $l$ in place of $a^{100dl}$. In [the site-only maximum estimate](../cycle-roots/Characters.md#3-first-bound-with-the-crossing-factors-absent) use $\rho=a^{-10000d}$ as there. In the ordinary block sum replace $201d$ by $1100d$. For the forward ratio without singletons the worst length two costs at most $O(a^{-17800d})$ by $\rho^2$. A singleton costs the stronger small-size factor unless only the distinguished position is fixed, in which case at least two positions move. The exceptional degree-two term still costs $O(a^{-1+2100d})$. The arbitrary small singleton adjustments cost $\exp(O(\sum_{\rm small}D_i))$. These prove the stated bound.

The remaining site powers $l_i\le D_i-h_i$ cost, for a large color, at most
$$
  a^{-1000d l_i}D_i^{l_i}/(D_i-h_i)_{l_i}
                  \le \exp(D_i a^{-1000d})
$$
by [the inverse moment bound (4)](../strip-moments/Strips.md#2-application-to-inverse-moments), including value one for an empty remainder. Indeed $(D_i-h_i)_{l_i}\ge l_i!$ on the stated range. Sum over the polynomially many powers and at most $\exp(a^{.6})$ strip chains as in that argument. Since $D_i\le a(\log a)^{10}$ and $d$ ranges over a fixed finite set of positive numbers, $D_i a^{-1000d}=O(a^{1-999d})$. Relative to the real crossing-free product we have log cost at most $O(a^{1-999d})$ from its residual scalar, the small prefactor and these site costs. The site product before this scalar is bounded by its positive real value. Together with (2), the total log cost against $H_*$ is at most
$$
              -\delta h/2+O(a^{1-999d}+a^{.8}+N^6)+a^{1+10d}\delta^2 .
$$
Here $\delta h>a^{1-150d}$ while the last term is $a^{1-190d}$. This proves (1) also for the larger removals. $\square$
