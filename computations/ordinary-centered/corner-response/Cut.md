# Selecting the cut by a reference minimum

We prove the separation used in [the ordinary comparison](Proof.md). We do not assume a gap in the input diagram. Retained rows and columns will be chosen by different tests, using the two signs in [the letter identity](Letters.md#2-matching-the-linear-and-quadratic-terms).

## 1. Notation and the real estimates

Take a step with [the sizes (2) of the main argument](Proof.md#2-sizes-and-a-step). Write
$$
      \sigma=10^{-7},\qquad H=a^{1-\sigma},\quad \eta=\sigma/10^{22},
       \quad \tau=a^{-\sigma-\eta},\quad N=a^{2\sigma},\quad\Lambda=\log a.
$$
Write $\mathfrak p$ in estimates for a fixed power of $\Lambda$, possibly changing at each use. Use the following cuts, all with thresholds between $.95H$ and $1.06H$.

* Retain the first $t$ rows above the row threshold. They include rows one to three.
* Absorb the first $c$ columns with $n-\lambda'_j$ below the deficit threshold. Keep the next $m$ columns with height above the height threshold.
* Define
$$
 h_j=\lambda'_{c+j}-t,\quad
 \gamma=((\lambda_i-c-m)_+)_{i=t+1}^n,\qquad
 \xi=((c-\lambda_i)_+)_{i=n,\ldots,t+1},\qquad (D_+,D_-)=(|\gamma|,|\xi|).
$$
Drop zero parts. Then $c\le r_*\le c+m$, $t,m\le N$, $D_++D_-\lesssim aR^3$, by [the counting argument](../strip-moments/Proof.md#2-the-choice-of-the-cutoff). Indeed each retained column costs at least $.95H-2$ in the variation from the median, each retained row below row two costs at least $.95H-r_*$. All retained rows reach column $c+m$. The three small losses $c+m$, $t$ and $r_*$ are $o(\tau H)$.

Use [the product and targets (7)](../cycle-roots/Proof.md#4-the-real-minimum) with $F=f-c$, $M_i=\lambda_i-c$, $M'_2=M_2$, $M'_i=M_i+t-i$ for $i\ge3$. The positive product before the targets is $P_F\exp(A_F)$ and the one including them is $\mathcal F$. Small colors have no numerical mark. For the final cuts take
$$
 d\in\{\sigma/10^6,\sigma/10^{12},\sigma/10^{18}\},\qquad
       D_i\ge a^{1-d}\ \text{on large colors},\qquad
       D_i\le a^{1-10^5d}\ \text{on small colors}.                            \tag{1}
$$
The three exceptional ranges are disjoint, and there are just two colors. Use the [exterior estimate (8)](../cycle-roots/Proof.md#4-the-real-minimum) and [real calculation](../middle-columns/Radii.md) to obtain the unique real minimum $P_0$ of $\mathcal F$. These inputs use only the lower bounds $.9H$ for retained moment sizes $\lambda_t,h_j,n-h_j$, the variation and the sizes just checked. More precisely the errors in (8) are $O(t(c+m)+\sum_{\rm small}D_i)$ and a proportional $O((c+t)/H)$, both within its margins. The individual price bounds in (9) of the same proof use $\sigma$ here, with fixed constants allowed at the thresholds. The perturbation estimates with rank $N$ use [the sum of weights and exponential moment](../strip-moments/Proof.md#3-moments-without-a-factor-for-every-coordinate).

Recall $x=e^{-s/a}$, $x_j=e^{-\beta_j}$ for later scalars, $y_j=e^{v_j}$, $z=e^w$, $z_I=z\prod_{j\in I}y_j$, $\epsilon_I=(-1)^{c+|I|}$, $I_0=\{j:v_j>0\}$, $w_0=\log z_{I_0}$ and $W=\max(0,w_0)$. A bit hit is a departure from its choice in $I_0$. Write $\delta_+=-1,\delta_-=1$ and
$$
 L^{[j]}=\sum_I z_I\sum_{v,l\ge0}
 \frac{p_+^v p_-^l}{v!l!}H_{F-|I|+l-v+j},\quad
 L_i=L^{[\delta_i]},\quad
 L_\infty=\sum_I z_I(1-x)^{-1}\prod_{j\ge3}(1-x_j)^{-1}e^{p_++p_-}.
$$
Here $H_k$ sums scalar monomials of total degree at most $k$ excluding the constant letter, with value zero for negative $k$. The bounds used below include
$$
      L_i\sim L_\infty,\quad ae^W/\mathfrak p\le L_\infty\lesssim a e^W,
                 \qquad p_i=D_i/L_i\quad(i\ {\rm large}).                    \tag{2}
$$
The same real estimates hold at a **reference cut** with all three thresholds $1.05H$ and every nonempty color numerical. There is no need for a lower area bound at this reference point. In the real calculation, the exterior inequality only improves on including more numerical area, coercivity for each mark uses its positive target, and (2) follows by deleting a single mark. The weight and exponential moment estimates use only the upper bounds on the sum of the areas and on $p_i$. We will use no angular estimate in a reference mark direction.

## 2. Choosing the three thresholds

At the reference minimum form the two real numbers
$$
   u_i=\frac{L^{[2\delta_i]}+
           \sum_I\epsilon_I z_I^2 H^{(2)}_{F-|I|+\delta_i}}{L_i^2},
                     \qquad |u_i|\le\mathfrak p/a .                           \tag{3}
$$
Here $H^{(2)}$ squares the scalar letters before summing. The bound uses the largest first weight $e^W$ as an upper bound on each extra power. Formula (3) is twice the single $q_{i2}$ coefficient from sites after scaling by $1/L_i$. Outer cycle one uses a part of size two and outer cycle two uses a part of size one.

Choose a common $U\in[.99H,1.01H]$ at distance at least $40\tau H$ from the transformed sizes in the following table for all original sizes $v$ between $.95H$ and $1.05H$.
$$
\begin{array}{c|c}
  v & \text{transformed size}\\ \hline
  \lambda_j,\ j\ge3 & v/(1+u_+v)\\
  \lambda'_j & v/(1-u_+v)\\
  n-\lambda'_j & v/(1-u_-v)
\end{array}                                                                   \tag{4}
$$
Each list has $O(a^\sigma R^3)$ entries in this window counting repetitions, by the same variation argument as in Section 1. Hence the total excluded length is $O(a^{-\eta}R^3 H)=o(H)$. The three functions are increasing on the window and tend uniformly to the identity in relative error there. Use their inverse images of $U$ as row, height and deficit thresholds. These cuts refine the reference one by retaining additional rows and two kinds of bits. The number of distinct original lengths is unrestricted.

## 3. Comparing the two real minima

We show that (3) changes by at most $a^{-1-100d}$ on passing to the new minimum. This is needed since the order $H/a$ relative correction in (4) can exceed the new relative gap $\tau$. Quantities at the reference cut have superscript $o$ in this section. Choose (1) at the new cut only.

Construct a point $\widehat P$ in the new product by keeping the old scalar and bit coordinates and keeping the old base count $w_0$. A newly retained column on the deficit side is now on by default. Let $J_+$ consist of the new row axes and height bits, and $J_-$ of the new deficit bits. For $j\in J_i$ let $m_j$ be its new target in the hit direction, namely $M'_j,h_j$ or $n-h_j$. Use $t_j=x_j,y_j,1/y_j$ respectively as hit variables and set
$$
           t_j=m_j/L_i^o,\qquad p_i=D_i/L_i^o\ (i\ {\rm large}).
$$
Again omit small marks. All these new hit variables satisfy $e^{W^o} t_j\le a^{-\sigma}\mathfrak p$, so no symmetric pole is introduced. At fixed base count the old no-hit terms retain both parity and cap, because a column changing from absorbed to on by default raises $F$ and $|I|$ equally. Each new positive hit costs one cap position and a negative hit restores one.

**First-weight calculation.** We have
$$
       D_i^o=D_i+\sum_{j\in J_i}m_j+O(N(c+m+N+1)).
$$
Indeed removing new rows from $\gamma^o$ costs their lengths beyond the old columns, then removing the new height columns costs their heights below all retained rows. Deleting columns of $\xi^o$ costs precisely the deficits through $n$ of the corresponding original columns. The displayed slack covers the target shifts and staircases. Consequently
$$
 \left|p_i+\sum_{j\in J_i}t_j-p_i^o\right|
                   \le e^{-W^o}a^{-90000d},\qquad
     \sum_{j\in J_+\cup J_-} t_j\le e^{-W^o}\mathfrak p .                    \tag{5}
$$
A missing amount from a small color is included in this bound.

In a formal variable $v$ for the total number of hits and marks of one sign the factor $e^{p_i^o v}$ becomes
$$
        e^{p_i v}\prod_{\rm new\ rows}(1-t_jv)^{-1}
                     \prod_{\rm new\ bits}(1+t_jv).
$$
The log difference in absolute coefficient norm at $|v|=1$ costs at most the first error in (5) plus $O(\sum t_j^2)$, and the same estimate holds with one degree weight. This follows by summing each series from degree two onward. Exponentiating gives a relative absolute coefficient error $\le e^{-W^o}a^{-89000d}$ against the reference exponential evaluated at one, using $p_i^o\le\mathfrak p$. These are estimates before imposing the cap. Hence the same absolute errors against the unrestricted first weights apply after imposing any of the finitely shifted caps. Multiplication by an old hit count adds at most $\mathfrak p s_j^*$ in the unrestricted sums by independence and the geometric first moments, with $s_j^*$ the reference weight $\min(1,e^{W^o-\beta_j})$ or $\min(1,e^{W^o-|v_j|})$. The second exponent divided by $a$ costs at most a log power.

**Higher powers and gradients.** In $\log(P_F e^{A_F})$ the part beyond the first powers consists of the unmarked log minus its linear terms. No-hit terms of this part agree exactly. A term with a new hit has weight at most $e^{W^o}\max t_j$, so that in the remaining higher powers it costs this factor times a constant times the first weight, also for one log derivative. The first weights with at least one new hit sum to at most $O(a\mathfrak p)$ by (2), (5) and the unrestricted product, with the same extra factors for old moments just described. For a new hit the first-order derivative is $t_j L_i^o(1+O(a^{-80000d}))$, by deleting one unit or switching off the bit and using the shifted first sums. For a scalar, further units after deletion contribute an extra relative $O(\mathfrak p t_j)$, while for a bit one must exclude further hits. The new mark derivatives are exactly $p_i L_i$.

Use weights $s_j^*$ evaluated at $\widehat P$ as just described, assigning weight one to the count, scaled second coordinate and numerical marks. In these coordinates keeping the preferred-bit set fixed, the preceding estimates and the target changes of size $O(N)$ on each old axis prove
$$
             |\partial_j\log\mathcal F(\widehat P)|
                                    \le a^{1-70000d}s_j^*.                    \tag{6}
$$
For the count and old bits use the log of the count at the preferred subset and the logarithms of the hit variables. The preferred bit convention eliminates any change of order $n$ in an old target.

**Curvature.** The proof of [the weighted curvature estimate](../strip-moments/Angles.md#2-the-angular-inequality) for the product without $Q$ gives a lower bound $a^{1-6d}\operatorname{diag}(s_j^*)$ on the Hessian near $\widehat P$ within maximum distance $a^{-d}$ in the real domain. Here are the hypotheses at this point. The scalar levels, $W^o$, third axis and the two count scales are unchanged. The sum of weights stays bounded by a log power by (5), and $s_j^*\ge a^{-2\sigma}$ by (2) for all new hits. The new unrestricted first sum is asymptotic to the reference sum by (5). The numerical marks satisfy $p_i\ge a^{-d}e^{-W^o}/\mathfrak p$ and $p_i\le\mathfrak p e^{-W^o}$. Thus for positive maximum the separate base, one-hit and one-mark progressions give the stated lower bound. For zero maximum the independent later geometric exponents and bit indicators have the same exponential moment bound as before, and using each mark at its mode and one higher costs at most a factor $a^{2d}$ per extra mark. All the progressions fit the cap. There is no need to remove any levels for this curvature bound. Convexity holds up to the symmetric poles. The weak-coordinate mixed Hessian bound $a^{1+4d}s_i^*s_j^*$ for $i\ne j$, $s_i^*\le a^{-d}$ follows from the unrestricted first moment calculation in [the same argument](../strip-moments/Angles.md#3-locating-the-common-point-before-selecting-orbits), since a hit on that axis still ensures small unmarked weight.

Minimize on the real box about $\widehat P$ of radius $a^{-300d}$. The poles have infinite cost. As in the cited boundary argument, the curvature and (6) imply $\sum s_j^*|\Delta_j|\le a^{-69000d}$ for the displacement. This excludes all faces with $s_i^*>a^{-d}$. For a weak face the diagonal gives outward derivative at least $a^{1-306d}s_i^*$ against a mixed loss at most $a^{1+4d}s_i^*a^{-69000d}$ and the initial error (6). Thus the minimum is interior, so it is the new $P_0$.

In (3) the shifted first sums have already been compared at $\widehat P$. In the sum with squared weights all no-hit terms agree exactly, and terms with a new hit cost $O(a^{1-\sigma}\mathfrak p)$ by the same higher-power estimate. Moving to $P_0$ changes numerator terms in absolute sum by $O(a^{1-300d}e^{2W^o}\mathfrak p)$ and the denominator relatively by $O(a^{-300d}\mathfrak p)$ by the exponential moments. With (2) this proves the claimed $a^{-1-100d}$ bound.

## 4. Separation at the corrected point

In [the coefficient formula](../cycle-roots/Marks.md#1-exact-extraction) omit only the crossing factors in the two auxiliary alphabets, retaining the contraction. Denote this scalar by $Q^\circ$, and let $P_*$ minimize $\mathcal F Q^\circ_F$ locally as in [the weighted real argument](../strip-moments/Angles.md#3-locating-the-common-point-before-selecting-orbits). Throughout, the old endpoint has cap $F+e$ and, if $c>0$, a row of size $c$ deleted from $\xi$. We record why this use needs no separation to start with.

* The [coefficient estimates](../strip-moments/Coefficients.md) with the crossings omitted apply. The only uses of the old gap were to bound the crossing centers, their strip removals, and the extra character log. None occur here. The site-only bound is (5) of [the earlier proof](../cycle-roots/Characters.md#3-first-bound-with-the-crossing-factors-absent), allowing the fixed factor $1.1$ on the sides as in [Section 3](Response.md#3-preliminary-uniform-bounds). The inverse moment tails use the proof with zero strips. The site bounds through the two-variable integral and the two weighted derivative gains are unchanged. This also applies along the row deletion, since $c\le a^{.81}$ and a large size stays above $\tfrac12a^{1-d}$. In the deletion cost replace $2H$ by $3H$, which is within the margin.
* Consequently the [angle and minimization estimates](../strip-moments/Angles.md) apply to this scalar, giving $\|P_*-P_0\|_\infty\le a^{-300d}$ with the count at the preferred bit set. The coordinate orders, groups, removal of levels and derivative estimates there hold with this choice of $P_*$. The product including the contraction has the stated permutation symmetries.
* At $P_*$ take $u_i$ in (2) of [the letter calculation](Letters.md#2-matching-the-linear-and-quadratic-terms) at the stationary point of the [gamma calculation](../cycle-roots/Marks.md#5-two-or-fewer-gamma-variables), denoted henceforth by $u_i^\star$ to distinguish it from (3) here. In particular $u_i^\star=1+O(a^{-14000d})$. The log of the expectation differs from its stationary exponent by $o(1)$ uniformly on the smaller complex coordinate boxes of radius $a^{-d}$, so first coordinate derivatives differ by $O(a^d)$ there by Cauchy. Stationarity in the gamma coordinates is exact. The $p_i$ equations for the exponent and each retained moment in [the letter identity](Letters.md#2-matching-the-linear-and-quadratic-terms) therefore have error $O(a^d)$, since the site-only scalar multiplies the same unmarked factors before differentiating. In (3) there this costs $O(a^d/D_i)=O(a^{-1+2d})$ at large colors. This and the additive $O(a^d)$ errors are absorbed in (4) there. Bit derivatives in the original coordinates use at most one additional count derivative.

Write $A_i,B_i^*,r_i$ as in [the content estimate](Response.md#1-statement) for this shape and array. We claim
$$
       |B_i^*/A_i^2-u_i|\le a^{-1-50d}                                      \tag{7}
$$
with the **reference** numbers (3). At $P_0$ with scales $1/L_i$ twice the pure $q_{i2}$ coefficient is exactly (3) for the new cut, already compared in Section 3. Moving to $P_*$ and using $p_i/(D_i u_i^\star)$ for large colors changes it by $O(a^{-1-300d}\mathfrak p)$ by (2), the moment bounds and the displacement estimates. In $B_i^*$, terms with any additional formal cycles beyond the one struck in (13) of [the character calculation](Response.md#3-preliminary-uniform-bounds) contribute $O(a^{-1-8000d})$ by the unstruck savings there, including small singletons. Also $A_i=1+O(a^{-17000d})$. This proves (7).

Use $U_i=U/A_i$ in the content estimate at the real point. Equation (4) and (7) compare $A_i|r_i(\pm v)|$ with the transformed sizes up to $o(\tau H)$ on the window. The same conclusion holds on changing a length, height or deficit in the window by $O(c+m+t)$, by the derivative bounds on the fractional functions. The positive residual sides are at most the first unretained row length and the first lower column height past the retained columns. The negative sides are at most $c$ and the deficit of the last absorbed column, taking zero for absent sides. Therefore
$$
       \max\{|r_i(w_i)|,|r_i(-b_i)|\}\le(1-25\tau)U_i .
$$
For the four lists of centers
$$
      v/\omega_+,\quad 1/(v\omega_-)\quad(v=1,x,x_3,\ldots,x_t),
                 \qquad y_j/\omega_+,\quad 1/(y_j\omega_-)
$$
all centers exceed $(1+25\tau)U_i$. Indeed positive scalar and bit hits and negative bit hits with center at most $2H$ have the expansion (4) of [the letter calculation](Letters.md#2-matching-the-linear-and-quadratic-terms). Their targets must thus be at most $3H$, and whenever they are above $1.05H$ they already clear the bound. Otherwise use (4) here with the staircase and column shifts as before. The other scalar centers and all centers with multiplier at least one are large by (2). This proves separation.

The conclusions with $20\tau$ in place of $25\tau$ persist at the older cap and along removal of the row from $\xi$. For the cap, the diagonal estimate changes the raw shifted sums relatively by $O(\mathfrak p/a)$, and the log of the normalized site scalar on the central gamma domain changes by $O(a^{-4000d})$ or less by the cap interpolation in [the gamma calculation](../cycle-roots/Marks.md#3-normalization-and-centers) **before** the gamma integration. In fact the $O(a^{1-16000d})$ bound on the interpolation disk of radius $a^{1-d}\exp(\alpha'(F-m))/e$ suffices. For each corner the change in this log at fixed scales is $O(a^{-17000d})$. A change in $D_i$ in the denominator at fixed $u$ rescales that $u$ by a relative $O(1/D_i)$ and the first two site derivatives there cost $O(a^{1-15000d})$. The gamma stationary equations thus change their solutions by at most $a^{-1+200d}$ per cap or corner by Cauchy on the box of radius $a^{-100d}$ and contraction. The explicit normalization changes and (15) of [the content calculation](Response.md#31-sizes-and-changes-of-the-two-coefficients) cost at most $a^{-1+23000d}$ in relative scales or in $A_i,H B_i^*$ per corner. For perturbations of the site arrays on rescaling, (14) there and Cauchy apply on a change of the log scales by $a^{-100d}$, since all actual coefficient bounds have slack. For the cap the same applies on the interpolation disk. Thus all these changes together cost $o(\tau)$ even with $a^{.81}$ corners. The sides can only decrease. This establishes the claim with the original real $U_i$ held fixed.
