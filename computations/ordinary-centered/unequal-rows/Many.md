# Many and few positive letters in a product of fixed length

Local research draft, 15 December 2026. Use the labels of [Unequal deficits](../unequal-deficits/README.md). Here $q,r,l$ are fixed, $b=a+q$, $\delta a\le c\le a$ for fixed $\delta>0$ and the lists $\alpha,\beta$ are arbitrary subject to ordering, nonnegativity and the area equation. Put $d=a-c$, $\gamma=(c^q,\beta)$ and
\[
                         B=\prod_{i=2}^r (1+\alpha_i/a).
\]
We prove the ordinary comparison for $B\ge\delta_0 a$ with any fixed $\delta_0>0$. In fact $\liminf a^{-1}\log(T/S)>0$ along such sequences with $S>0$.

## 1. A product allowing both signs of the smaller degrees

Necessarily $d\to\infty$, since $|\alpha|=a(d+q)+|\beta|$. Take subsequences so $\alpha/(ad)\to(x_1,\ldots,x_k,0,\ldots,0)$ with $x_i>0$ for $i\le k$, $\sum x_i=1$, and $c/a\to\xi>0$. Allow $k=1$, with the simplex in one letter a point. Take fixed parity $\epsilon=(-1)^c$.

Use $k$ main positive letters $X_i=e^{v_i/d}$. The remaining positive letters are called the smaller positive letters, with scales
\[
          U_i=1+\alpha_i/a\quad(i>k),\qquad U_i=o(d).
\]
Take limits $1/U_i\to h_i\in[0,1]$. Keep as main variables the smaller positive letters with $h_i<1$, and deficit letters with $\gamma_j/a\to y_j>0$, on a further subsequence. Use radii $e^{w_i/U_i}$ for the former, $e^{w_j}$ for the latter, with indices in disjoint lists. For the deficits set $U_j=h_j=1$. All remaining letters in either alphabet have required exponents $o(a)$ and use variables denoted by $Z$. Set
\[
       H=\binom{d+k-1}{k-1}\prod_{i>k} U_i,\qquad s_a=a/H\to s<\infty .
\]
Here $H\asymp B$ since the first $k$ entries of $\alpha/(ad)$ have positive limits. All $Z$ letters with scale tending to one contribute $1+o(1)$ to this product.

Write $t$ for the scaled nonnegative exponents in the $w$ variables, and use the measure $\mu=\bigotimes\mu_{h_i}$ with $\mu_h=h\sum_{m\ge0}\delta_{mh}$ at $h>0$ and Lebesgue measure at $h=0$. As in [Extraction](../harmonic-products/Extraction.md), use $L_\epsilon(z)=-\epsilon\log(1-\epsilon z)$ and the site value $s_a$. The limiting log product divided by $a$ at $Z=0$ is
\[
              \Psi(v,w)=\int\!\int_\Delta
                  s^{-1}L_\epsilon(s e^{v\cdot u+w\cdot t})\,du\,d\mu(t).
                                                                    \tag{1}
\]
Here $du$ is uniform probability. At $s=0$ use the exponential. Require $w_i<0$ and also $s e^{\max v_i}<1$ in the symmetric case. The prescribed normalized slopes are $(x,z)$ with
\[
       z_i=1-h_i\quad\text{for a smaller main positive letter},\qquad
       z_j=y_j\quad\text{for a main deficit letter}.
\]
All these slopes are positive.

To verify (1), each site with unscaled secondary exponents $m$ requires total degree in the first $k$ letters
\[
              d+\sum_{\rm deficit}m_j-\sum_{\rm smaller\ positive}m_i.   \tag{2}
\]
Use zero contribution when this is negative, and the same rule including any $Z$ exponents. At bounded scaled exponents and bounded extra powers this total is $d+o(d)$. Thus the simplex and density limit is the stated one, including for $k=1$. The $m_i/U_i$ have the indicated meshes. Outside bounded sets the simplex counts divided by their original count grow at most polynomially in the deficit exponents and the monomials have exponential decay in $\sum m_i/U_i$. This follows from $U_i/d\to0$ for the smaller positive letters, even if removing degree from the first block increases the exponential. It holds on complex neighborhoods with small $Z$ and polynomial losses for derivatives, with the exterior logarithm continued from its real value on bounded sets. At zero the limiting derivative in each extra variable is
\[
                            \int\!\int_\Delta e^{v\cdot u+w\cdot t}\,du\,d\mu(t)>0.
\]
There is one factor $s_a$ before differentiating the normalized log product for each of the unit modes. The Hessian of (1) is positive definite since the supports of $(u,t)$ span.

## 2. Source bound and choice of parameters

The source at degree $d+q$ has the same limiting region with its first $q$ deficit coordinates set to zero. Denote the restriction in (1) by $\Psi_0$, and put $z^0$ equal to $z$ with those entries set to zero. They are discrete coordinates of mesh one. Evaluating the ordinary weight before contractions gives
\[
       \limsup(\log S+a\log s_a)/a
               \le\Psi_0(v,w)-v\cdot x-w\cdot z^0
               \le\Psi_0(v,w)-v\cdot x-w\cdot z .                  \tag{3}
\]
Indeed the difference $q$ in (2) is negligible at fixed scaled exponents. Give the extra letters of either kind the fixed value $\eta>0$ and let $\eta\downarrow0$ after the limit, as in [Finite](../unequal-deficits/Finite.md).

We give the changes to [Parameters](../harmonic-products/Parameters.md) for the measure in (1).

* At $s=0$ the secondary directions separate. A continuous coordinate has mean $-1/w_i$ and a discrete one has mean $h_i/(e^{-h_i w_i}-1)$. Choose the required positive means. Tilt the simplex to proportions $x$ and normalize the total mass by a common translation of $v$.
* For the exterior sign at $s>0$ a nonzero source implies for every vector $f$ in the first $k$ variables and every strictly negative secondary vector $g$,
\[
           f\cdot x+g\cdot z^0\le
             s^{-1}\int_{\rm slice}\int_\Delta (f\cdot u+g\cdot t)_+\,du\,d\mu(t).
\]
Indeed take any nonzero coordinate of a source wedge. Bound the sum of the test values on its distinct modes by the sum of all positive parts. Give the extra letters test coefficient $-R$ with $R>2\|f\|_\infty+1$, so modes involving them have zero positive part for large $d$. For the remaining modes only bounded scaled coordinates can contribute, by (2) with the added $q$ and $g_i<0$. The Riemann limit gives the bound, which extends to $g\le0$ by monotone convergence. For a unit limiting direction with some new $g_j<0$ it is already strict relative to $f\cdot x+g\cdot z$. If all new $g_j=0$ and some $f_i>0$, adding the region with one new unit and all other secondary coordinates sufficiently small gives strictly positive surplus. The region has positive measure also with continuous coordinates. If all $f_i\le0$, the desired pairing is strictly negative. As in Parameters this proves coercivity of $\Psi-v\cdot x-w\cdot z$. When some bounded $w_i\uparrow0$ the sum or integral in that coordinate diverges by restricting all other coordinates to bounded sets of positive measure. Hence the minimum is interior.
* For the symmetric sign at $s>0$ add the barrier $-\zeta\sum_{i\le k}\log(-v_i-\log s)$, for small fixed $\zeta>0$. The same linear coercivity and boundary divergence put the minimizers in a bounded set uniformly for $0<\zeta\le1$, with interior solution for each fixed $\zeta$. The part $\Psi-\Psi_0$ is bounded below uniformly by restricting to one new unit and all other secondary coordinates in a fixed bounded region. Choose $\zeta$ with $\Psi-\Psi_0>k\zeta$. Now the gradient is $(x-u,z)$ with $u_i=\zeta/(-v_i-\log s)>0$, $\sum u_i<1$. The ordered lists $x-u,u$ have precisely the ties of $x$ by the same strict convexity argument. Round successive differences as in Parameters using multiples of $2d$ and use [harmonic multiplication](../harmonic-products/Algebra.md) on the first $k$ positive rows alone. The last of those residual entries has order $ad$, so it exceeds any following $o(ad)$ entry. The degree equality holds for the entire list. The exponential penalty in the comparison is exactly $\sum_i u_i(v_i+\log s)=-k\zeta$.

## 3. Extraction

We justify the target estimate with these parameters, restricting attention to the possibly reduced number $n$ of sites and residual upper label in the last case. All main gradient limits are interior and $n/a$ has positive limit. The calculation of [Rare](../unequal-deficits/Rare.md) applies with $N=a$, separately grouping the small $Z$ coordinates in the two alphabets. Here are the details.

Group the smaller main positive letters by comparable $U_i$ after passing to limits of all ratios. Within each such group use common scales $R$ equal to one for bounded scales and otherwise the largest $U_i$. Replace $w_i$ by $\hat w_i=R w_i/U_i$, a linear change with bounded invertible limit. Use centered Weyl shifts inside groups and $1-X_j/X_i$ between them. Include the first $k$ letters as an initial group of scale $d$. Within any group normalize the centered alternant by $R^{\binom m2}$ for $m$ letters. In a cross factor from earlier to later main positive groups, multiply by the later scale $U_j$. Its limit is $-w_j$ if $U_j\to\infty$ and $(1-e^{h_jw_j})/h_j$ otherwise. This holds also from the first group since $U_j/d\to0$. All these limits are strictly positive. The main deficits use scale one and all contraction factors have nonzero positive limits. By symmetry and the finite Hessian bounds the shifted differences at ties have size at least a constant times $1/(aR)$ in common coordinates.

The proof of [Extraction, Sections 2–3](../harmonic-products/Extraction.md) uses a pivot in the first group. With its angle $\varphi_k$ use $\tau=d\varphi_k$ modulo $2\pi$. For each other positive angle subtract $\varphi_k$, for each deficit angle add $\varphi_k$, taking principal values. The same uniform pushforward applies by the full degree equality. For exterior decay, in every secondary main exponent take the integer interval $[0,\lceil U_i\rceil]$, and for the first $k-1$ positive exponents take $[\kappa d,2\kappa d]$ with $2(k-1)\kappa<1/2$. Set all extra exponents zero. Equation (2) leaves a nonnegative exponent at the pivot since every smaller positive scale is $o(d)$. There are order $H$ modes on the box. As in [Variable scales](../unequal-deficits/Scales.md), consecutive integers on bounded axes, continuous limiting intervals on growing axes and the free angle $\tau$ give a gap away from the origin on bounded scaled angles. At a large scaled angle use the geometric sum on that axis. Each mode gives a normalized modulus bound $\exp(-c' s_a(1-\cos(\mathrm{phase})))$ for a fixed $c'>0$, yielding the $e^{-c''a}$ exterior estimate.

Locally add $\tau/d$ back to translated positive angles and subtract it from translated deficit angles before scaling. At the pivot use $\tau$ as its scaled displacement. This change and its inverse are bounded in scaled coordinates, and the extra angles are then independent arguments of $Z$. The centered phase has the required form because of (2). The logarithm is symmetric separately in extra letters of each kind. In Rare, the bounded block in each alphabet gives its own positive tableau factor, and the leading exponential for their joint extraction separates by the linear terms. Growing groups in different alphabets need no cross alternants. Contraction factors involving an extra letter tend to one. The same Gaussian and exterior estimates in Rare hold since mixed derivatives of distinct small letters cost the product of their radii in either alphabet. These facts verify the extension of that argument to both alphabets.

Consequently the normalized target exponent has the lower bound $\Psi-v\cdot x-w\cdot z$ with at most the penalty $k\zeta$ above. As in [the earlier comparison](../harmonic-products/Finite.md), replacing $b\log s_a$ by $a\log s_a$ costs $O(\log a)$ before normalization, and the reduced site count contributes the stated penalty. This strictly exceeds (3). The subsequence argument proves the claim.
