# The paired integral and its sign

We apply the integral argument of [the preceding two-diagram comparison](../middle-columns/Sign.md) with [the new bounds on angles](Angles.md). Here are the details of the changes in scales. Work in original coordinates including $w$, and divide both coefficients by the **new** $C_\nu$ of [the coefficient formula](Marks.md#1-exact-extraction).

## 1. Crossing poles

Use the common point $P_*$, value $H_*$ and selection of [the angle estimates](Angles.md#3-the-common-point). Keep the column groups used there. As in [the Laurent approximation](../middle-columns/Sign.md#21-removing-the-crossing-poles-before-moving-separate-summands), join consecutive later scalar letters at log gaps below $N^{-4}$ at $P_0$, with $1,x$ separate. For $u=y_j/v$ orient each pair of groups uniformly to $u'=u$ or $u'=1/u$ according as a representative has $|u|\le1$ or $|u|>1$ at $P_0$. Keep the monomial $1/u$ in the second case. Replace the reciprocal of $1+u'$ by
$$
        \frac1{1+L_1}\sum_{l=0}^{\lceil a^{300\sigma}\rceil}
                      \left(\frac{L_1-u'}{1+L_1}\right)^l,
                           \qquad L_1=a^{100\sigma}.
$$
The product including all prefactors is $C_{\rm app}$. We have $|u'|\le2$ locally in real parts since the log variation inside each pair is $o(1)$. The relative error of the product against $C(y)$ on complex balls of radius $a^{-40\sigma}$ about the real points used below is at most $\exp(-a^{190\sigma})$ by the geometric remainder with $\Re u'\ge0$. Its global log modulus on the tori is bounded above by $a^{310\sigma}$.

As in the cited argument, first move each column log radius down by at most $a^{-5}$ from $P_*$ to avoid all scalar log radii by at least $a^{-7}$. There are at most $t$ exclusions per column. This uses the full residue cancellation in [the coefficient formula](Marks.md#1-exact-extraction) before any decomposition. The selected factors can only decrease and the other real costs are bounded by the target and derivative estimates. The old real product relative to the new is bounded, omitting $C$ and the alternating factors. Indeed when $c>0$ the extra count factor $|z|\le2e^W$ is absorbed by [the last bound of Marks (2)](Marks.md#2-estimates-to-be-proved). When $c=0$ the empty site gives $z<1$. Use also [Angles (1)](Angles.md#1-remove-the-lower-levels-on-selected-subsets). On these displaced tori the original reciprocals, Weyl products and staircases cost at most $\exp(N^6)$ by [the real bounds (9)](Proof.md#4-the-real-minimum). At angles beyond $a^{-40\sigma}$ the saving for each thermal product $Z$ in [Angles (4)](Angles.md#4-ordering-and-conversion-of-coordinates) is at least $a^{1-83\sigma}$ in the log. Selected factors are bounded in modulus by their real values. On the other angles use the relative error. The resulting absolute cost of replacement is at most
$$
                            H_*\exp(-a^{180\sigma}) .                          \tag{1}
$$
The Laurent polynomial integrals move back without meeting any crossing poles. Coincident scalar radii in the residue argument can first be separated and then recovered by continuity on the displaced tori.

## 2. Lists and their stationary points

Apply [the grouped character expansion](../middle-columns/Sign.md#3-lists-of-characters). To specify the notation, put $A_0=(1,x,\ldots,x^{L_0})$. A selected orbit $J$ has $k_J$ elements and alphabet $\mathcal Y_J=(\prod_{j\in I}y_j:I\in J)$. Expand $\prod_{I\in J}K(z_I)$ by Cauchy into terms $z^{|\pi_J|}s_{\pi_J}(\mathcal Y_J)s_{\pi_J}(A_0)$. A list $\mathcal L$ consists of these shapes with $l=\sum|\pi_J|\le n$, a column type $\sigma_0$ in the product of the selected column characters, and a dominant integral weight $\kappa$ with tensor coefficient $c^h_{\sigma_0,\kappa}>0$ in the column groups. Use rational characters by determinant shifts. The weights of lists are the products of the positive restriction and tensor multiplicities. Indeed after fixing the count and large degrees, removing the within-group Weyl factors leaves a Laurent polynomial symmetric within the column groups. Our change of the rule for singletons preserves these symmetries.

Write $\partial$ for the concatenated descending staircases within column groups and $V_y$ for their product of polynomial Vandermondes. Put $C_{\rm ext}=\prod(1-y_j/y_i)$ over $i<j$ across groups, $\mathcal V$ for the descending Vandermonde on $x_3,\ldots,x_t$, and $\Delta_0=(1-x)\prod_{i\ge3}(1-x_i)(1-x_i/x)$. The new integrand before list weight is
$$
 \begin{gathered}
    H_{\mathcal L}\Delta_0 C_{\rm app} C_{\rm ext} V_y\mathcal V,\qquad
    H_{\mathcal L}=x^{-M'}z^{-(n-l)}y^{-\kappa-\partial}
                 p^{-D_{\mathcal B}} G_0 Z_F,\qquad G_0=\prod_J s_{\pi_J}(A_0).
 \end{gathered}                                                               \tag{2}
$$
The bounds $\sum_{\mathcal L}\mathrm{weight}(\mathcal L)\le\exp(N^5)$ and $H_{\mathcal L}(P_*)\le H_*\exp(N^5)$ follow as in the grouped expansion. They use $\sum k_J=\Lambda^{O(1)}$, $m\le N$, the dimension formula and the fact that $h-\kappa$ is a weight of $\sigma_0$.

When $c>0$, pair the same list at count $n-1$, with zero old coefficient for $l=n$. When $c=0$, pair by decreasing the single row of size $r_0$ in the selected empty subset by one. Its column character is trivial. Use zero old contribution for $r_0=0$. This pairs every old list with its weight unchanged. The difference multiplier $\mathcal W$ against (2) is one minus the ratio, which for $c>0$ is the extra $z$ times the cap ratio at unchanged shapes and the row-removal ratio in Marks (2). For $c=0$ it is
$$
     R_0 Z_{F+e}/Z_F,\qquad R_0=\frac{1-x^{r_0}}{1-x^{r_0+L_0}},\qquad
                1-R_0=x^{r_0}\frac{1-x^{L_0}}{1-x^{r_0+L_0}} .
$$
Use the original two terms separately wherever required. Both real ratios are bounded at the nearby real points even before localization.

A list is close when $\|\nabla\log H_{\mathcal L}(P_*)\|\le a^{11/20}$. Within $a^{-200d}$ of $P_*$ its real log Hessian lies between $a^{1-3\sigma}I$ and $a^{1+12d}I$. The upper bound holds also for the complex second and third derivatives. Use Angles (4) and [the specialization estimate](../middle-columns/Sign.md#31-pairing-and-localization). The latter uses convexity by tableaux and at most $2n$ hook-content factors with bounded log derivatives in $s$ at these radii.

Move a nonclose list by $a^{-23/50}$ against its gradient. Only the unselected constraints remain. The saving in log value is at least $a^{9/100}-a^{8/100+12d}$. Bound the two integrals separately by tableau positivity, Angles (4) and the polynomial bound. As $310\sigma<7/100$, their total cost over nonclose lists is at most $H_*\exp(-a^{7/100})$.

For a close list the sphere test with the lower Hessian gives a stationary point $P$ within $3a^{-9/20+3\sigma}$ of $P_*$. This is $o(a^{-2/5})$. The shifted targets are strictly ordered among later scalar letters and within column groups, giving log gaps at least $a^{-1-12d}$ by [the interchange argument](Angles.md#4-ordering-and-conversion-of-coordinates). At $P$, [Angles (3)](Angles.md#3-the-common-point) gives $n-l\ge (1-o(1))N_T$. Thus $l<n$ and for $c=0$, $F-r_0\ge N_T/2$ since $n-a=o(a/R)$ and $f\ge a$. On the complex ball of radius $a^{-40\sigma}$ around $P$,
$$
                \mathcal W=1+o(1)\quad(c>0),\qquad
                    \mathcal W=x^{r_0}(1+o(1))\quad(c=0).                     \tag{3}
$$
For $c=0$ use $|x|^{L_0}=o(1)$ and $\mathcal E=o(|x|^{r_0})$ by (10) of the main proof. For $c>0$ use the factor $e^{-W}$ per deleted box even when $c=1$. The multiplier is positive at $P$.

## 3. The relative estimate

Put $b_0=t+m+|\mathcal B|$, $V=V_y\mathcal V$, $B_0=\Delta_0 C_{\rm app} C_{\rm ext}\mathcal W$, and $\mathcal H=(\log H_{\mathcal L})''$. For a close list the paired difference before its weight is
$$
          (1+o(1))\frac{H_{\mathcal L}(P)B_0(P)V(P)}
                             {a(2\pi)^{b_0/2}\sqrt{\det\mathcal H(P)}}.         \tag{4}
$$
We check the hypotheses and error bounds of [the analytic division argument](../middle-columns/Sign.md#4-relative-precision-when-lengths-coincide) in detail, since an absolute error alone could exceed the Vandermondes.

The explicit factor multiplying $H_{\mathcal L}(P)$ is positive and its log has modulus at most $N^7$, by the log gaps, (9) of the main proof and $\alpha r_0=O((1+W)R)$. In $\Delta_0$ use $1-x\asymp\alpha$ and $\beta_3\gtrsim R^{-3}\gg\alpha$. Outside the cube $\|\omega\|_\infty\le a^{-2/5}$, each of the two products has log loss at least $a^{1/5-3\sigma}$ by Angles (4), sufficient even after the global polynomial cost.

On the ball of radius $2a^{-50\sigma}$ about $P$, the Hessian changes relatively by $O(a^{-47\sigma+12d})$. Its determinant square root continues from the real value. Center the integral over the cube at a complex point $P'$ of this ball as in [formula (9) of the division argument](../middle-columns/Sign.md#4-relative-precision-when-lengths-coincide), subtracting the value and linear log term at $P'$ and normalizing by $\sqrt{\det\mathcal H(P')}/(2\pi)^{b_0/2}$. Include the factors $V(P'+\mathrm i\omega)$ and $B_0(P'+\mathrm i\omega)/B_0(P')$. This last quotient is $1+o(1)$ uniformly on the cube, by (3), Cauchy on slightly larger balls, the intergroup gaps, the relative Laurent approximation and the bounds on $\Delta_0$. The relative first derivatives cost at most $a^{45\sigma}$.

This centered expression vanishes on each same-list equality hyperplane by simultaneous interchange of the coordinates and angles. Indeed the nonsymmetric linear targets disappear on centering. A scalar equality in this ball can only occur within a scalar group, where the Laurent approximation preserves symmetry. Column symmetry within each group follows from the orbit selection. Thus the quotient by $V(P')$ extends holomorphically across all these hyperplanes including their intersections.

Use the nested rectangles of the cited argument, with cluster gap $a^{-60\sigma}$ and successive boundary distances $a^{-60\sigma}/(10(b_0+1))$. Namely join neighboring log radii within each alternating list across smaller gaps, and expand each cluster interval in both real and imaginary directions by successive multiples of that distance for its individual coordinates. The product of rectangles stays in the ball since $b_0\le3N$. On the product of boundaries the same-list log gaps are at least that boundary distance. Thus the relative change of $V$ on the cube costs $O(a^{-2/5+60\sigma}N^4)$ by dividing each exponential difference by the larger modulus.

The cubic error is $O(a^{-1/5+12d}N^{3/2})$. The determinant-normalized absolute Gaussian integral is at most $\exp(O(b_0a^{-47\sigma+12d}))=1+o(1)$ by relative Hessian variation. The Gaussian tail costs $O(2^{b_0/2}\exp(-c_1 a^{1/5-3\sigma}))$ for a positive constant $c_1$. Thus the normalized quotient is $1+o(1)$ on the product boundary by the complex Gaussian formula. The maximum principle for the quotient minus one gives the same estimate at $P$. Undo centering at the stationary point, with Jacobian $1/a$, to obtain (4).

## 4. A positive contribution of sufficient size

Apply [the rounding argument](../middle-columns/Sign.md#5-one-contribution-dominates-the-discarded-errors) at $P_*$. The count distribution at a selected subset has masses $z_I^b h_b(A_0)/K(z_I)$. Its mean is $O(a)$ by the count equation and Angles (3). The one-variable estimates in that argument need only this bound and $\alpha L_0\to\infty$. They give probability at least $a^{-C_1}$ at the nearest integer and log derivative of that probability in $s$ of size $O((1+\Lambda)/s)$. Use a consistent rule for ties. Order the subsets within each orbit by decreasing $y_I=\prod_{j\in I}y_j$, breaking ties by increasing lexicographic order of the index tuples. The rounded means give the shape $\pi_J$. The upper triangular groups preserve the flag of this ordered exterior tensor basis, so the sums of these integers on subsets containing each bit give an occurring highest weight $\sigma_0$. Sorting $h-\sigma_0$ within groups gives an allowed $\kappa$ by the same PRV argument as in the reference. The ordering of the derivatives of $\log Z_F$ proved in [Angles Section 4](Angles.md#4-ordering-and-conversion-of-coordinates) shows that sorting changes each entry by at most $2\sum k_J$. Also $l<n$ by Angles (3) and rounding.

The specialization and staircase costs in that argument are unchanged. They use $\sum k_J=\Lambda^{O(1)}$, $\alpha L_0\to\infty$, $\alpha\sum k_J=o(1)$ and individual log radii of size at most a fixed log power. The mark and later scalar derivatives agree with those before expansion since only the selected levels were removed. Consequently
$$
          \|\nabla\log H_{\mathcal L}(P_*)\|\le N^4,\qquad
                    H_{\mathcal L}(P_*)\ge H_*\exp(-N^5).
$$
This list is close. Moving to its stationary point costs $O(N^8 a^{-1+3\sigma})=o(1)$ in log value by the lower Hessian bound. Hence (4) gives a positive contribution at least $H_*\exp(-N^8)$, which dominates (1) and the nonclose errors. All other close differences are positive. Restoring the positive $C_\nu$ proves strict increase at the chosen step. $\square$
