# A relative factor for a sublinear deficit partition

Local research draft, 15 December 2026. Use the positive alphabet, $H,s_a$ and main pressure of [Shift](Shift.md) at $d\sim a$. A fixed partition length is always allowed to include trailing zeros. The positive partition $\alpha$ is the same on both sides of the comparison. Assume
\[
       \alpha_i/(ad)\to x_i>0\ (1\le i\le k),\quad \sum_{i=1}^k x_i=1,
         \qquad U_i=1+\alpha_i/a=o(d)\ (i>k).
\]
Keep as secondary main letters exactly the ones with limiting $1/U_i=h_i<1$. The rest have exponent $o(a)$ and are the extra positive letters. In $H$ use just the main scales. Suppose the real limiting equations
\[
                        \nabla\Psi=(x,(1-h_i)_i)                   \tag{1}
\]
have an interior solution $(v,w)$. Put
\[
      A=\int\!\int_{\Delta_k}e^{v\cdot u+w\cdot t}\,du\,d\mu(t),
        \qquad J=v_1+(k-1)\Psi_{\rm face}(v,w).
\]
Here $A>0$. For a partition $\eta$ write $D(\eta)=f^\eta/|\eta|!$ with $D(\varnothing)=1$, where $f^\eta$ is the number of standard tableaux.

Let $f$ be $d$ or $d+q$ for fixed $q$, and let $\eta$ be the deficit partition with a bounded number of rows and $m=|\eta|=o(a)$. Assume the exact degree equation $|\alpha|-m=n f$ with integer $n\sim a$. Use $M_n^\epsilon(\alpha,\eta;f)$ for [the mixed coefficient](../harmonic-products/Algebra.md) with indicated degree. We compare these quantities along subsequences on which the relative scales and bounded parts in the [sublinear extraction lemma](../unequal-deficits/Rare.md) have been fixed. All following log errors denoted by $o(1+m)$ tend to zero when $m$ stays bounded.

**Proposition.** There are positive numbers $K_a$ common to the two calculations, independent of $f,n,\eta$ for the same $\alpha,d,s_a,\epsilon$, such that both coefficients are positive eventually and
\[
       s_a^n M_n^\epsilon(\alpha,\eta;f)
                 = K_a\,e^{(f-d)J} (aA)^m D(\eta)\,
                                             \exp(o(1+m)).         \tag{2}
\]
The reference factor $K_a$ is a local integral expression. It need not be a multiplicity of a valid label at zero deficit.

## 1. Common parameters and perturbations

Use [Many](../unequal-rows/Many.md) for the positive scales with no main deficit variables. Use $d$ in the positive exponential denominator in **both** calculations and the same site value $s_a$. For the secondary main letters use common scales within comparable groups, so permutations within a group preserve the product. This is a bounded invertible linear change of the tilt coordinates with bounded inverse. Use the within-group centered shifts in both calculations. For the extra positive letters, use the groups of [Rare](../unequal-deficits/Rare.md), with radii $(B_g/a)e^{t_i}$ in a growing group and $W_i/a$ in the bounded group.

Define the reference real point $p_0$ by the critical equations for the positive letters alone with log product $G_d$ of Shift. Set bounded extra letters to zero in the equations, using only main and growing coordinates $p$. The linear terms are the actual shifted positive exponents in these coordinates. As in Rare the finite equations have a solution converging to the main point (1) and to the corresponding extra tilts. Indeed, dividing gradient rows by $a$ on the main block and $B_g$ on each growing block gives a block triangular limiting Jacobian with invertible diagonal blocks. The extra derivatives in ordinary coordinates before the logarithmic change are strictly positive in the normalized limit. They select one extra position in a mode of remaining degree $d-1$ and give the same $A$ as above. This argument uses only the local critical equations even if $|\alpha|$ is not divisible by $d$.

Now include the deficit letters. All are extra variables on the scale $a$. Their derivative at zero in the normalized log product selects one extra deficit unit and mode degree $f+1$, giving $A$. For growing deficit groups, with inverse radii restored as in Rare, the finite solution satisfies
\[
                        Y_i=\frac{\eta_i}{a A}(1+o(1)).           \tag{3}
\]
Bounded deficit variables remain zero in the critical equations. Write $p_f$ for the actual positive tilt at the joint solution. We claim
\[
                            p_f-p_0=O((1+m)/a)                     \tag{4}
\]
in all main and growing positive coordinates. For the shift in site degree, [Shift](Shift.md) bounds every derivative of the change in the log product by $O(1)$ before scaling. In a growing positive row logarithmic differentiation supplies an extra factor $O(B_g/a)$. For the change from including nonzero deficit radii use the analytic Taylor expansion of the normalized log product at zero deficit. Its derivatives in the ordinary variables are bounded by the domination used in Many. The sum of the growing deficit radii is $O(m/a)$, so after the same gradient normalizations the perturbation in every positive equation is $O((1+m)/a)$. Invert the averaged reference Jacobian along the segment between the two positive points. It converges to the same invertible matrix since both points have the same limit. This proves (4).

## 2. Value of the exponent

First remove the linear term of the positive variables from the reference log product. This includes the constants from their radii as well as their scaled exponents. Evaluating the resulting objective at $p_f$ in place of $p_0$ costs $O((1+m)^2/a)=o(1+m)$ because its gradient vanishes at $p_0$ and its Hessian has norm $O(a)$ in these coordinates. The change of the log product with zero deficits from $G_d$ to $G_f$ at $p_f$ is $(f-d)J+o(1)$ by Shift and $\sum_i\partial_{v_i}\Psi=1$ over the first $k$ letters.

The additional log product from the growing deficit radii is $a(A+o(1))\sum Y_i+O(m^2/a)$ by Taylor expansion. Subtract their shifted linear terms in log radii. By (3) the net change, summed over these growing indices, is
\[
                  \sum_{i}\eta_i\big(1+\log(aA/\eta_i)\big)
                                                               +o(1+m).
\]
Indeed within each comparable group the centered shifts sum to zero, so they cost only $O(1)$ per growing group. When no deficits grow this cost is zero.

## 3. Relative prefactors

Apply the local estimates and relative error argument of Rare to both alphabets, as explained in [Many, Section 3](../unequal-rows/Many.md). For the period count use $f$ in $\tau=f\varphi_1$ at the pivot, then $d$ in the scaling of the first $k$ displacements. The scaled pivot displacement is $(d/f)\tau$, so the density has the additional factor $f/d=1+o(1)$. All other positive scales and normalizations match. The proof of the angular gap is identical since $f/d\to1$. The exact degree equation for each of the two actual labels enforces the required site number. The proof never integrates the reference expression over a full torus.

Here is a precise specification of the common factor $K_a$. Use the real exponential of the reference objective at $p_0$, times the normalized leading Gaussian expression of the positive blocks there, the positive Weyl factors, the positive angular densities, and the bounded positive-letter coefficient including its power of $a$. Equivalently in the local calculation of Rare with zero deficit letters keep the real exponent, use the quadratic Gaussian and evaluate the amplitude at the real point. The centered local calculation is well defined for this choice of slopes. All these positive prefactors enter each actual formula with relative factor $1+o(1)$ for the following reasons.

* In the scaled Hessian the growing deficit coordinates decouple in the limit. The positive block has the reference limit. Main and growing positive coordinates have the same limiting tilts in both calculations.
* Within any positive group with coinciding limits, divide the difference of two normalized gradient equations by the corresponding difference of tilts. The quotient tends to the positive directional Hessian factor at the limit, by transposition symmetry and integration along the segment. Both equations use exactly the same shifted difference on the right. Thus each small positive-letter difference has ratio tending to one compared to the reference difference, even at ties. Cross factors between positive groups have the same nonzero scaled limits.
* The bounded positive-letter coefficient has the same nonzero limit after scaling as in Rare. Each contraction factor involving a deficit tends to one. Mixed terms between bounded groups of different alphabets disappear at the linear Taylor order.

The bounded final group $\omega$ of the deficit label contributes $(a A)^{|\omega|}D(\omega)(1+o(1))$ by the fixed-coefficient calculation of Rare. For all growing deficit groups the remaining Gaussian volume, Hessian and alternating factors have logarithm $O(\log(m+1))$ if any such group is present. In fact the scaled Hessian limits are strictly positive and each within-group difference at a tie is bounded below by a constant times $B_g^{-1}$. Different groups have cross factors tending to one. All these factors are absent if all deficits stay bounded. The relative control of the angular exterior in Rare is needed even if some $B_g$ grows more slowly than $\log a$.

Finally if $m\to\infty$, the fixed length hook formula
\[
                 D(\eta)=\frac{\prod_{i<j}(\eta_i-\eta_j+j-i)}
                                   {\prod_i(\eta_i+p-i)!}
\]
for $p$ parts gives $\log D(\eta)=-\sum_i\log(\eta_i!)+O(\log(m+1))$. By Stirling's formula the growth terms in Section 2 and the bounded coefficient together equal $m\log(a A)+\log D(\eta)+o(m)$ in logarithm. If $m$ stays bounded, the fixed coefficient already gives exactly the desired leading term. Combining the estimates proves (2).
