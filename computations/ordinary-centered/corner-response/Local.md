# The remaining degrees in the multiplicity integral

We use the notation of [the tail estimate](Tail.md), in particular $K=\lceil a^{20\sigma}\rceil$ and the common point $P_*$ for the **crossing-free** product. The crossing terms through degree $K$ will appear as an analytic multiplier. This choice keeps the list stationary points and the rounding argument independent of that multiplier. The term crossing-free in this note concerns only factors in the two residual alphabets. It retains the contraction and all unmarked sites.

## 1. Short crossing degrees at the gamma point

Write $Q^K=\sum_{h=0}^K Q^{[h]}$ and $Y=Q^K/Q^\circ$. We claim that in the original log coordinates on the complex ball of radius $2a^{-10\sigma}$ around $P_*$, for both caps, both endpoint shapes and all intervening corner removals, $Y$ has a holomorphic log real for real coordinates, with
$$
 \begin{aligned}
    |\log Y| &\le a^{10\sigma},\\
    |\log Y_{F+e}-\log Y_F| &\le e\,a^{-1+70\sigma}
                                         \exp(-\alpha'(F-m)),\\
    |\log Y(\nu-\square)-\log Y(\nu)|&=o(1).                                 \tag{1}
 \end{aligned}
$$
The second line holds at unchanged shapes, with $\alpha'=\Re s/a$, and the third line denotes one corner of the deletion chain. The integer $e$ is the cap change.

To prove these assertions, use [the inverse moment representation](../cycle-roots/Marks.md#3-normalization-and-centers) including the formal singletons from crossings and contraction. At fixed normalized gamma coordinates $u$, write $Z(u)$ for the site and contraction scalar of [the content estimate](Response.md#1-statement) and
$$
               F_K(u)=\sum_{h=0}^K [z_0^h]\langle R(z_0)\rangle .
$$
The multiplier is exactly
$$
                      Y=\mathbb E[Z(u)F_K(u)]/\mathbb E[Z(u)].                 \tag{2}
$$
The expectations before division are understood by the numerator polynomials, including where a normalization vanishes. At large signs the formal degree counts the singleton positions in crossings, and not the numerical site singletons. The small prefactors cancel.

For the cap comparison interpolate the residual site log as in [the earlier calculation](../cycle-roots/Marks.md#3-normalization-and-centers) with interpolation variable $\zeta$, zero for $F$ and one for $F+e$. Use the smaller disk
$$
              |\zeta|\le a^{1-50\sigma}\exp(\alpha'(F-m))/e .                  \tag{3}
$$
Only the residual scalar is interpolated. All the site-only estimates hold on the larger disk with $1-d$ in the exponent. In particular the site-only stationary point $u^\star$ is holomorphic there and within $O(a^{-14000d})$ of one. The real and complex coefficient estimates needed here use the actual scaled arrays on the central gamma domain. In [the site bound (5)](../cycle-roots/Marks.md#4-site-estimates-and-the-tails-of-the-integrals) at $u$ close to one the scaling incurs just $a^{-1}e^{-W}\mathfrak p$ per degree. The exceptional degree-two contraction costs $a^{-2}\mathfrak p$, and higher contractions fit the ordinary bounds. Thus the tighter initial budgets of [Theorem 1](Response.md#1-statement) hold with room on these disks.

For $\|u-u^\star\|_\infty\le 2a^{-5\sigma}$ the [separation of the four lists](Cut.md#4-separation-at-the-corrected-point) persists with the margins of Theorem 1. Here are bounds for the displacements. The original log ball changes the coordinates with count $w_0$ by at most $6N a^{-10\sigma}$. The shifted sums, the stationary gamma point and the coefficients $A_i,H B_i^*$ have bounded relative values for the positive shifted sums and bounded absolute values for the others, on the larger boxes of radius $a^{-d}$ for the log coordinates and $a^{-100d}$ for gamma coordinates. For a shifted sum one divides by its fixed positive value and uses the moment bound. Apply directional Cauchy, first allowing variation in $\zeta$ on its larger disk, then in the log coordinates and in $u$. The total of the changes, measuring centers relatively, is $O(a^{-50\sigma+d}+Na^{-10\sigma+101d}+a^{-5\sigma+100d})=o(\tau)$. Therefore (3) and (5) of Theorem 1 imply
$$
                  F_K(u)=\exp(J(1))(1+O(\exp(-a^{14\sigma}))),
                     \qquad |\log F_K(u)|\le 2a^{8\sigma}.                    \tag{4}
$$
All logs continue from the root variable zero with a correction near one for the truncation.

### 1.1. Localization of the gamma integral

Without gamma coordinates use (4) directly. Otherwise
$$
                               Y=F_K(u^\star)(1+o(1))                         \tag{5}
$$
uniformly, including (3). We give the details since the character estimate has only been proved on a small neighborhood of the saddle.

On $|u_i-1|\le2a^{-100d}$ the insertion through degree $K$ has modulus at most $\exp(a^{22\sigma})$ after division by the site-only scalar. Indeed $h\le K$ names at most $K$ positions. Every insertion has the site-only bound by the number of injections times $2^K$ using the edge ratios. The coefficient sum of the terms from the exponential of the root log through this degree is at most $\exp(O(K\Lambda))$ since the reciprocal centers are polynomially bounded on this larger box. This does not require separation. Outside $|u_i-1|\le a^{-100d}$ in one or more coordinates, expand the polynomial in crossing degrees. The old [site-only Cauchy and gamma tail calculation](../cycle-roots/Marks.md#4-site-estimates-and-the-tails-of-the-integrals) applies with at most $K$ inverse powers in each color from the crossing terms. For clarity one can first expand the strips. There are at most $(1+2a\Lambda^{10})^{O(K)}$ choices of positions, degrees and factors for these strips, and their $d$-ratios cost at most $(2a\Lambda^{10})^K$ by branching. Center weights at gamma variable one are polynomially bounded. On remaining subshapes the site-only bound (6) there holds on the inverse disks. For a large color $h_i\le K\ll D_i a^{-100d}$, so the full inverse moment $D_i^{h_i}/(D_i)_{h_i}$ is $1+o(1)$. Extra powers $l$ have the Cauchy saving $a^{-100dl}$ and cost at most $(2\exp(1))^l$ in additional moment by the geometric mean. When $l\ge D_i a^{-100d}/4$ this suffices on its own. Otherwise the outside relative gamma tail saves $\exp(-c_0D_i a^{-200d})$. This proves a total outside bound $\exp(-a^{1-300d})$ before the common prefactor.

Shift the central box by $\mathrm i\Im u^\star$ as in [the gamma stationary calculation](../cycle-roots/Marks.md#5-two-or-fewer-gamma-variables). The crude extra log $a^{22\sigma}$ is smaller than the loss of order $D_{\min}a^{-200d}$ on the joined sides, and smaller than the loss of order $D_{\min}^{1/5}$ outside the box of radius $D_{\min}^{-2/5}$ around $u^\star$ on the final contour. Here $D_{\min}$ is the least current large size. These estimates are relative to the site-only stationary value and cover division by $F_K(u^\star)$ as well. On the final small box the log variation of $F_K$ is $O(D_{\min}^{-2/5}a^{13\sigma})=o(1)$ by (4) and Cauchy. The normalized negative Hessian of the site-only exponent is $I+o(1)$ in at most two coordinates, so the same Gaussian integral proves (5). The pointwise analytic log in (4) and the near-one error supply a consistent holomorphic log, positive values for real data, and the first line of (1). Cauchy in (3) proves the second line.

For a single corner the stationary points and scaled arrays in (5) change through the explicit $D_i$ and the move of $u^\star$. As in [the separation proof](Cut.md#4-separation-at-the-corrected-point), the change in log scales is $O(a^{-1+200d})$ uniformly on the smaller complex domains. With scales fixed use (4) of the content estimate, changing the crossing log by at most $a^{-1/2}$. Moving the scales on the smaller shape costs $O(a^{13\sigma}a^{-1+200d})$ by (4) here. The $o(1)$ in (5) is uniform at either shape. This proves the last line of (1).

## 2. Using the multiplier away from the gamma point

For the old term with $c>0$ use the last line of (1) at each of the $c$ deletions. The resulting $\exp(o(c))$ factor is absorbed by the row-removal bound $(e^{-W}a^{-\sigma/2})^c$ for $Q^\circ$, also after multiplication by $|z|\le2e^W$. For $c=0$ no deletion is made. The cap estimate in (1) is smaller than the previous
$$
                   \mathcal E=C e(1+W)R e^W \exp(-\alpha'(F-m))
$$
from [the real product estimate (10)](../cycle-roots/Proof.md#4-the-real-minimum). In particular it remains $o(|x|^{r_0})$ whenever $F-r_0\ge N_T/3$. The loss in the paired difference can be much smaller than an arbitrary inverse power of $a$, which is why this cap estimate is needed separately from (5).

For arbitrary phases at the real points within $a^{-10\sigma}$ of $P_*$ in the original coordinates, the crossing-free angular bound continues to bound the integrand with $Q^K$, at additional absolute multiplicative cost $\exp(a^{23\sigma})$ against the **real crossing-free** value. More precisely let $T_{d_0}$ denote the product with the [selected levels removed](../strip-moments/Angles.md#1-removal-of-symmetric-factors). Then
$$
  |(T_{d_0}Q^K)(P+\mathrm i\theta)|
   \le (T_{d_0}Q^\circ)(P)
         \exp\{a^{23\sigma}-a^{1-8\sigma}\min(1,\|\theta\|^2)\}.               \tag{6}
$$
Indeed use (3) of [the tail estimate](Tail.md#2-a-comparison-for-a-smaller-shape) with $h\le K$ on the chosen endpoint. All resulting subshapes obey the same angle estimate (5) of [the weighted proof](../strip-moments/Angles.md#4-ordering-grouping-and-the-original-angles), by the arguments there and in Section 2 of the tail estimate. The number of strips, their position choices, factorials and center powers cost at most $\exp(K\mathfrak p)$ in total. At these radii the real crossing-free values on smaller shapes relative to the starting scalar, including targets and normalization as in (3) there, cost at most $\exp(K\mathfrak p)$ by the single-edge estimate and the gamma formula (5) there. For this crude comparison one uses only the edge and scale bounds, without the displaced-center gain. This proves (6).

## 3. The sign

Use the [paired integral](../strip-moments/Sign.md) with all its groups, selection, $H_{\mathcal L}$, $H_*$, Hessians and stationary points defined using $Q^\circ$. Thus the coordinate estimates, ordering and rounding are exactly those verified in [the cut calculation](Cut.md#4-separation-at-the-corrected-point). Multiply each integrand instead by its endpoint's $Y$. This is interpreted before division where necessary. We verify the changes to the argument.

1. Approximate the crossing poles by the same Laurent polynomials with $\sigma_1=100\sigma$. Cancellation at every retained degree holds by [the residue argument](Tail.md#1-moving-a-coefficient-of-fixed-crossing-degree). The upper bound (6) adds $a^{23\sigma}$ in log for arbitrary angles, absorbed both by the local approximation accuracy with exponent $190\sigma_1$ and by the angular loss outside $a^{-40\sigma_1}$. The residual polynomial has the same group symmetry. At each count and numerical mark coefficient, after removing the within-group Weyl factors the remaining function is a symmetric Laurent polynomial within the groups. Thus the character expansion and list pairing still give the exact approximated coefficients. The extra global cost is also absorbed in the nonclose loss of order $a^{9/100}$ and the large-angle loss of order $a^{1/5-8\sigma}$ for close lists.
2. On the complex ball of radius $a^{-40\sigma_1}$ at a close stationary point the paired multiplier is
$$
              Y_{\rm new}
                \begin{cases}1+o(1),&c>0,\\ x^{r_0}(1+o(1)),&c=0.\end{cases}
$$
Use Section 2 and the exact empty-row ratio $(1-x^{r_0})/(1-x^{r_0+L_0})$ as in [the list calculation](../cycle-roots/Sign.md#2-lists-and-their-stationary-points). For $c=0$ the count derivative still gives $F-r_0\ge N_T/2$. The expression is positive at the real point. Its relative derivative bound $a^{45\sigma_1}$ on the smaller ball follows as there, since the new log costs only $a^{10\sigma}$ on a larger ball. For the bounded relative errors take Cauchy after dividing out $Y_{\rm new}$ and $x^{r_0}$ where applicable.
3. In [the centered integral](../cycle-roots/Sign.md#3-the-relative-estimate) this multiplier is part of $B_0$, outside the centered exponent. It has the same symmetries on the small balls because all crossings were truncated by total degree. Thus the analytic division at equal letters, the relative Gaussian estimate and the sign hold with that multiplier. The explicit positive factor still has absolute log at most $N^7$ for large $a$, since the additional log is $O(a^{10\sigma})$ and all the other costs there are $O(N^4\mathfrak p)$. In particular the rounding argument supplies a positive contribution at least $H_*\exp(-a^{16.5\sigma})$ after the other errors, by the $N^8$ bound in [Section 3 of the paired estimate](../strip-moments/Sign.md#3-relative-precision-and-a-lower-bound).

The last lower bound exceeds the sum of the two discarded tails in [Lemma 2](Tail.md). Restoring the new positive $C_\nu$ gives strict increase across the step. $\square$
