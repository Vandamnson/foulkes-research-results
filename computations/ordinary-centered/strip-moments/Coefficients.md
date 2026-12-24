# The coefficient estimates with repeated lengths

Use the notation of [the shape and moment bounds](Proof.md) and exactly [the coefficient formula and scalar $Q_{d_0}$](../cycle-roots/Marks.md#1-exact-extraction) for cap $d_0=F,F+e$. In particular a large color has a separate variable $p_i$ for the first power in the site sum. Singletons from the crossings and contraction stay inside the character calculation. The formula requires the same disjoint positive and negative lengths before stripping and $h_j\gg t+m$, both valid by construction. We retain the old convention for deleting corners of the negative diagram.

## 1. Statement

Use coordinates with $w_0$ fixed as the count coordinate, and weights $s_j^*$ as in (4) of the main proof. Write $\mathfrak p$ for a fixed power of $\Lambda$ in estimates. Call an axis weak when $s_j^*\le a^{-d}$, strong otherwise. Take the complex domain given by
$$
 \begin{aligned}
 &|\Re(P-P_0)_j|\le 6a^{-d}\quad\text{on all axes},\qquad
   |\Im(P-P_0)_j|\le6a^{-d}\quad\text{on strong axes},\\
 &\sum_{j\ {\rm weak}} s_j^*|\Im(P-P_0)_j|\le a^{-d/2}.
 \end{aligned}                                                               \tag{1}
$$
This includes a complex box of radius $5a^{-d}$ eventually by (4) of the main proof. For actual angles one may take principal representatives. We use unreduced imaginary coordinates in analytic continuations.

**Lemma 3.** On (1) the conclusions of [the preceding estimates (2)](../cycle-roots/Marks.md#2-estimates-to-be-proved) hold, including the holomorphic log real on real arguments. Explicitly, with $J=\log Q_{d_0}$,
$$
 \begin{gathered}
       |J|\le a^{1-5000d},\qquad
       |\log Q_{F+e}-\log Q_F|\le e\,a^{-4000d}\exp(-\alpha'(F-m)),\\
       \left|\frac{C_{\nu^-}Q_{d_0}(\nu^-)}
                  {C_\nu Q_{d_0}(\nu)}
              \prod_{i\in\mathcal B}p_i^{D_i-D_i^-}\right|
                              \le (e^{-W}a^{-\sigma/2})^c .                    \tag{2}
 \end{gathered}
$$
On arbitrary phases with the same real parts $|Q_{d_0}|\le\exp(a^{1-5000d})$. On shrinking the right sides in (1) by a factor two,
$$
          |\partial_i J|\le a^{1-4800d}s_i^*,\qquad
          |\partial_i\partial_j J|\le a^{1-4800d}
             \begin{cases}s_i^*s_j^*&i\ne j,\\s_i^*&i=j.\end{cases}            \tag{3}
$$
All third partial derivatives on that smaller domain have modulus at most $a^{1-4800d}$.

## 2. More crossing factors

First [the two-weight character lemma](../cycle-roots/Characters.md#1-statement) holds for up to $a^{3\sigma}$ crossing factors when its log bound $|J_R|\le a^{2\sigma}$ is replaced by $|J_R|\le a^{6\sigma}$. All other bounds including the corner bound are unchanged. Indeed in [the short-pattern argument](../cycle-roots/Characters.md#4-weights-for-short-patterns-in-the-full-series) replace $a^{2\theta}$ by $a^{3\sigma}$ for the list count. The cost in (8) there is now $O(a^{3\sigma}/(\tau H))=o(a^{-19000d})$. Both the truncated root log and the log of the positive majorant are at most $a^{5\sigma}$ because
$$
                 a^{3\sigma} a\Lambda^{10}/(\tau H)
                               \le a^{4\sigma+\eta}\Lambda^{10}.
$$
The same Taylor cutoff $2\lceil a^{10\sigma}\rceil+1$ gives relative tail error at most $\exp(-a^{8\sigma})$. The site-only denominator is unchanged. This proves the assertion and covers $2(t+m)$ factors.

## 3. Normalization, inverse moments and corner changes

Follow [the normalization by shifted sums](../cycle-roots/Marks.md#3-normalization-and-centers). At $P_0$ its four lists have centers of modulus at least $(1+8\tau)H$. This uses only (3) of the main proof and the individual toggle and unit removal bounds. To extend the centers to (1), [the new perturbation bound](Proof.md#31-perturbations) treats all real changes and the strong angles. For the remaining phases, a weak scalar exponent or bit hit has unrestricted first moment at most $C e^{-W}s_j^*$, also after these changes in absolute weights. The difference of a product of unit phases from one is bounded by the sum of the corresponding absolute angles with multiplicities. Thus the relative error in either finite shifted sum is $O(a^{-d/2})$ from the weak angles. The perturbations are $o(\tau)$. For an arbitrary torus normalize small colors by the positive shifted sums at its real point as before.

The cap interpolation on the disk of radius $a^{1-d}\exp(\alpha'(F-m))/e$ still changes the shifted sums relatively by $O(a^{-d}\mathfrak p)$. The shift on the last diagonal uses the same estimate from the main proof. Hence all centers retain modulus at least $(1+2\tau)H$ on the central gamma domain $|x_i^*-1|\le2a^{-100d}$. The change in modulus of a large denominator from the row removal costs relatively $O(a^{.81-1+d})$ here. The coefficient sum at unscaled formal degree $l$ remains bounded by $a\Lambda^{O(l)}e^{Wl}$ including interpolation, as in [the site calculation (5)](../cycle-roots/Marks.md#4-site-estimates-and-the-tails-of-the-integrals). Indeed it uses the absolute first-weight sum, maximum individual site weight and cap diagonal estimate. At fixed $w_0$ the absolute maximum changes by at most $\exp(O(a^{-d}\mathfrak p))$ as a multiplicative upper bound. Only bits with $|v_j|\le20a^{-d}$ can change the maximizing choice in the real parts, and their number is at most $\mathfrak p$ by the weight sum.

All normalized site-only bounds through (6) there now apply on the inverse disks, since they do not involve the crossing factors. Use [the strip estimate, Lemma 2](Strips.md#2-application-to-inverse-moments) in place of the former small-support argument for the complement of the central box. This gives the same outside error and the required global bound, allowing also the small singleton prefactors whose logs cost $O(a^{1-10^5d}\mathfrak p)$.

We can therefore apply [the calculation in at most two gamma variables](../cycle-roots/Marks.md#5-two-or-fewer-gamma-variables). The bound for the combined normalized log on the central domain is still $2a^{1-16000d}$, so contour displacement, the relative estimate (7) there and the cap comparison hold as stated. At fixed gamma variables omitting the crossings changes the log by at most $a^{6\sigma}$ and its gradient by $O(a^{6\sigma+100d})$ in the smaller central domain. The extra change of stationary value from moving the stationary point is $O((\sum D_i)a^{12\sigma+200d}/D_{\min}^2)=o(1)$ where the sum and minimum are on large signs. The resulting log difference is bounded by $a^{7\sigma}$. If no sign is large, use the character estimate directly. For a corner change use the unchanged edge bound and the $O(1/D_{\min})$ relative change in one large denominator if present. This gives a ratio tending to one for the expectations by the same stationary comparison. The old row removal has hook cost at most $(2H)^c$ in normalized dimension and additional cost at most $e^{-W}a^{-1}\mathfrak p$ per box from singleton powers or from the large factorial and mark target. This proves (2).

## 4. Two derivatives with two different gains

The log difference due to crossings has bound $a^{7\sigma}$ by Section 3. Cauchy in up to three coordinates with radii $a^{-d}$ bounds its derivatives by $O(a^{7\sigma+3d})$, sufficient even for two gains since $s_j^*\ge a^{-2\sigma}$.

In the remaining site and contraction calculation, each weak coordinate can be taken as the **multiplicative** hit variable. This is $x_j$ for scalars and $y_j$ or $1/y_j$ for bits, choosing the one smaller than one at $P_0$. With $w_0$ fixed all occurrences in the site log are nonnegative powers of that variable. For at most two distinct weak indices multiply their hit variables independently by $1+\zeta_j$, where
$$
                            |\zeta_j|\le a^{-d}/s_j^* .
$$
On these disks each new modulus is at most $3e^{-W}a^{-d}$. The absolute change of each hit variable is at most $2e^{-W}a^{-d}$. Summing the geometric or bit series with those changes gives relative error $O(a^{-d})$ in the shifted first sums, by comparison with the unrestricted sum at $P_0$. The first-weight bound persists as well. The largest individual unmarked weight is bounded by $\exp(W+o(1))$ since only small hit variables were changed. The site-only calculation through the inverse moments thus gives the same $a^{1-5000d}$ log bound throughout the disks, including zero hit variables by analyticity of the site series. There is no crossing denominator here. Strong coordinates can simultaneously vary in disks of log radius $a^{-d}$, by the margins in (1).

One log derivative at $\zeta_j=0$ is up to sign $\partial_{\zeta_j}$, and two on the same axis give $\partial_{\zeta_j}^2+\partial_{\zeta_j}$. A derivative in each of two distinct weak variables therefore costs the product $s_i^*s_j^* a^{2d}$ against the log bound. A repeated derivative costs $O(s_i^* a^{2d})$. Each strong derivative costs $O(a^d)$, at most $O(a^{2d}s_j^*)$ since its weight exceeds $a^{-d}$. This proves (3) with room. The third derivative bound follows directly in the original log disks of radius $a^{-d}$ on any three coordinates. $\square$
