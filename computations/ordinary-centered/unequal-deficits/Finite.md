# Finite density with arbitrary smaller deficits

Local research draft, 15 December 2026. Keep the notation of [Finite](../harmonic-products/Finite.md) but drop the condition $\beta_l\ge\delta a$. Fix $q,r,l$, with $r\ge2$. In this note assume $H_d\ge\delta_0 a$, $c\ge\delta_0 a$ for a fixed $\delta_0>0$ and $\alpha_r\ge\delta|\alpha|$ for fixed $\delta>0$. Then along sequences with $S>0$,
\[
                         \liminf a^{-1}\log(T/S)>0.               \tag{1}
\]

## 1. Limiting problem

Pass to subsequences with $s_a=a/H_d\to s<\infty$, $c/a\to\xi>0$, $\alpha/(ad)\to x$, $\beta/a\to y'$ and fixed sign $\epsilon=(-1)^c$. Then $d\to\infty$ and $\sum x_i=1$. Write $\beta=(\beta^+,\nu)$ with $\beta^+/a$ having positive limiting entries $y^+$ and $\nu_i=o(a)$. Use the main alphabet for deficits $(c^q,\beta^+)$, with limit $y=(\xi^q,y^+)$, and separate variables $Z$ for $\nu$. The limiting pressure $\Psi$ in [Extraction](../harmonic-products/Extraction.md) uses the main alphabet alone.

The upper bound (3) of Finite still holds with this pressure and the slice of its first $q$ indices equal to zero. In fact evaluate each extra deficit variable in the **source** at a small constant $\eta>0$. The contribution to the logarithmic upper bound divided by $a$ from restoring its exponent is $|\nu|\log(1/\eta)/a=o(1)$. The limiting logarithm of the product is the sum on the slice including these extra letters, by exponential domination. Sending $\eta$ down to zero after the limit gives the claimed upper bound.

For an exterior source, the support inequality of [Parameters, Section 2](../harmonic-products/Parameters.md) holds with just the main alphabet. In the proof give each extra deficit the test coefficient $-R$ with $R$ greater than $2\|h\|_\infty+1$, where $h$ is the test vector in the positive alphabet. Its contribution on the left vanishes in the limit. On the right positive parts with at least one such deficit vanish for large $d$, since the added positive degree costs only $\|h\|_\infty/d$ per deficit in the test and all main test coefficients for deficits are strictly negative. This proves the same support condition. The symmetric multiplier in Parameters changes only $\alpha$ and the number of sites. It is therefore still available with these extra variables.

## 2. Target calculation

Apply [the sublinear extraction argument](Rare.md) with $N=a$. The normalized logarithm is as in Extraction with real variables $X_i=e^{v_i/d}$, $Y_j=e^{w_j}$ and extra variables $Z$. In each term with extra exponent list $k$, multiply the argument of $L_\epsilon$ by $Z^k$, and use composition degree $d+|t|+|k|$. For $Z$ in a fixed small polydisc the terms with $|k|>0$ have uniformly small arguments, and the same exponential majorant, with a fixed polynomial loss in $|t|+|k|$, applies. Thus we have convergence with derivatives, and at $Z=0$ the limiting derivative in an extra letter is
\[
                         \sum_t\int_\Delta e^{v\cdot u+w\cdot t}\,du>0 .
\]
Indeed the derivative selects precisely one extra unit and the linear term of $L_\epsilon$.

The main Hessian, Weyl amplitudes, shifted differences and exterior estimate are exactly those proved in Extraction. For the exterior estimate use only $k=0$. In its angular coordinates use $\zeta_i=\arg Z_i+\varphi_r$ for the additional angles as well, then locally take $\zeta_i-\tau/d$ as their actual independent displacements. The degree difference of the full label and product remains the number of sites times $d$, so the period count and the local phase identity are unchanged. All extra factors of the contraction polynomial are those in Rare. When there are no additional letters the unmodified proof applies.

The target therefore has the same logarithmic rate as in Finite, Section 2, either directly or after the symmetric multiplier. The term at the first new unit vector is still absent from the source bound and pays the symmetric penalty if needed. This proves (1) by the same strict comparison on each convergent subsequence.
