# The comparison of integrals with both kinds of long parts

We use [the main reduction](Proof.md), [the real estimates](Radii.md) and [the auxiliary factors](Marks.md). Letters with arbitrary phases have the indicated moduli unless a displacement is specified. The proof follows [the scalar cutoff argument](../unrestricted-interval/Thermal.md#3-keeping-the-upper-scalar-levels). Here the cutoff has to work even at slowly growing $R$, and the angle estimate has to include the moment variables for both large diagrams.

## 1. Keeping the upper scalar levels

At $P_0$ group consecutive column coordinates across gaps in $v_j$ smaller than
$\omega_0=1/((m+1)^3\Lambda^2)$. Under permutations within each group, select all orbits of symmetric subsets meeting $z_I\ge\exp(-1)$ and also the empty subset if $c=0$. Apart from that singleton the selected subsets have $z_I\ge\exp(-2)$ since the variation within an orbit is at most $m^2\omega_0$. On each, the first $\lfloor X\rfloor$ scalar levels have unmarked occupation bounded below by a positive constant. Consequently the total number of selected subsets is $O(1+a/X)=\Lambda^{O(1)}$ by (7) in the real estimates.

Put
$$
       J_*=\min(R^{1/8},\log\Lambda),\qquad L_0=\lfloor X J_*\rfloor,\qquad
                   K(u)=\prod_{v=0}^{L_0}(1-u x^v)^{-1}.
$$
We have $L_0=o(a)$, $\alpha L_0\sim J_*\to\infty$. Use exactly the same levels at both endpoints. For $d_0=F,F+e$ define
$$
        T_{d_0}=\frac{P_{d_0} e^{A_{d_0}}}{\prod_{I\ {\rm selected}} K(z_I)},
                    \qquad Z_{d_0}=T_{d_0} Q_{d_0}.
$$
The quotient in $T$ means removal of the actual factors. The entire marked exponential stays in $T$. The shapes in $Q$ can be those of either endpoint. At $P_0$,
$\partial_w\log T_F\ge N_T$ by the definition of $N_T$ in [the count bound](Radii.md#3-sizes-and-comparison-of-the-caps).

### 1.1. Upper bounds

On complex log balls of radius $3a^{-d}$, the real branch of $\log T_{d_0}$ continues with modulus at most $a^{1+d}$. For the exponential use $L_\infty\min(1,\rho)\lesssim a(1+W)R^4$ up to a constant by (7) and the perturbation estimate there. For the unmarked products let $E$ be the energy $\sum_{i\ge3}\beta_i u_i$ at $P_0$. At $E\le4(W+\Lambda+t)$ the later degree is $O((W+\Lambda+t)R^3)$ and all monomial log changes are $O((1+m+(W+\Lambda+t)R^3)a^{-d})$. The remaining symmetric sites have real log gap from zero at least a constant times $R^{-3}$ by selection, the positive later price or the cutoff. Exterior factors of weight at least $1/2$ stay in the right half plane after adding one. There are $O(a)$ such sites and likewise $O(a)$ symmetric sites of weight at least $1/2$, by real occupations. The smaller weights sum to $O(a)$ by the same comparison. For the old cap include (10) of the real estimates. These logs in total cost $O(a(1+W+\Lambda))$.

For $E>4(W+\Lambda+t)$ use $0.49E$ to bound the tail and half the original later prices to sum. Since $(1-e^{-\beta/2})^{-1}\le2(1-e^{-\beta})^{-1}$ and the cutoff includes $4t$, the sum of perturbed moduli here is
$$
                    O(2^t a e^W\exp(-1.96(W+\Lambda+t)))=o(1).
$$
This proves the asserted log bound. Including [the bounds (3)](Marks.md#2-uniform-estimates) on $Q$ gives derivatives of orders one through three of $\log Z_{d_0}$ of norm at most $a^{1+8d}$ on balls of radius $2a^{-d}$ by Cauchy. At the same shapes,
$$
           |\log Z_{F+e}-\log Z_F|\le
                  \mathcal E=C e(1+W)R e^W\exp(-\alpha'(F-m))                  \tag{1}
$$
by (10) of the real estimates and (3) for the auxiliary log. We will use both conclusions of (11) in the real estimates.

### 1.2. Angles

Scale the principal angle of $x$ by $-a$ and negate those of the later scalar letters. Let $\omega$ be the resulting angle vector including the unscaled count, column and large mark angles. At real points $P$ within $a^{-d}$ of $P_0$ we claim
$$
    \frac{|Z_{d_0}(P+\mathrm i\omega)|}{Z_{d_0}(P)}
        \le\exp(-a^{1-10d}\min(1,\|\omega\|^2)),\qquad
          (\log Z_{d_0})''(P)\ge a^{1-10d}I .                                \tag{2}
$$
We prove the loss for $T$ first with $9d$ in place of $10d$. Write $\mathscr L$ for the total log loss. A site of weight $r'$ and phase $\phi$ contributes at least a constant times $r'(1-\cos\phi)$ for a symmetric site and exactly this quantity with constant one for a term of $A_{d_0}$. For an exterior site the lower bound uses $r'/(1+r')^2$, by squaring the modulus of the two-term factor.

**Large maximum.** Suppose $W>4\log N$. At $P_0$ choose the following scalar progressions of length comparable to $X$, using scalar exponent $v$. Except where specified the later tuple and marks vanish.

* On $I_0$ take $W\le\alpha v\le W+1$.
* On $I_0$ use one later unit on axis $i$ and $u\le\alpha v\le u+1$ for $u=\max(0,W-\beta_i)$.
* Toggle bit $j$ of $I_0$ and use $J_*+1\le\alpha v\le J_*+2$. These symmetric levels were retained in $T$.
* On $I_0$ take exactly one mark of a specified large sign and $0\le\alpha v\le1$.

They fit since $(1+W+J_*)X=o(a)$. The weights in the first three families are bounded above and at least a constant times $1$, $\min(1,e^{W-\beta_i})$ and $e^{-J_*} e^{W-|v_j|}$ respectively. For the last family the lower bound is a constant times $e^W p_i\gtrsim D_i/a$. All loss coefficients are at least $a^{-2d}$ also after the stated real displacements. Thus in each family the mean squared chordal distance from one is at most $E_0=C a^{2d}\mathscr L/X$.

On any progression the elementary geometric sum bound gives $\min(1,X^2|\arg x|^2)\lesssim E_0$. For $X|\arg x|\le 8$ use squared differences at spacings between $1/16$ and $1/8$ of the progression length, adjusting the constants for integer endpoints. For larger angles use the finite geometric sum. This recovers the scaled angle truncated at one at cost $O((a/X)^2 E_0)$. If the scaled angle has modulus below one, subtract the phase of each scalar exponent, at cost of the same order. The first family then recovers the phase of $z_{I_0}$ and the others, by subtraction, every later, bit and mark angle. Recover $z$ by subtracting at most $m$ bit angles. The squared error for the full vector costs at most $O((m+t+3)^4(a/X)^2 E_0)$ using principal representatives. This gives the required bound.

**Smaller maximum.** Suppose $W\le4\log N$. At $P_0$ choose a subset $I$ with probability $z_I/A$ and independently a later tuple $u$ with probability $x^u/Y$ on the later axes, conditioned on $|u|\le a^d$. The conditioning event has probability $1-o(1)$ by (7) in the real calculation. For each large sign take mark count $\lfloor p_i\rfloor$. Use $X\le v\le 2X$ and later tuple $u+e_3$. Also use variants adding one later unit on any specified axis, toggling a specified bit, or adding one mark of either available sign. Apply one change at a time. Every site fits the cap. All unmarked sites tested have a later exponent and so remain in $T$.

Within each family the tuples $(I,u,v)$ give distinct terms. Their loss coefficients are at least $a^{-3d}$ times the joint probability of $(I,u)$ at the original point, also when the bit is toggled. Indeed $A Y e^\rho\gtrsim L_\infty/X\gtrsim1$ and $x_3\gtrsim e^{-W}/M$ by the real bounds. Each Poisson mode has probability at least a constant times $(1+p_i)^{-1/2}$ by Stirling. The next mass has ratio $p_i/(\lfloor p_i\rfloor+1)\ge a^{-2d}$. An additional scalar unit or bit toggle costs a factor at worst $\exp(-W-2\eta\Lambda)$ up to a constant. An unmarked exterior site loses at worst a further factor $O((1+e^W)^2)$ in the denominator. Here $e^W\le N^4$ and the displacement changes tested weights by bounded factors.

Use $E_0=C a^{3d}\mathscr L/X$ for the same mean squared distance bound, now averaging also over $(I,u)$. Overlap between different families poses no problem since we use each bound separately. Subtract paired phases at the same $(I,u,v)$ to recover each later, bit and mark angle with square $O(E_0)$, including toggles of either sign. Recover the scaled scalar angle as before. Below one in scaled modulus the base family then gives
$$
  |\arg z|^2\lesssim
       ((a/X)^2+(1+m+a^d+\rho)^2)E_0 .
$$
Summing the individual bounds proves the claimed loss for $T$, since $a/X$ is at most a fixed power of $\Lambda$ and $m+t\le2N$.

In both regimes take the real Taylor estimate for $\log Q$ at $\|\omega\|\le a^{-d}/2$. Its linear contribution is imaginary and the Hessian cost at most $a^{1-4900d}$ in norm. At larger angles use the global bound in [the auxiliary calculation](Marks.md#2-uniform-estimates). Both costs are negligible compared to the losses for $T$. The quadratic limit also gives the Hessian bound, proving (2).

## 2. A common point for the two coefficients

Within $a^{-100d}$ of $P_0$ take the minimum $P_*$ of $\log(\mathcal F Q_F)$ on the real domain, using the new shapes, and denote the value **before** taking logs by $H_*$. The unperturbed gradient vanishes at $P_0$. The selected logs are convex and divergent on their pole boundaries. The remaining log has the lower Hessian in (2). On the sphere, the additional linear cost is at most $a^{1-4900d}a^{-100d}$ and the quadratic gain at least $\tfrac12 a^{1-10d}a^{-200d}$. Thus there is an interior minimum. Within $a^{-2/5}$ of $P_*$,
$$
                   \partial_w\log Z_F\ge (1-o(1))N_T                           \tag{3}
$$
by Section 1.1 and $N_T\gtrsim a/R$. The variation of the unmarked and first-power derivative from $P_0$ is $O(a^{1+8d-100d})$ and the additional derivative at most $a^{1-4900d}$.

We record an order argument. At $P_*$ the later scalar prices increase and the column log radii decrease, weakly. The same orders apply to derivatives of $\log Z_F$ in **log radii** within each column group and among all later scalar letters when the corresponding radii decrease. To see this, omit the linear targets and transpose a pair in the same list. Use the full product or $Z_F$, in the latter case only within a column group or within the later scalar list. The logs without $Q_F$ are symmetric and convex on the entire segment to the transposed point, since the symmetric constraints in log coordinates are convex and invariant. If the midpoint is within $a^{-d}/2$ of $P_0$, use (2) and symmetry at the midpoint, with the derivative of the full log there equal to zero in this direction. Otherwise integrate the lower Hessian without $Q_F$ on the first $a^{-d}/4$ of this segment. The derivative towards the midpoint is initially negative with magnitude at least $\tfrac14 a^{1-11d}$. The perturbation cannot reverse that sign. This orders the derivatives. Applying the stationary equations gives the stated coordinate orders, with different column groups separated by at least $\omega_0/2$. The argument also works for nearby stationary points with changed linear targets. For two unequal targets with integer gap at least one in a list using $Z_F$, the log gap there is at least $a^{-1-10d}$ by the upper Hessian bound if the midpoint is near, and directly otherwise.

### 2.1. Removing the crossing poles before moving separate summands

Split the later scalar letters into groups by joining consecutive gaps smaller than $N^{-4}$ at $P_0$, keeping $1,x$ separate. For each column group and scalar group pair fix a representative. If $u=y_j/v$ has modulus at most one at that representative at $P_0$, keep $u'=u$. Otherwise write $(1+u)^{-1}=u^{-1}(1+u^{-1})^{-1}$ and use $u'=u^{-1}$. Thus $|u'|\le2$ on nearby tori since the within-pair log variation is $o(1)$. Keep all monomial prefactors. Replace the remaining reciprocals by
$$
    \frac1{1+L_1}\sum_{l=0}^{\lceil a^{300d}\rceil}
            \left(\frac{L_1-u'}{1+L_1}\right)^l,\qquad L_1=a^{100d}.
$$
The product $C_{\rm app}$ is a Laurent polynomial with the required symmetries. By the geometric remainder, its relative error against $C(y)$ on complex neighborhoods of radius $a^{-40d}$ is at most $\exp(-a^{190d})$, since $\Re u'\ge0$ there. On the whole tori its log modulus is bounded above by $a^{310d}$.

Divide both multiplicities by the new $C_\nu$ of [the exact identity](Marks.md#1-exact-identity). The replacement in either now costs at most
$$
                           H_*\exp(-a^{180d}).                               \tag{4}
$$
Indeed first displace the column log radii down by at most $a^{-5}$ to avoid every scalar radius by at least $a^{-7}$ in logarithms. There are at most $t$ excluded intervals per coordinate. Use the full residue cancellation in that identity. This costs a bounded factor at the real point by the derivative bounds, the linear targets and monotonicity of the selected factors. At the old endpoint without roots or alternants the real ratio to the new product is bounded. For $c=0$ use $z<1$ by the empty symmetric site, together with (1). For $c>0$ the factor $|z|\le2e^W$ is absorbed by the last inequality of [Marks (3)](Marks.md#2-uniform-estimates). The original reciprocals, Weyl products and staircases cost at most $\exp(N^6)$ on the displaced tori by the log gaps and (7) of the real estimates. Use the relative approximation at angle norm at most $a^{-40d}$ and (2) separately at each endpoint beyond, saving at least $a^{1-90d}$ in log modulus there. Absolute values of the selected factors are bounded by their real values. This proves (4). The integrals with Laurent polynomial crossings can be moved back. If a scalar radius equality is encountered in using the homogeneous residue calculation, take generic scalars first and pass to the limit on the displaced circles.

## 3. Lists of characters

For the column groups use the concatenated descending staircases $\partial$, the product $V_y$ of their polynomial Vandermondes and the remaining column factors $C_{\rm ext}=\prod(1-y_j/y_i)$ across distinct groups in order $i<j$. Use $\mathcal V$ for the descending Vandermonde on $x_3,\ldots,x_t$, and put $\Delta_0=(1-x)\prod_{i\ge3}(1-x_i)(1-x_i/x)$. The staircase on the later scalar letters was included in $M'$.

For each selected orbit $J$ of size $k_J$ put $\mathcal Y_J=(\prod_{j\in I}y_j:I\in J)$ and $A_0=(1,x,\ldots,x^{L_0})$. The Cauchy identity gives
$$
           \prod_{I\in J}K(z_I)=\sum_{\ell(\pi_J)\le k_J}
                  z^{|\pi_J|}s_{\pi_J}(\mathcal Y_J)s_{\pi_J}(A_0).
$$
Each alphabet $\mathcal Y_J$ is the weight list of a tensor product of exterior powers, one per column group. Use [the group extraction](../power-interval/Interval.md#52-extraction-by-groups). A list $\mathcal L$ consists of the shapes $\pi_J$ with $l=\sum|\pi_J|\le n$, a groupwise dominant type $\sigma_0$ occurring in the product of the selected column characters, and a groupwise dominant integral weight $\kappa$ with tensor multiplicity $c^h_{\sigma_0,\kappa}>0$. Allow rational characters by determinant shifts. The list weight is the product of the restriction and tensor multiplicities. Indeed after fixing the count and large degrees, the remaining Laurent polynomial, apart from the within-group Weyl factors, is symmetric in each column group. Its own character expansion may have signs.

With $G_0=\prod_J s_{\pi_J}(A_0)$ the new integral before the positive list weight has product
$$
       H_{\mathcal L}=x^{-M'}z^{-(n-l)}y^{-\kappa-\partial}
                              p^{-D_{\mathcal B}}G_0 Z_F                      \tag{5}
$$
times $\Delta_0 C_{\rm app} C_{\rm ext} V_y\mathcal V$. The total weight of the lists is at most $\exp(N^5)$ and
$H_{\mathcal L}(P_*)\le H_*\exp(N^5)$. Indeed $h-\kappa$ is a weight of $\sigma_0$ by [the highest-vector argument](../growing-interval/Interval.md#52-schur-expansions-of-increasing-rank), so $y^{h-\kappa}$ is bounded by the selected character product and one can use Cauchy at $P_*$. The staircase costs $O(N^3)$ in logarithm. The indexing entries are polynomially bounded in $a$, $\sum k_J$ is polylogarithmic and Weyl dimensions at these ranks cost $O((m^2+\sum k_J^2)\Lambda)$ in logarithm.

### 3.1. Pairing and localization

For $c>0$ take the same old list at count $n-1$, giving an extra $z$ in (5), with zero contribution if $l=n$. For $c=0$ the selected empty subset has a single row of size $r_0$ with trivial column character. Pair by decreasing this row by one, with zero old contribution at $r_0=0$. This accounts for every old list with its weight unchanged. In the latter case the ratio of old to new principal products is
$$
     R_0=\frac{1-x^{r_0}}{1-x^{r_0+L_0}},\qquad
         1-R_0=x^{r_0}\frac{1-x^{L_0}}{1-x^{r_0+L_0}}.                         \tag{6}
$$
This follows from the Gaussian binomial formula with fixed cutoff, also at $r_0=0$. The multiplier $\mathcal W$ in the difference against (5) is one minus the old to new ratio. For $c=0$ that ratio is $R_0 Z_{F+e}/Z_F$. For $c>0$ use the ratio of $Z$ at unchanged shapes times $z$ and the last quotient of Marks (3) at the old cap. Read the integrals separately wherever a denominator of this description vanishes.

Call a list close when $\|\nabla\log H_{\mathcal L}(P_*)\|\le a^{11/20}$. On the real ball of radius $a^{-d}/2$ about $P_*$ the log Hessian lies between $a^{1-10d}I$ and $a^{1+9d}I$, with the upper bound also applying to complex second and third derivatives there. For $G_0$ use log convexity by tableaux and the hook-content formula. There is an initial power of exponent at most $n\max_J k_J$ (zero for an empty list) and at most $2n$ factors $1-x^j$ or their reciprocals for $1\le j\le3a$, each with bounded first three log derivatives in $s$ since $\Re s\to\infty$. All shapes fit because $L_0\gg\sum k_J$ if there are any.

Move each nonclose list a distance $a^{-23/50}$ against the log gradient. The log saving is at least $a^{9/100}-a^{8/100+9d}$. The remaining symmetric sites stay away from poles by Section 1.1. At the real point the old to new ratios are bounded by (1), (6) and Marks (3), even without closeness. Bound the two integrals individually by tableau positivity and (2). To avoid paying the global polynomial cost near the center, use the local approximation there and (2) beyond $a^{-40d}$. The sum of nonclose differences in absolute value is at most $H_*\exp(-a^{7/100})$.

A close list has a stationary point $P$ within $3a^{-9/20+10d}$ of $P_*$ by the lower Hessian bound and the gradient test on that sphere. The shifted targets are strictly ordered within each column group and on the later scalar list, so the log gaps there are at least $a^{-1-10d}$ by Section 2. At $P$, (3) gives $n-l\ge(1-o(1))N_T$. Thus when $c=0$,
$$
                    F-r_0\ge N_T/2
$$
since $n-a=o(a/R)$ and $F=f\ge a$. By (1), [the strengthened diagonal estimate (11)](Radii.md#31-perturbations-and-diagonals) and (6), throughout the complex ball of radius $a^{-40d}$ about $P$,
$$
         \mathcal W=1+o(1)\quad(c>0),\qquad
         \mathcal W=x^{r_0}(1+o(1))\quad(c=0).                               \tag{7}
$$
For the second relation the cap error is $o(|x|^{r_0})$ and $|x|^{L_0}=o(1)$. The first relation uses the factor $e^{-W}$ per deleted box even when $c=1$. In particular $\mathcal W(P)>0$.

## 4. Relative precision when lengths coincide

For a close list put
$$
   b_0=t+m+|\mathcal B|,\quad
   V=V_y\mathcal V,\quad B_0=\Delta_0 C_{\rm app} C_{\rm ext}\mathcal W,\quad
           L=\log H_{\mathcal L},\quad \mathcal H=L'' .
$$
We claim the difference of the paired integrals before the positive weight is
$$
      (1+o(1))\frac{H_{\mathcal L}(P) B_0(P)V(P)}
                       {a(2\pi)^{b_0/2}\sqrt{\det\mathcal H(P)}}.               \tag{8}
$$
All factors on the right are positive. The logarithm of the factor after $H_{\mathcal L}(P)$ is bounded in absolute value by $N^7$ for large $a$. Indeed every individual log radius in $B_0,V$ costs $O(W+\Lambda)$, a difference costs this plus $O(\Lambda)$ by the log gaps, and $\alpha r_0=O((1+W)R)$ in (7). Also $1-x\asymp\alpha$ and $\beta_3\gtrsim R^{-3}\gg\alpha$. Use the eigenvalue bounds for the determinant. Outside the cube $\|\omega\|_\infty\le a^{-2/5}$ the two products separately have log loss at least $a^{1/5-10d}$ by (2) up to bounded real ratios and the global polynomial, Weyl and staircase costs. Thus that region is negligible.

We spell out [the alternating integral argument](../power-interval/Interval.md#6-the-local-integral-and-its-sign) to check the larger dimension and the moving mark exponents. For complex $P'$ within $2a^{-50d}$ of $P$ form
$$
 \begin{aligned}
    \mathcal D(P')={}&\frac{\sqrt{\det\mathcal H(P')}}{(2\pi)^{b_0/2}}
            \int_{\|\omega\|_\infty\le a^{-2/5}}
            \exp\{L(P'+\mathrm i\omega)-L(P')-
                                  \mathrm i\nabla L(P')\cdot\omega\}\\
         &\hspace{16mm}\cdot
             \frac{B_0(P'+\mathrm i\omega)}{B_0(P')}
                        V(P'+\mathrm i\omega)\,d\omega .
 \end{aligned}                                                               \tag{9}
$$
The linear targets, including $-D_i\log p_i$, disappear in this centered expression. The Hessian differs from the real one by at most $O(a^{-31d})$ in relative operator norm by the third derivative bound divided by the lower Hessian bound. Continue the square root from the real value. The relative first derivatives of $B_0$ cost at most $a^{45d}$ by (7) and Cauchy after dividing out the displayed power, the intergroup gaps, and the local relative approximation of the reciprocal factors. The true reciprocal factors each have bounded log derivatives here. For $\Delta_0$ use the gaps just given with the scaled coordinate $s$. Thus the quotient in (9) apart from $V$ and the exponential is $1+o(1)$ uniformly on the cube.

At any equality hyperplane of two log coordinates belonging to the same Vandermonde, (9) vanishes by interchanging those two angles. Any such scalar equality in this ball can only involve a single scalar group from Section 2.1, so the polynomial replacement preserves the symmetry. On the column side use the selected orbits and the within-group symmetry. Centering removes all nonsymmetric linear terms and the determinant is invariant. It follows by division by linear differences that $\mathcal D/V$ extends holomorphically, including intersections. The exponential differences divided by the linear ones have no additional zeros on this ball.

In each list join adjacent real coordinates with gaps below $\tau_0=a^{-60d}$. For each resulting cluster of span $[l,u]$ assign its coordinates successive rectangles
$$
              [l-jr_*,u+jr_*]+\mathrm i[-jr_*,jr_*],
                        \quad r_*=\tau_0/(10(b_0+1)),\quad j=1,2,\ldots .
$$
Fix all nonalternating coordinates. These products remain in the ball by $b_0\le 3N$ and $\theta\le10^{-22}d$. On the product of boundaries the same-list log separations are at least $r_*$. Dividing each exponential difference by the larger modulus gives a lower bound by a constant times $r_*$. Therefore on those boundaries the relative change of $V$ across the cube is $O(a^{-2/5+60d}N^4)=o(1)$.

The cubic error in the exponent is $O(a^{-1/5+9d}N^{3/2})=o(1)$. The normalized absolute Gaussian integral is bounded by
$$
           \left(\frac{|\det\mathcal H(P')|}{\det\Re\mathcal H(P')}\right)^{1/2}
             \le\exp(O(b_0a^{-31d}))=1+o(1).
$$
The omitted tail costs $O(2^{b_0/2}\exp(-c_1 a^{1/5-10d}))$ for an absolute $c_1>0$. Thus the complex Gaussian integral, normalized to one by continuation, gives $\mathcal D/V=1+o(1)$ on the product boundary and hence at $P$ by successive maximum modulus estimates for the quotient minus one. Since $\nabla L(P)=0$, undoing the normalization in (9) with Jacobian $1/a$ proves (8).

## 5. One contribution dominates the discarded errors

Use the rounding argument of [the scalar cutoff proof](../unrestricted-interval/Thermal.md#44-one-close-list-of-sufficient-size). We give the checks for the present cutoff. At $P_*$ the selected counts have distributions
$$
                     \Pr_I(b)=z_I^b h_b(A_0)/K(z_I).
$$
Their means are $O(a)$ by the count equation and (3), hence $(1-z_I)^{-1}=O(a)$. By [the one-variable estimate (26)](../growing-interval/Interval.md#71-ground-counts) the nearest integer has probability at least $a^{-C_1}$ and at that fixed integer the log derivative of the probability in $s$ costs $O((1+\Lambda)/s)$. This uses $\alpha L_0\to\infty$, valid also at $P_*$. Choose the same rounding convention for ties.

Within each orbit order the subsets by decreasing $y_I=\prod_{j\in I}y_j$ with ties in increasing lexicographic order. The rounded counts are weakly decreasing since each mean increases in $z_I$. They give a shape $\pi_J$. The ordered exterior tensor basis has flag preserved by upper triangular matrices in the column groups, since changing an index to a smaller one cannot lower $y_I$ and moves earlier on ties. Consequently the sums $\sigma_{0,j}$ of rounded counts on subsets containing $j$ give an occurring highest weight. Sort $h-\sigma_0$ decreasingly within each group to obtain an allowed $\kappa$ by [the PRV argument with determinant shifts](../power-interval/Interval.md#7-one-list-and-the-conclusion). The unsorted list differs from the ordered column derivatives of $\log Z_F$ at $P_*$ by at most $\sum k_J$ in each coordinate. Sorting therefore moves each entry by at most $2\sum k_J$. The count deficit $n-l$ is positive by (3) and the same rounding bound.

For $G_0$ compare with the individual rows as in [the specialization estimate (27)](../growing-interval/Interval.md#72-the-two-kinds-of-character). The initial power costs $O(\alpha n(1+\max k_J))$ in log value. Shifting numerator intervals by at most $k_J$ per row leaves at most $O(\sum k_J^2)$ high endpoint factors with indices at least $L_0-\max k_J$, bounded away from zero since $\alpha\max k_J=o(1)$ and $\alpha L_0\to\infty$. The pair factors cost $O(\Lambda)$ each. The same cancellations give a derivative error in $s$ of $O((n/a)(1+\max k_J)+\sum k_J^2)$. Empty maxima here are zero. The later scalar and **all mark derivatives** agree with those before the expansion, since the removed factors depend only on $x,z,y$. Thus, using the staircase costs and the bound on each $|\log y_j|$,
$$
              \|\nabla L(P_*)\|\le N^4,\qquad
                  H_{\mathcal L}(P_*)\ge H_*\exp(-N^5).
$$
These estimates also hold for empty selection. This list is close and the log cost of moving to $P$ is $o(1)$ by the lower Hessian bound. Its positive contribution in (8) is at least $H_*\exp(-N^8)$. This dominates (4) and the nonclose errors, while all other close contributions have the same sign. Restoring $C_\nu>0$ gives a strict increase. This contradicts the step chosen in [the main proof](Proof.md#2-sizes-and-a-step). $\square$
