# Angles with different first moments

We prove the estimates used in [the integral comparison](Sign.md). Use [the real calculations (7)–(10)](Proof.md#4-the-real-minimum) and [the strong and weak axes](Marks.md#2-estimates-to-be-proved). First use $w_0$ as count coordinate, with $I_0$ fixed from $P_0$. Taking principal representatives of angles is understood in the indicated coordinates. In either system the scalar angle is $-a\arg x$ and later scalar angles are $-\arg x_i$.

## 1. Remove the lower levels on selected subsets

Use the selection of [the two-diagram sign argument](../middle-columns/Sign.md#1-keeping-the-upper-scalar-levels). Group consecutive column logs at $P_0$ across gaps less than $\omega_0=1/((m+1)^3\Lambda^2)$. Select the within-group orbits of symmetric subsets meeting $z_I\ge\exp(-1)$ and also the empty subset at $c=0$. Except for this possible extra subset the selected weights are at least $\exp(-2)$ since $m^2\omega_0=o(1)$. There are $O(1+a/X)=\Lambda^{O(1)}$ selected subsets by the unmarked occupation on the first $\lfloor X\rfloor$ levels. Define
$$
 \begin{gathered}
   J_*=\min(R^{1/8},\log\Lambda),\qquad L_0=\lfloor X J_*\rfloor,\qquad
                 K(u)=\prod_{v=0}^{L_0}(1-u x^v)^{-1},\\
   T_{d_0}=P_{d_0}e^{A_{d_0}}/\prod_{I\ {\rm selected}}K(z_I),\qquad
               Z_{d_0}=T_{d_0} Q_{d_0},\qquad d_0=F,F+e .
 \end{gathered}
$$
Here $L_0=o(a)$, $\alpha L_0\sim J_*\to\infty$. Use the same selection and levels at the two caps. The factors in the denominator are removed before taking estimates. At $P_0$ we have $\partial_w\log T_F\ge N_T$.

On complex coordinate boxes of radius $3a^{-d}$ about $P_0$, $\log T_{d_0}$ has modulus at most $a^{1+d}$. The proof in [the earlier upper bounds](../middle-columns/Sign.md#11-upper-bounds) uses only (9)–(10) of the main proof. In particular for later energy $E=\sum_{i\ge3}\beta_i u_i\le4(W+\Lambda+t)$ the monomial log changes cost $O((1+m+(W+\Lambda+t)R^3)a^{-d})$. The gap at the remaining symmetric sites is at least a constant times $R^{-3}$ by selection, the later price bound or the level cutoff. The larger energies cost $O(2^t a e^W\exp(-1.96(W+\Lambda+t)))=o(1)$ by summing with half the prices. Cauchy estimates, $t+m\le2N$, and [the character estimates (2)](Marks.md#2-estimates-to-be-proved) give upper bounds $a^{1+9d}$ for the first three log derivatives in Euclidean operator norm on boxes of radius $2a^{-d}$, also for $Z$. At unchanged shapes we have
$$
                   |\log Z_{F+e}-\log Z_F|\le\mathcal E                        \tag{1}
$$
with $\mathcal E$ as in (10) of the main proof, enlarging the constant if necessary.

## 2. A bound retaining the individual weights

Write $\omega=(\omega_S,\omega_W)$ for strong and weak angles. At real points $P$ within $a^{-d}$ in each coordinate of $P_0$, both $T_{d_0}$ and $Z_{d_0}$, denoted here by $Y$, satisfy
$$
  \log\frac{Y(P)}{|Y(P+\mathrm i\omega)|}
       \ \ge\ a^{1-120d}\min(1,\|\omega_S\|^2)
                     +a^{1-20d}\sum_{j\ {\rm weak}} s_j^*|\omega_j|^2.         \tag{2}
$$
At a zero read the loss as infinite. We first prove this for $T$ with $119d$ and $19d$. Each symmetric site and marked term of weight $r'$ at phase $\phi$ contributes at least a constant times $r'(1-\cos\phi)$ to its loss $\mathscr L$. For an exterior site use $r'(1-\cos\phi)/(1+r')^2$ by the two-term modulus formula.

For $W>4\log N$ take [the four families of progressions](../middle-columns/Sign.md#12-angles), with consecutive scalar exponents $v$ over the indicated unit intervals in $\alpha v$. On $I_0$ with zero later tuple take $[W,W+1]$. For a single later unit on axis $i$ at $I_0$ start at $(W-\beta_i)_+$. For a single toggled bit take $[J_*+1,J_*+2]$. For one large mark at $I_0$ take $[0,1]$. Other exponents are zero. All fit by (9). In the same order their loss coefficients are bounded below by a constant times
$$
                    1,\quad s_i^*,\quad e^{-J_*}s_j^*,\quad D_i/a .
$$
Indeed $I_0$ is exterior, $|v_j|>W$ by the symmetric constraints on its neighbors, and the toggled levels lie above the selection cutoff. The estimates persist up to constants at $P$. The first progression controls $\min(1,|\omega_s|^2)$ and the count angle at cost $O((a/X)^2\mathscr L/X)$ in squared angular distance. This follows from the geometric sum over a length comparable to $X$ for large scalar angles, and differences at spacings comparable to a small fraction of $X$ for small angles, as in the cited calculation. When $|\omega_s|\le1$ remove the scalar phase at cost $O(|\omega_s|^2)$ per averaged progression since $v\le2a$. Otherwise the truncated scalar bound already controls any squared principal phase up to a constant. Subtracting the count and scalar phases from each remaining progression therefore gives a bound on the squared principal angle of each tested axis multiplied by its displayed coefficient, of order $\Lambda^{O(1)}\mathscr L/X$.

For $W\le4\log N$ use the product probability proportional to $z_I\prod_{i\ge3}x_i^{u_i}$ on subsets and later tuples at $P_0$. Condition on $|u|\le a^d$ **and on no weak hits** in the sense of [the center estimates](Marks.md#3-normalization-and-centers). This event has probability $1-o(1)$ since the unrestricted mean later degree is $O(tR^3)$ and the sum of hit probabilities on weak axes is $O(Na^{-100d})$. Take $X\le v\le2X$, the later tuple $u+e_3$, and $\lfloor p_i\rfloor$ marks of each available large color. Test also each single change of adding a later unit, toggling a bit or adding one mark. All sites fit the cap. Every unmarked site here stays in $T$.

In the base family the loss coefficients are at least $a^{-4d}$ times the conditioned probability of $(I,u)$. For a later unit or bit change one may take $a^{-4d}s_j^*$ and for a mark change $a^{-4d}$, times the same probability. To verify this, summing the unrestricted weights without the scalar progression gives $(1-x)L_\infty\gtrsim1$. For $W>0$ keep $I_0$, and for $W=0$ use $L_\infty\gtrsim a/\sqrt R$ from [the zero-maximum estimate](../middle-columns/Radii.md#3-sizes-and-comparison-of-the-caps) and $X\lesssim a/\sqrt R$. Each Poisson mode costs at most a log power, and the next probability relative to the mode is at least $a^{-2d}$ by $D_i\ge \tfrac12a^{1-d}$ and $e^W\le N^4$. The extra third unit costs at worst $O(e^W M)$ as an inverse factor. A later unit or bit change has ratio at least $e^{-W}s_j^*$. The exterior denominator costs $O((1+e^W)^2)$. These powers of $N$ and logarithms fit within the slack. Real displacements change the tested terms by bounded factors since $|u|\le a^d$. In each family the parameters label distinct terms, so losses can be used separately.

Paired subtraction at the same $(I,u,v)$ bounds each tested angle squared times $s_j^*$ for a later or bit coordinate, or times one for a mark, by $O(a^{4d}\mathscr L/X)$. The base progression gives the scaled scalar bound as before with the extra $a^{4d}$. When the scaled scalar angle is below one, recovering $w_0$ from the base uses only strong coordinates, since on every weak bit the base agrees with $I_0$ and weak scalar exponents vanish. The sum of the absolute coefficients to remove is $O(1+m+a^d+\rho)$ apart from the scalar phase. Every strong weight is at least $a^{-100d}$. Squaring therefore costs at most $O((1+m+a^d+\rho)^2 a^{104d}\mathscr L/X)$ in addition to the scalar bound. This proves (2) for $T$ in both regimes with the stated slack, since $a/X$ is polylogarithmic and there are at most $3N$ coordinates.

If $\|\omega_S\|\ge a^{-d}$, use the global bound for $Q$ in [the character calculation](Marks.md#2-estimates-to-be-proved). Otherwise use Taylor's integral formula for its log along the straight angle segment, with no restriction on the principal weak angles. The first derivative is imaginary in this displacement. In a mixed second derivative with two weak indices use the smaller of their two gains, at most the geometric mean. With one weak index its gain is at most the square root of that weight. The real cost is at most
$$
             O(N a^{1-4900d})\left(\|\omega_S\|^2+
                                    \sum_{j\ {\rm weak}}s_j^*|\omega_j|^2\right).
$$
Both bounds are absorbed in the slack, proving (2) for $Z$. Taking a quadratic limit yields the corresponding lower bounds on the log Hessians.

## 3. The common point

Minimize $\log(\mathcal F Q_F)$ for the new shapes on the real domain within
$$
       \|P_S-(P_0)_S\|\le a^{-900d},\qquad
                  |P_j-(P_0)_j|\le a^{-300d}\quad(j\ {\rm weak}).
$$
For the product without $Q_F$ the gradient vanishes at $P_0$. The removed factors are convex in their log and diverge at any pole. The other symmetric factors have the gap of Section 1. By (2), on the boundary of the strong ball the quadratic gain is at least $\tfrac12 a^{1-120d-1800d}$, more than the linear perturbation $O(Na^{1-4900d-300d})$. It remains to exclude an extremum on a weak face.

For distinct weak indices $i,j$ the unperturbed log Hessian entry is bounded by $a^{1+5d}s_i^*s_j^*$ throughout the box, and for a weak $i$ and a strong index by $a^{1+5d}s_i^*$. To see this, differentiating in a weak axis requires its hit. Each unmarked site with a hit there has weight at most $2s_i^*$, even among the removed levels, because the exponent on that scalar is positive or the bit is opposite $I_0$. Its second log derivative as a function of the site log is at most twice the first weight for large $a$. The marked terms use first weights directly. Bound the sums with the unrestricted product of mass $O(a e^W)$ from (9) of the main proof. At a weak hit the geometric first and second moments, or bit probability, cost $O(e^{-W}s_i^*)$. For two distinct hits these factors multiply. Other moments cost at most log powers by (9), including the scaled second exponent. This gives the bounds.

At the weak face for $i$ integrate the unperturbed Hessian on the segment from $P_0$. In its outward derivative the diagonal supplies at least $a^{1-20d}s_i^*a^{-300d}$, by (2) for $T$ and convexity of removed levels. The off-diagonal terms cost at most
$$
      3N a^{1+5d}s_i^*(a^{-900d}+a^{-100d}a^{-300d}).
$$
This and the extra derivative $a^{1-4900d}s_i^*$ are negligible. Thus a minimum is interior. Denote it by $P_*$ and put $H_*=(\mathcal F Q_F)(P_*)$. In particular all moment equations hold. Returning to original coordinates, within distance $a^{-2/5}$ of $P_*$,
$$
                   \partial_w\log Z_F\ge (1-o(1))N_T .                         \tag{3}
$$
Indeed $\partial_w=\partial_{w_0}$, the additional derivative is bounded as above, and the variation of the unperturbed derivative of $\log T_F$ costs $O(N a^{1+9d-300d})=o(N_T)$.

## 4. Ordering and conversion of coordinates

The later scalar prices at $P_*$ increase weakly, and the column logs decrease weakly. The derivatives of $\log Z_F$ in **original log radii** are ordered with the log radii among later scalar letters and within each column group, both there and within distance $a^{-2/5}$. For the full product before linear targets use the same assertion at $P_*$. We give the argument to allow axes of different weights.

Interchange two coordinates from the indicated lists in original log radii. The unperturbed product, either the full one before targets or $T_F$, is invariant and log convex on the whole segment to the interchanged point. The domain for the remaining symmetric factors in either case is convex and invariant. The auxiliary factor $Q_F$ is symmetric as well by its formula. If the midpoint lies within the box of radius $a^{-d}/2$ about $P_0$ in the changed coordinates, use strict convexity from (2) along the half segment and symmetry at the midpoint. Otherwise use the unperturbed Hessian on the first $a^{-d}/8$ in the unit interchange direction in original coordinates. This part lies within the box of radius $a^{-d}$ since the only extra component is the change of $w_0$, of magnitude at most one per unit length here. Symmetry and convexity up to the midpoint imply an initial derivative toward it negative by at least the integral of the lower curvature on this initial segment.

If either axis is strong the latter magnitude is at least a constant times $a^{1-121d}$. If both axes are weak it is at least a constant times $a^{1-21d}(s_i^*+s_j^*)$. In this second case the interchange leaves $w_0$ unchanged, since two weak columns in one group have the same sign. Thus in both cases the derivative of $\log Q_F$ is smaller by [its directional estimates](Marks.md#6-a-derivative-in-a-weak-direction). This orders the derivatives. The target orders and stationarity at $P_*$ then order the radii. Distinct column groups have log separation at least $\omega_0/2$ by the small displacement. For a stationary point of $Z_F$ with linear targets in these coordinates and factors depending only on $x$, strict target gaps of at least one within the indicated lists imply log gaps at least $a^{-1-12d}$. Use the upper log Hessian bound when the midpoint is near and the length directly otherwise.

Finally the linear maps between $w$ and $w_0$ coordinates and their inverses have Euclidean norms at most $3N$. The angular maps are integral in the count and bit angles, with determinant one. Principal distances in one system are at most $3N$ times the other by the circle triangle inequality. Thus at real points within $a^{-200d}$ of $P_*$ in the original coordinates,
$$
 \begin{gathered}
      |Z_{d_0}(P+\mathrm i\omega)|\le Z_{d_0}(P)
                    \exp(-a^{1-3\sigma}\min(1,\|\omega\|^2)),\\
      (\log Z_{d_0})''(P)\ge a^{1-3\sigma} I .                               \tag{4}
 \end{gathered}
$$
Here the minimum weight is at least $a^{-2\sigma}$, and (2) also applies at the old shapes. On complex neighborhoods of this size derivatives through order three in the original coordinates have operator norms at most $a^{1+10d}$ by Section 1 and the same coordinate change. This last conversion uses the weaker uniform bound only after constructing and ordering the common point.
