# A weighted bound uniform in the number of retained parts

We use [the coordinate weights](Proof.md#3-moments-without-a-factor-for-every-coordinate) and [Lemma 3](Coefficients.md#1-statement). Throughout this note use $w_0=w+\sum_{j\in I_0}v_j$ with $I_0$ fixed at $P_0$, until converting back to $w$ at the end. The symbols $\mathfrak p$ in bounds can denote different fixed powers of $\Lambda=\log a$.

## 1. Removal of symmetric factors

Let a selection of symmetric subsets include every one with $z_I\ge\exp(-1)$ at $P_0$ and contain only ones with $z_I\ge\exp(-3)$ there, apart from the empty subset which we also select when $c=0$. There are at most $\mathfrak p$ selected subsets by using the first $\lfloor X\rfloor$ scalar levels in the count equation for each such subset. Selection of entire orbits will be made **after** locating the real minimum of the corrected product. For now the estimates hold for any such selection.

As in [the preceding angle calculation](../cycle-roots/Angles.md#1-remove-the-lower-levels-on-selected-subsets), put
$$
  J_*=\min(R^{1/8},\log\Lambda),\qquad L_0=\lfloor XJ_*\rfloor,\qquad
       K(u)=\prod_{v=0}^{L_0}(1-u x^v)^{-1},
$$
and remove $\prod_{I\ {\rm selected}}K(z_I)$ from $P_{d_0}e^{A_{d_0}}$ to form $T_{d_0}$ for either cap $d_0$. Put $Z_{d_0}=T_{d_0}Q_{d_0}$. The full product $\mathcal F Q_F$ is independent of selection. We have $L_0=o(a)$, $\alpha L_0\to\infty$ and $\partial_w\log T_F(P_0)\ge N_T$ by definition of $N_T$ in [the real estimates](../cycle-roots/Proof.md#4-the-real-minimum).

On complex coordinate boxes of radius $3a^{-d}$ about $P_0$, the real branch of $\log T_{d_0}$ continues with modulus at most $a^{1+d}$. For the marked exponential use $L_\infty\min(1,p_++p_-)\lesssim a\mathfrak p$ by the real bounds and [the perturbation estimate](Proof.md#31-perturbations). For the unmarked factors use $J$ from (5) of the main proof. Choose a fixed log power $L_1$ so large that the total perturbed absolute first weight for $J>L_1$ is $o(1)$ by (5), since $W<\Lambda^{65}$ and the extra exponential tilt is $O(a^{-d})$. For $J\le L_1$ the log weight changes by $O((1+L_1)a^{-d})$, since an unmarked second exponent is at most $F+e$. The unremoved symmetric sites have a log gap at least a constant times $R^{-3}$ by the selection, the least later price or the level cutoff. For exterior sites the factor one plus the weight stays in the right half-plane. At $P_0$ there are $O(a)$ weights of size at least $1/2$ and the sum of the smaller ones is $O(a)$ by occupation, using the diagonal estimate for the old cap. Their logs therefore cost $O(a\mathfrak p)$ after displacement, as claimed. These bounds and Lemma 3 yield partial derivative bounds $a^{1+6d}$ through order three on boxes of radius $2a^{-d}$ for both logs. At unchanged shapes
$$
             |\log Z_{F+e}-\log Z_F|\le\mathcal E                             \tag{1}
$$
with the same cap estimate (10) in the real estimates, enlarging its absolute constant. Only the actual cap difference is used.

## 2. The angular inequality

For angles $\omega$ use principal representatives in these coordinates except for taking $-a\arg x$ in the second scalar direction. Write
$$
                   B(\omega)=\sum_j s_j^*|\omega_j|^2 .
$$
At any real point $P$ within $a^{-d}$ of $P_0$ in maximum norm, for $Y=T_{d_0}$ or $Z_{d_0}$ we claim
$$
          \log\frac{Y(P)}{|Y(P+\mathrm i\omega)|}
                        \ge a^{1-6d}\min(1,B(\omega)).                         \tag{2}
$$
We first show a bound with $5d$ for $T$. Each site of weight $u$ and phase $\phi$ contributes at least a fixed positive constant times $u(1-\cos\phi)$ to the loss $\mathscr L$, using $u/(1+u)^2$ instead of $u$ at exterior sites. Write $D(\phi)=|e^{\mathrm i\phi}-1|^2$.

We use that a scalar progression of length comparable to $X$ has mean squared chordal distance from one at least a constant times $\min(1,X^2|\arg x|^2)$, independently of initial phase. Indeed for angles above a sufficiently large constant over $X$ use the finite geometric sum. For smaller angles average squared differences of terms at spacings in a fixed sufficiently small subinterval of $(0,X)$ so the phase increments stay within $[-\pi,\pi]$. This recovers $\min(1,|\omega_s|^2)$ up to a log power since $a/X\le\mathfrak p$. Below one in scaled modulus the scalar phase may be removed from each tested term at cost $O(|\omega_s|^2)$ in squared distance since $v\le2a$.

### 2.1. Positive maximum

If $W>0$, use [the single-unit progressions](Proof.md#3-moments-without-a-factor-for-every-coordinate) for later axes. For toggled bits take instead $J_*+1\le\alpha v\le J_*+2$ to stay above the removed levels. Include also the base exterior progression at $I_0$ with $W\le\alpha v\le W+1$, and at $I_0$ take one mark of each available large sign separately with $0\le\alpha v\le1$. All unspecified exponents vanish. The families fit, are disjoint and have loss coefficients at each term bounded below respectively by constant multiples of
$$
                    s_j^*,\qquad e^{-J_*}s_j^*,\qquad 1,\qquad D_i/a .
$$
Here $D_i$ denotes the new large size in the first moment equations, so $D_i/a\ge a^{-d}$. The same lower bounds up to constants hold at $P$. The base recovers the scaled scalar and count angles at cost $O(\mathfrak p\mathscr L/X)$ in truncated squared distance. Removing these phases from all other progressions costs at most that bound times a log power **after weighting**, by the sum bound (4) of the main proof. Summing their remaining costs uses disjointness. This proves (2) for $T$ with slack.

### 2.2. Nonpositive maximum

If $W=0$, take the independent later geometric exponents $U_j$ of parameter $x_j$ and the independent bit-hit indicators $B_j$ of probabilities $1/(1+e^{|v_j|})$ at $P_0$. In each variable the probability of being positive is comparable to $s_j^*$. Let $J'$ be the sum of these random variables. Use configurations with $J'\le a^d$, with one extra unit on the third scalar axis, $\lfloor p_i\rfloor$ marks on the available large signs and $X\le v\le2X$. Also use a single additional mark of either available sign, one sign at a time. Every tested term fits the cap and all unmarked terms stay in $T$.

Within each family the choices are distinct. At each level each loss coefficient is at least $a^{-3d}$ times the joint probability of the chosen tuple at $P_0$. Indeed $(1-x)L_\infty\gtrsim1$ since $L_\infty\gtrsim a/\sqrt R$ and $X\lesssim a/\sqrt R$ in the [zero-maximum calculation](../middle-columns/Radii.md#3-sizes-and-comparison-of-the-caps). The extra scalar unit costs at most a log power by $\beta_3\le O(1+\log(1+\log R))$. Poisson modes lose at most log powers and the next probability has ratio at least $a^{-2d}$ to the mode. Exterior weights at $P_0$ are at most one. The real change in tested weights costs a bounded factor by $J'\le a^d$ and the use of $w_0$.

The phase from the random coordinates alone is
$$
          \Phi=\sum_{j\ {\rm later}} U_j\theta_j+
                         \sum_{j\ {\rm bits}} B_j\theta_j ,
           \qquad B_1=\sum_{j\ {\rm later\ or\ bit}} s_j^*|\theta_j|^2,
$$
where each $\theta_j$ is the corresponding angle up to sign, using the bit-hit direction. For an independent copy $\Phi'$,
$$
           \mathbb E D(\Phi-\Phi')=2(1-|\mathbb E e^{\mathrm i\Phi}|^2)
                         \gtrsim\min(1,B_1).                                  \tag{3}
$$
Indeed squared moduli multiply. The individual factors for a geometric exponent of parameter $u$ and a bit of probability $p$ are
$$
               (1+u D(\theta)/(1-u)^2)^{-1},
                        \qquad 1-p(1-p)D(\theta).
$$
They are bounded above by $\exp(-c s_j^*\theta_j^2)$ for an absolute positive $c$, using principal angles.

The same lower bound holds with restriction to $J',J''\le a^d$ on both copies. For clarity, by (5) of the main proof, $\Pr(J'>a^d)\le 2\exp(-a^d/\mathfrak p)$. With a smaller tilt, the tilted expectation of $J' U_j$ is at most $\mathfrak p s_j^*$ by the independent first and second moments, and likewise for $J' B_j$. Hence
$$
       \mathbb E\big[D(\Phi)\mathbf1_{J'>a^d}\big]
            \le\mathfrak p\exp(-a^d/\mathfrak p) B_1,\qquad
                 \mathbb E D(\Phi)\le\mathfrak p B_1 .
$$
Use $(\sum n_j\theta_j)^2\le(\sum n_j)\sum n_j\theta_j^2$ for nonnegative counts. Independence and the chord triangle inequality give the corresponding paired tail bound. Since $B_1\le\pi^2\mathfrak p$, this error is $o(\min(1,B_1))$, including a zero bound at zero.

Apply (3) at the same scalar exponent and mark modes in the two copies. Their common phase cancels. By the triangle inequality and averaging, $\min(1,B_1)\lesssim a^{3d}\mathscr L/X$. The scalar progression recovers the scaled angle as above, and subtraction at one extra mark recovers each mark angle. These estimates have at most log powers in addition to $a^{3d}\mathscr L/X$. It remains to recover $w_0$. If any truncated bound has already reached one the claim follows. Otherwise remove the random phase using $\mathbb E D(\Phi)\le\mathfrak p B_1$, the one extra third unit using $x_3\ge1/\mathfrak p$, the scaled scalar phase and the mark phases including their mode multiplicities, bounded by log powers. The remaining phase is that of $w_0$. This proves (2) for $T$ with $5d$ uniformly, without a factor for the number of coordinates.

### 2.3. The auxiliary factor

For $B(\omega)\ge a^{-20d}$ the global estimate of [Lemma 3](Coefficients.md#1-statement) is absorbed in the slack. Otherwise the full angle segment lies in the smaller domain of (1) there. Indeed on strong axes $|\omega_j|<a^{-9d}$, and
$$
           \sum_{\rm weak}s_j^*|\omega_j|
                     \le(\textstyle\sum_j s_j^*)^{1/2} B(\omega)^{1/2}.
$$
Use the real log at $P$. The first-order term is imaginary. The real Taylor cost for $\log Q$ is bounded by
$$
         O(a^{1-4800d})\left(B(\omega)+
                    (\textstyle\sum_i s_i^*|\omega_i|)^2\right)
                          \lesssim a^{1-4800d}\mathfrak p B(\omega)
$$
by (3) of that lemma. This proves (2) for $Z$ as well. Taking quadratic limits gives the weighted Hessian lower bounds.

## 3. Locating the common point before selecting orbits

On the real domain within the box $\|P-P_0\|_\infty\le a^{-300d}$ minimize $\log(\mathcal F Q_F)$ for the new endpoint, with $\mathcal F$ as in [the preceding product (7)](../cycle-roots/Proof.md#4-the-real-minimum). There is a minimum since all scalar prices stay positive, and symmetric poles give divergence at their boundaries. Its Hessian throughout the box in the domain has lower bound $a^{1-6d}\operatorname{diag}(s_j^*)$ by (2) and convexity of the removed logs. The gradient at $P_0$ is that of $\log Q_F$ alone. Thus if $u$ is the displacement to a minimizing point, then
$$
  \tfrac12 a^{1-6d}\sum_j s_j^*u_j^2
       \le a^{1-4800d}\sum_j s_j^*|u_j|,\qquad
              \sum_j s_j^*|u_j|\le a^{-4700d}.                               \tag{4}
$$
The second estimate follows by Cauchy–Schwarz and (4) of the main proof. In particular no strong axis can reach a face.

For a weak face $i$ and any other coordinate $j$, the unperturbed log Hessian entry has bound $a^{1+4d}s_i^*s_j^*$. Indeed a hit on $i$ implies unmarked weight at most $2s_i^*$ locally, by the maximum estimate in [the center calculation](Coefficients.md#3-normalization-inverse-moments-and-corner-changes). Its log curvature as a function of log weight is bounded by twice its first weight. This includes any removed levels. Marked terms already use first weights. Sum over the unrestricted product. The first moment on axis $i$ costs $O(e^{-W}s_i^*)$ against mass $O(a e^W)$. Independence supplies another $O(\mathfrak p s_j^*)$ for the other axis, including the scaled second exponent, marks, or the constant for the count. Thus the claimed bound holds.

Integrate the unperturbed Hessian on the segment from $P_0$ in computing the outward derivative at this face. Its diagonal supplies at least $a^{1-6d}s_i^*a^{-300d}$ by (2) for $T$ and the removed convex logs. The other contributions together cost at most $a^{1+4d}s_i^*a^{-4700d}$ by (4). Adding the auxiliary derivative costs at most $a^{1-4800d}s_i^*$. The outward derivative is positive, impossible at a minimum. Thus the minimum $P_*$ is interior and satisfies all moment equations. Write $H_*=(\mathcal F Q_F)(P_*)$.

For any admissible selection, $\partial_w\log Z_F\ge (1-o(1))N_T$ at $P_*$ and within Euclidean distance $a^{-2/5}$ in original coordinates. To justify this without multiplying the error at $P_0$ by the rank, note that $\partial_w=\partial_{w_0}$ and the log of $T_F$ has bound $a^{1+d}$ on a full coordinate box by Section 1. Cauchy along any vector of maximum norm one, followed by one count derivative, costs at most $a^{1+4d}$ on the smaller boxes. The displacement in changed coordinates has maximum norm at most $a^{-300d}+3Na^{-2/5}$. Use also (3) of Lemma 3 and $N_T\gtrsim a/R$.

## 4. Ordering, grouping and the original angles

We first order all the column radii and all later scalar radii at $P_*$. As in [the interchange proof](../cycle-roots/Angles.md#4-ordering-and-conversion-of-coordinates), interchange two original log radii in one list. Before the linear targets the full product is invariant. Its part without $Q_F$ is log convex on the entire segment and the real domain is invariant and convex. In changed coordinates the unit interchange direction $v$ has two components of modulus $1/\sqrt2$ and possibly one component of the same modulus in $w_0$.

If the midpoint lies within maximum distance $a^{-d}/2$ of $P_0$ in the changed coordinates, use strict convexity from (2) along that half segment and symmetry at the midpoint. Otherwise on the first $a^{-d}/8$ of the segment the unperturbed curvature is at least $a^{1-6d}\sum_j s_j^*v_j^2$. Thus the initial unperturbed derivative toward the midpoint is negative by at least $a^{1-7d}\sum_j s_j^*v_j^2/8$. The correction derivative is at most $a^{1-4800d}\sum_j s_j^*|v_j|$, negligible since the nonzero entries have fixed magnitude. This proves the derivative order. Stationarity with the ordered targets proves the coordinate orders. In particular this argument permits weak columns of opposite signs when ordering the full list.

Now form the column groups at $P_*$ by joining consecutive gaps below $N^{-4}$. Select all within-group orbits of symmetric subsets meeting $z_I\ge\exp(-1)$ at $P_0$, and also the empty subset if $c=0$. We verify admissibility for Section 1. The maximum and all bit-hit directions below refer to $P_0$. For a selected starting subset every hit satisfies $|v_j|\le W+1$. Within one group the logs at $P_0$ differ by at most $mN^{-4}+2a^{-300d}$. If the preferred bits vary within the group, all its logs at $P_0$ are near zero. Otherwise any change of membership implies the group had at least one hit. In either case all changed indices have $|v_j|\le W+2$. There are only $\mathfrak p$ such indices by (4) of the main proof. Pairing the changed indices within their groups therefore changes $\log z_I$ by at most $\mathfrak p(mN^{-4}+2a^{-300d})=o(1)$ at $P_0$. This proves admissibility. The special empty subset is a singleton orbit.

The preceding interchange argument now applies to $\log Z_F$ within these groups and among all later scalar letters at $P_*$ and within distance $a^{-2/5}$ in original coordinates. Only the unremoved constraints are used here. The removed levels are invariant under these within-group interchanges. The derivative order holds, and original within-list target gaps at least one at a stationary point imply log gaps at least $a^{-1-12d}$ for large $a$. Indeed for a near midpoint the same directional Cauchy bound of Section 3 with the interchange vector bounds the directional second derivative by $a^{1+6d}$ up to a constant. At a far midpoint use the length directly. Between column groups the log gaps remain at least $N^{-4}/2$ in that neighborhood.

The change of coordinates and its inverse have norms at most $3N$ and preserve the angle lattice and volume. Principal distances obey the same inequalities. It follows from (2) and $s_j^*\ge a^{-2\sigma}$ that, in original coordinates within Euclidean distance $a^{-10\sigma}$ of $P_*$ in real parts,
$$
 \begin{gathered}
 \frac{|Z_{d_0}(P+\mathrm i\omega)|}{Z_{d_0}(P)}
              \le\exp(-a^{1-8\sigma}\min(1,\|\omega\|^2)),\qquad
                    (\log Z_{d_0})''(P)\ge a^{1-8\sigma}I.                    \tag{5}
 \end{gathered}
$$
Derivatives of the log through order three on complex balls of this size have operator norms at most $a^{1+9\sigma}$. Indeed a Euclidean unit vector has changed maximum norm at most $3N$, so apply directional Cauchy estimates on the boxes of Section 1, paying at most $(3N)^3$ for the change. All these bounds apply for both caps and for the new and old shapes.
