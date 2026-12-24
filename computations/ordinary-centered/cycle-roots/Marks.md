# Keeping the crossing factors inside the character calculation

Use [the main proof](Proof.md), especially (3)–(10), and [the character lemma](Characters.md#1-statement). In all estimates $\nu_+=\gamma,\nu_-=\xi$, allowing removal of the first row of $\xi$ or any part of a corner chain to that subshape. Use $D_i$ for the current sizes, with the classes $\mathcal B,\mathcal S$ unchanged. Put $d_0=F$ or $F+e$.

## 1. Exact extraction

Use [the log $B_{d_0}$ in the two-diagram formula (1)](../middle-columns/Marks.md#1-exact-identity) **before** its substitution for the large singletons. Its three parts are the marked site log, the log of the elementary and inverse crossing factors, and the contraction $-\sum_{l\ge1}q_{+,l}q_{-,l}/l$. The $q_{i,l}$ are independent power sums. Define the scalar $Q_{d_0}$ as follows.

1. In the site log alone put $q_{i,1}=p_i$ for large $i$. Remove the pure numerical part $A_{d_0}$, as defined in (7). Keep every singleton in the crossing factors and contraction formal, even at large signs.
2. Exponentiate the remaining log. At a large color send a power sum type $\lambda$ of degree $l$ **including its formal singletons** to
$$
        p_i^l\frac{\chi^{\nu_i}(\lambda,1^{D_i-l})}{f^{\nu_i}}
              \quad(l\le D_i),\qquad 0\quad(l>D_i).
$$
At a small color apply $d_{\nu_i}^{-1}[s_{\nu_i}]$ with $d_\nu=f^\nu/|\nu|!$. Apply these operations linearly across the colors.

Write $\Delta=\prod_{i<j\le t}(1-x_j/x_i)$ with $x_1=1$,
$C(y)=\prod_{j=1}^m\prod_{v\in\mathcal T}(1+y_j/v)^{-1}$ where $1\le j\le m$ and $v$ ranges over scalar letters, and $C_\nu=\prod_{\mathcal B} f^{\nu_i}\prod_{\mathcal S}d_{\nu_i}$. The new multiplicity is
$$
              C_\nu [x^M z^n s_h(y)p^{D_{\mathcal B}}]\,
                            \Delta C(y)P_F e^{A_F}Q_F .                        \tag{1}
$$
For the old one use $n-1,F+e,\nu^-$ including the changed $p$ target. This is exactly [the previous extraction (2)](../middle-columns/Marks.md#1-exact-identity) at the prescribed coefficient. Formal singletons use up the same number of $p_i$ powers as numerical ones and give the same character after filling to degree $D_i$. Terms discarded for excessive formal degree cannot contribute since the remaining $p_i$ powers are nonnegative. The two scalars away from the coefficient need not agree. The pole cancellation for moving the $y$ circles holds before splitting the full coefficient, as in that reference. The required crossed exponent bound follows from $h_j\gg t+m$ by (5).

## 2. Estimates to be proved

Use the coordinates with $w_0$ of the main proof. On later scalar and column coordinates define respectively
$$
       s_j^*=\min(1,e^{W-\beta_j}),\qquad
       s_j^*=\min(1,e^{W-|v_j|})
$$
at $P_0$, using the index of the coordinate in question. Call a coordinate weak if $s_j^*\le a^{-100d}$ and strong otherwise. All other coordinates are strong. In particular the third scalar axis is strong by (9) of the main proof, and $s_j^*\ge a^{-2\sigma}$ on weak axes. Consider the domain of complex coordinate changes of modulus at most $6a^{-d}$ on strong axes, with the same bound on real changes but **arbitrary angles** on weak axes.

There is a holomorphic log $J=\log Q_{d_0}$, real at real points, with
$$
 \begin{gathered}
 |J|\le a^{1-5000d},\qquad
 |\log Q_{F+e}-\log Q_F|\le e\,a^{-4000d}\exp(-\alpha'(F-m)),\\
 \left|\frac{C_{\nu^-}Q_{d_0}(\nu^-)}
               {C_\nu Q_{d_0}(\nu)}
              \prod_{i\in\mathcal B} p_i^{D_i-D_i^-}\right|
                      \le(e^{-W}a^{-\sigma/2})^c .                            \tag{2}
 \end{gathered}
$$
Here the cap change in the first line uses the same shapes. On the domain with $4$ in place of $6$, each derivative of order one through three has bound $a^{1-4900d}$, improved by a factor $s_j^*$ for any one weak coordinate differentiated. On arbitrary phases of **all** axes at those real parts we have the absolute bound $|Q_{d_0}|\le\exp(a^{1-5000d})$.

## 3. Normalization and centers

Write $L_i=L_{i,d_0}$ for the shifted sums in (9), on both kinds of signs. We will also interpolate the two residual site logs, including $L_i$, linearly at $\zeta=0,1$ for $F,F+e$ respectively, on the disk
$$
                         |\zeta|\le a^{1-d}\exp(\alpha'(F-m))/e.              \tag{3}
$$
Here $e$ in the denominator is the integer in (4) of the main proof. No interpolation is needed at unrestricted phases.

At $P_0$ with cap $F$ there are four lists of centers
$$
             L_+ v,\quad L_-/v\quad (v\in\mathcal T),\qquad
                        L_+ y_j,\quad L_-/y_j\quad(1\le j\le m).
$$
All exceed $(1+8\tau)H$. Indeed by (9) this is immediate if the multiplier of $L_i$ is at least $e^{-W}a^{-\sigma/2}$. For smaller $x_j$ every unmarked site with that exponent positive has first weight at most $e^W x_j<a^{-\sigma/2}$. Occupation there is at most $1+O(a^{-\sigma/2})$ times first weight. Marked terms already use first weights. Removing one unit and bounding the remaining mean exponent by $x_j/(1-x_j)$ gives
$$
           M'_j\le(1+O(a^{-\sigma/2})) x_j L_+/(1-x_j).
$$
Use $M'_j\ge(1+9\tau)H$ from (5). When $y_j$ is small toggle the bit off to get
$h_j\le(1+O(a^{-\sigma/2}))y_j L_+$. When $1/y_j$ is small toggle the bit on to get $n-h_j\le(1+O(a^{-\sigma/2}))L_-/y_j$. The cap adjustments in each of these inequalities are exact, even with prescribed numbers of marks. These arguments extend [the two toggle estimates](../power-interval/Small.md#1-separation-after-transposition). All bounds increase or stay unchanged at the larger cap at $P_0$.

The sums $L_i$ change relatively by $o(\tau)$ on the domain of Section 2 from the corresponding real values at $P_0$. For changes of modulus at most $6a^{-d}$ use the unrestricted first moments in [the perturbation estimate](../middle-columns/Radii.md#31-perturbations-and-diagonals), costing $O(a^{-d}(1+tR^3+m+\rho))$. For a weak scalar or bit, count a hit when its exponent is positive or the bit is opposite $I_0$. At fixed $w_0$ only these terms vary in its angle. Their absolute first-weight share is $O(e^{-W}s_j^*)$ by the unrestricted geometric or subset sum. The sum over weak axes is $O(Na^{-100d})$. In particular this bound does not require $W=O(\log a)$. The extra cap diagonals in each $L_i$ cost $O(\mathcal E)$ by (10), allowing a shift by one. Interpolation on (3) thus adds relative $O(a^{-d}\Lambda^{O(1)})=o(\tau)$. At arbitrary phases use instead the positive $L_i$ at the corresponding real point for normalization of each small sign.

For each large sign introduce $x_i^*=t_i/D_i$ with the independent probability density $e^{-t_i}t_i^{D_i}\,dt_i/D_i!$. Set
$$
      \omega_i=\begin{cases}
                 p_i/(D_i x_i^*)&i\in\mathcal B,\\
                 1/L_i&i\in\mathcal S .
                \end{cases}
$$
In all remaining formal variables scale $q_{i,l}$ by $\omega_i^l$. From the site log separate the small linear terms, now $q_{i,1}$ on our complex domain. Call the remaining site log together with the scaled contraction $G$, and the product of the scaled crossing factors $R_0$. Thus in the four lists of centers use $1/\omega_i$ in place of $L_i$. For large colors $D_i/p_i=L_{i,F}$ at $P_0$ before deletion, and deletion changes this by a relative $O(a^{.81-1+d})$. On $|x_i^*-1|\le 2a^{-100d}$ the moduli of all centers are therefore at least $(1+2\tau)H$. This holds also for arbitrary phases with the specified real normalization. The number of factors is at most $2(t+m)\le a^{2\theta}$ eventually.

With the normalized coefficient of the character lemma, on the domain of Section 2 we have the polynomial moment identity
$$
            Q_{d_0}=\left(\prod_{i\in\mathcal S} L_i^{D_i}\right)
                  \mathbb E\, Z,\qquad Z=\mathcal P_{\boldsymbol\nu}(e^G R_0).
                                                                                \tag{4}
$$
Indeed the implicit $\exp(q_{i,1})$ on a large sign supplies the unused letters. It gives an extra falling factorial $(D_i)_{\downarrow l}$ at formal degree $l$, canceled by $\mathbb E\, t_i^{-l}=(D_i-l)!/D_i!$. The density cancels all poles at zero before integration. At arbitrary phases include in $G$ the adjustment $(\zeta_i-1)q_{i,1}$ on each small sign with $|\zeta_i|\le1$, the actual linear coefficient divided by the positive normalization.

## 4. Site estimates and the tails of the integrals

When $|1/x_i^*|\le a^{100d}$, the scaled log $G$ satisfies (1) of [the character lemma](Characters.md#1-statement), apart from the explicitly separated linear adjustments at arbitrary phases. Here are the bounds, also for the interpolation. At formal degree $l\ge1$ before scaling, the site coefficient sum is at most
$$
                         a\,\Lambda^{O(l)} e^{Wl}.                            \tag{5}
$$
For cycle length $k=1$, sum all numerical singletons by $\exp(\sum|p_i|)$, using their factorials. With fixed formal cycles and singleton exponents those factorials separate since numerical and formal singletons occur in different colors. For $k\ge2$ there are no numerical singletons. Remove $k-1$ powers of each site monomial at cost $\exp((k-1)(W+o(1)))$ and sum first powers by (9)–(10) of the main proof. Use $k\le l$, the unit total power-sum norm of a complete function and at most exponentially many choices of degrees. For an added diagonal replace $a$ in (5) by $e\exp(-\alpha'(F-m))$, allowing an increase of the fixed log power. The scalar exponent on axis two is prescribed. The shifts of cap from formal cycles cost at most $\exp(\alpha' l)$ in the remaining first power, and those from numerical marks are summed in (10). These bounds imply (5) also on (3). Scaling costs at most $(a^{-1+100d} e^{-W}\Lambda^{O(1)})^l$. The contraction has coefficients bounded by this same power without the leading $a$ or the factor $e^{Wl}$. This verifies the bound, with the exceptional singleton pair at degree two.

The site estimates at arbitrary phases imply
$$
                 |\mathcal P_{\boldsymbol\mu}(e^G)|\le\exp(a^{1-15000d})       \tag{6}
$$
throughout these inverse disks and on every subshape, suppressing all crossing factors. For the extra small linear adjustments, first omit them and use (2) of the character lemma. Inserting $q_{i,1}^h$ uses at most $D_i^h$ times the maximum absolute normalized value at subshapes by the one-box branching rule. Thus the extra exponential costs at most $\exp(2\sum_{\mathcal S}D_i)$. The same result holds on the local domain including (3).

In (4) the contribution from outside
$$
              |x_i^*-1|\le r_1=a^{-100d}\quad(i\in\mathcal B)
$$
has absolute value at most $\exp(-a^{1-300d})$ before the prefactor. To prove this, expand the crossing factors first by Pieri at $x_i^*=1$, leaving the inverse powers explicitly. The total absolute Schur majorant with dimension ratios costs at most $\exp(a^{2\sigma})$ by [the single-factor argument](Characters.md#5-from-a-taylor-polynomial-to-the-whole-scalar). For a term of crossing degree $h_i$ on each large color the corresponding power of $1/x_i^*$ is $h_i$. Each elementary or complete factor can use only one strip. Thus
$$
       h_i\le a^{2\theta}H,\qquad h_i/D_i\le a^{-\sigma/2}.
$$
Use (6) and Cauchy's coefficient estimate on the remaining subshape at inverse powers $l_i$. The bound is $\exp(a^{1-15000d})a^{-100d\sum l_i}$, and $h_i+l_i\le D_i$. The full moments at $h_i$ cost at most $\exp(O(h_i^2/D_i))$ by the product of reciprocal falling factors. Each additional $l_i$ costs at most $(2\exp(1))^{l_i}$ by the geometric mean of the largest $l_i$ factors of $(D_i-h_i)!$ and $D_i/(D_i-h_i)\le2$. For the outside coordinate, if $l_i\ge D_i r_1/4$, the Cauchy saving suffices. Otherwise the remaining relative tail is that of a gamma variable of shape $D_i-h_i-l_i+1$ outside $[D_i(1-r_1),D_i(1+r_1)]$. Its distance from the mean is at least $D_i r_1/2$ on this event. The moment generating function $(1-u)^{-D_i+h_i+l_i-1}$ at $u=\pm r_1/8$ bounds the probability by $2\exp(-c_1 D_i r_1^2)$ for an absolute $c_1>0$. Summing the two geometric series proves the tail claim. This proof bounds the absolute value after grouping coefficients at each power. With (6), the same majorant in the central box gives the global assertion following (2), since $(1-r_1)^{-h_i}$ costs at most $\exp(O(r_1 h_i))$ and $|\log L_i|\le O(\Lambda+W)$ for the small prefactor at real normalization.

## 5. Two or fewer gamma variables

On $|x_i^*-1|\le2r_1$ in the local calculation the character lemma gives $\log Z=J_0+J_R$ with bounds (2) there, the subscript $R$ referring here to $R_0$. On $|x_i^*-1|\le3r_1/2$ derivatives up to order three in these variables are bounded by $a^{1-15000d}$ by Cauchy. Put $u_i=x_i^*$ temporarily and
$$
        L(u)=\sum_{\mathcal B}D_i(\log u_i-u_i+1)+\log Z(u).
$$
Write $D_{\min}$ for the least large size. When there are no large signs simply use $Z$ directly. Otherwise the stationary point $u_*$ near one satisfies
$$
          (u_*)_i=(1-\partial_i\log Z(u_*)/D_i)^{-1},\qquad
                       \|u_*-\mathbf1\|\le a^{-14000d}.
$$
Indeed these equations contract the closed polydisk of radius $r_1$ into itself, holomorphically in the other parameters. As in [the two-variable gamma estimate](../middle-columns/Characters.md#3-removing-the-factorials), shift the central box by $\mathrm i\Im u_*$, one coordinate at a time. The joined sides cost $\exp(-c_2 D_{\min}r_1^2)$ after reducing $c_2>0$, since the positive cost of the imaginary displacement is $O((\sum D_i)a^{-28000d})$ and $|\log Z|\le 2a^{1-16000d}$. Density normalizations are polynomial by Stirling. On the final box the real part of the Hessian is bounded above by $-c_2\,\mathrm{diag}(D_i)$. Outside distance $D_{\min}^{-2/5}$ this saves at least $c_3D_{\min}^{1/5}$ in the log relative to the stationary value. Inside, the cubic error is $O((\sum D_i)D_{\min}^{-6/5})=o(1)$. The negative Hessian after division on both sides by $\mathrm{diag}(\sqrt{D_i})$ tends to the identity. Dividing the Gaussian integral by the unperturbed one proves
$$
                          \mathbb E Z=\exp(L(u_*))(1+o(1))                     \tag{7}
$$
uniformly. The outer tails in Section 4 are smaller even relative to this value. Formula (7) gives an analytic log by taking the relative log near one. It is real on real inputs, with absolute value at most $a^{1-14000d}$. Adding the small prefactor proves the first bound in (2). The same bounds on (3) give the second by Cauchy, using the integer cap change $e\ge1$.

We need two further comparisons of (7).

* Upon suppressing the crossing factors the two logs of the expectations differ by at most $a^{3\sigma}$. At fixed $u$ use $|J_R|\le a^{2\sigma}$, and for its gradient use $O(a^{2\sigma}/r_1)$ by Cauchy. The stationary points are at distance $O(a^{2\sigma}/(r_1 D_{\min}))$ by contraction. The additional cost in stationary value is bounded by a constant times $\sum D_i$ times the square of this distance, hence $o(1)$.
* For one corner deletion, the ratio of the expectations in (4), in either order, tends uniformly to one. At fixed $u$, with the scaling held fixed, the change in the log is $O(a^{-8000d})$ for $\log Z$ by the character lemma. If a large denominator $D_i$ changes too, this is a rescaling of $u_i$ by $1+O(1/D_{\min})$, at additional cost $O(a^{1-15000d}/D_{\min})$. These estimates hold on a neighborhood of radius $r_1/4$ of the two stationary points. They imply $o(1)$ for the gradient change of $\log Z$ there on a smaller neighborhood. The unperturbed log changes by at most $|\log u_i-u_i+1|=o(1)$ and its gradient changes by $O(1)$. The stationary points move by $O(1/D_{\min})$, with an $o(1)$ effect on the value by stationarity. This proves the claim, also directly by the lemma if $\mathcal B$ is empty.

In deleting the full first row of $\xi$, the hook formula gives
$$
       d_{\xi^-}/d_\xi=\prod_{j=1}^c(\xi'_j+c-j)\le (2H)^c.
$$
The expected values in (4) cost at most two per corner along any chain. For a small negative sign use $1/|L_-|$ per removed box. For a large sign the additional factorial and moment changes in (2) cost at most $|p_-|/(D_--c+1)$ per box with the new endpoint size in the denominator before deletion. Both bounds are at most $e^{-W}a^{-1}\Lambda^{O(1)}$ by (9). This proves the last estimate in (2).

## 6. A derivative in a weak direction

The root contribution to the log is bounded by $a^{3\sigma}$ by the first comparison after (7). Its first three derivatives on smaller domains cost $O(a^{3\sigma+3d})$, less than $a^{1-4900d}s_j^*$ for every weak coordinate. For the remaining calculation use the unscaled residual site log, with the crossings absent and contraction unchanged. Take its derivative with respect to a weak coordinate at any point of the local domain. The coefficient estimate (5) for this derivative improves by a factor $s_j^*$ up to a change of the fixed log powers. Indeed the derivative requires a hit in the first power. For the scalar use the unrestricted geometric first moment on that axis, $O(e^{-W}s_j^*)$, and for the bit its opposite probability, with $w_0$ held fixed. The multiplier from the powered term is at most $l$. The same reasoning applies to $L_i$.

Add this derivative array, with its linear terms, times a complex parameter of modulus at most $a^{-d}/s_j^*$ to the unscaled site log. The small linear coefficients change relatively by $O(a^{-d}\Lambda^{O(1)})$ and remain nonzero. All bounds needed for the root-free calculation through (7) persist. Cauchy's inequality in the added parameter gives a first derivative bound $O(a^{1-4999d}s_j^*)$, since $p_i$ does not change in a weak direction. The derivative equals the indicated coordinate derivative by the chain rule before rescaling. Two more Cauchy estimates on nested smaller domains prove the claimed higher bounds. For only strong derivatives use (2) directly. These derivative assertions require only the actual two caps. This completes the estimates. $\square$
