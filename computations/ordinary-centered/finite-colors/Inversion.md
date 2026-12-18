# Inverting the two site calculations

Use [Scales](Scales.md) and [Sites](Sites.md), with target parameters throughout. We give details to justify relative errors at close weights. Denote the active spatial radii by $V_0$ and their ordinary unshifted exponents by $p_0$. Write $P_{\rm act}$ for (3) of Scales restricted to active letters, evaluated at these radii, with the within-group pairs in their **original** form $1-V_j/V_i$. Use the actual real site quantities $E,J$ of Sites for the case in question.

The set $I$ of integration coordinates consists of the active tilt coordinates, plus the site variable only in the joint calculation. Set $r_i$ equal to the common scale for a main variable and one otherwise. Define
\[
   \mathcal B =
       e^E V_0^{-p_0}
       \frac{P_{\rm act}}{\sqrt{\det J}}
          \prod_{i\in I}\frac{1}{r_i\sqrt{2\pi L_i}} .              \tag{1}
\]
The original monomial shifts are accounted for by using the uncentered value of $P_{\rm act}$ here. If the final partitions are $\omega_U,\omega_Y$ define
\[
       \mathcal T_\sigma(\omega)=\sigma^{|\omega|}
                                   f^\omega/|\omega|!,
           \qquad  \mathcal T_\sigma(\varnothing)=1 .
\]
In each case $\sigma$ is the ordinary derivative at zero of the raw log product in one final variable at the actual parameters, with all final letters zero. In the conditioned calculation use the colored log product since every such mode is colored. It is common to letters of one alphabet. Explicitly the derivative is $e^\xi$ times the sum of active monomials at degree difference at most $d-1$ for a final positive and $d+1$ for a final deficit. Thus $\sigma_U/N,\sigma_Y/N\to C_*$ by Scales. Unused alphabet factors can be omitted.

**Extraction.** The target satisfies
\[
         T=(1+o(1))\mathcal B\,\mathcal T_{\sigma_U}(\omega_U)
                                   \mathcal T_{\sigma_Y}(\omega_Y). \tag{2}
\]
If all deficits are final, the source satisfies the same estimate with its own final deficit partition, the same target factors in (1), and a multiplier $z_*^q$. We prove this under the hypothesis (1) of Scales. The proof will also show that the right side of (2) is positive and bounded below by $e^E V_0^{-p_0}W_0^{-\omega}e^{\sigma\cdot W_0}a^{-C}$ on the final radii below. In this notation concatenate the two final lists, and repeat the corresponding $\sigma$ on each letter.

## 1. Preliminary bounds

Pass to the subsequences of Scales. Drop trailing zero parts in the final groups. For each positive final part $\omega_i$ use radius $W_{0,i}=\omega_i/\sigma_i$, of size $a^{-1+o(1)}$. Write $W_0^{-\omega}=\prod W_{0,i}^{-\omega_i}$. On these circles the log product has expansion, before any spatial angle integration,
\[
          G(W)=G(0)+\sum_i \sigma_i W_i+ O(a^{-1+o(1)}),             \tag{3}
\]
where $\sigma_i$ is evaluated at the current active variables, and $G$ means $G$ or $K$ as appropriate. This follows from a uniform $O(N)$ bound on the log increment on a fixed small polydisc, by summation over the nonzero final powers. Derivatives of any fixed order in active spatial parameters or site log variable satisfy the same bounds up to $a^{o(1)}$. The final Weyl factors within each alphabet are kept intact. Other factors of (3) of Scales involving final variables are $1+O(a^{-\delta_1})$ locally for some fixed $\delta_1>0$, since every active small part grows at least as a positive power. The integral of the linear exponential with the two final Weyl factors gives precisely the two factors $\mathcal T$ by one-box Pieri. Its modulus bound without signs on those circles costs a factor $a^{o(1)}$ relative to these values. Indeed Stirling and the fixed-length hook formula bound
\[
   \frac{W_0^{-\omega}e^{\sigma\cdot W_0}}
          {\mathcal T_{\sigma_U}(\omega_U)\mathcal T_{\sigma_Y}(\omega_Y)}
       \le (2+|\omega|)^{C},
\]
and the final Weyl factors themselves cost at most a constant at the ordered radii. This handles also final partitions with ties. At a different cap shifted by $q$, the change of each $\sigma_i$ is $o(1)$ by the shell bound of Scales with the one shifted unit. Hence the powers in the final factors have ratio tending to one.

In active angular coordinates let $h_i=\sqrt{L_i}\theta_i$ where $\theta_i$ is the imaginary tilt displacement, equal to $r_i$ times the principal angle on each spatial coordinate. With $J$ as in Sites, $J\ge c_0\,{\rm Id}$ and $\|J\|=a^{o(1)}$ for a fixed $c_0>0$. The smallest $L_i$ is at least $a^\delta$ for some $\delta>0$. All fixed derivatives of the phase at unscaled active parameters are bounded by $Na^{o(1)}$ with a factor $B_g/N$ for each distinct active small index differentiated. For $L$ of Sites the spatial derivatives involve only $x$, with the stated estimates by its Gaussian product. Thus on $|h_i|\le R_0=\log^2 a$ the centered phase is
\[
                       -h^\top J h/2+O(a^{-\delta_2})              \tag{4}
\]
for a fixed $\delta_2>0$, uniformly also on a complex tilt neighborhood of radius $a^{-o(1)}$, decreasing the radius as needed. For example a third derivative after rescaling costs at most $a^{o(1)}/\sqrt{\min_i L_i}$. Centering always uses the actual gradients at the continued point.

## 2. The joint integral

Use the complete product and site angle with $\xi$ in the first case of Sites. Outside the local box in (4), the normalized raw modulus is $O_M(a^{-M})$ for every fixed $M$, uniformly in final angles. Here and below normalization before the spatial inverse powers includes $e^E e^{\sigma\cdot W_0}$. For details, each selected geometric factor of real monomial radius $t<1$ gives a ratio at most $\exp(-c t(1-\cos\phi))$ at phase $\phi$, by the formula for its squared modulus. Use the main exponent box of Sites, including zero, and then the same box with a unit in each active small position separately. For the main box the loss in the exponent is at least
\[
                 c N\min(1,|\theta_{\rm main}|^2+\theta_\xi^2).
\]
Near zero this is the affine Gram bound. Away from zero use the consecutive interval and geometric sum argument of [Free, Section 2](../free-deficits/Free.md), with the constant phase included. The shifted boxes together with the first also force a loss of at least $c\sum_{i\ {\rm active\ small}} L_i\theta_i^2$. Indeed the two phases differ by the small angle, and $|1-e^{it}|^2$ is bounded by twice the sum of the two corresponding squared phase differences. The finitely many uses of the main box can be given fixed fractions of its weight. The same estimates apply with the shifted cap for the source. The remaining factors are bounded by their real values and (3) at the real point. All powers lost from (3) of Scales and measures are polynomial, since radii and real differences used below are bounded below by inverse powers of $a$.

On the local box (3) can use the central values of its $\sigma_i$, with power-saving error in the exponent, by its derivative estimates and the lower bound on active sizes. In the source calculation keep the analytic multiplier (2) of Sites intact, with limiting value $z_*^q$ at the real saddle. This multiplier and fixed derivatives are bounded by $a^{o(1)}$ on the indicated neighborhoods. We finish the local calculation in Section 4.

## 3. The conditioned integral

There is no site angle in $I$ in this case. We give an explicit replacement for the Gaussian binomial that is accurate through any prescribed polynomial order **in the integral**, while allowing the mean count $s$ in (3) of Sites to be zero. In the following estimates a superscript $e$ denotes the target or, when its deficits are all final, the source. Use $n_e,f_e$ for the corresponding bounds. Tildes on spatial functions indicate angular displacements, and final letters are included in $K^e$ unless set to zero.

The exact unmultiplied expression at given spatial angles is
\[
     \sum_{j=0}^{n_e} \exp(\widetilde L^e(j)-j\xi)\, c_j,\qquad
      c_j=e^{j\xi}[z^j]\exp(\widetilde K^e(\log z)).                  \tag{5}
\]
The coefficient notation refers to the geometric product in $z$. Absolute values of $c_j$ are bounded by their evaluations at positive radii. In this positive majorant the total is at most $\exp(K(\xi)+\sigma\cdot W_0+o(1))$, and its mean count is $s+O(a^{o(1)})$ by (3) and the shell bound. Its log second derivative in $\xi$ is $O(N\log^C a)$ on $|\Delta\xi|\le N^{-1/2}$ by the colored derivative estimates of Scales. Hence a shift $\pm N^{-1/2}$ discards $|j-s|>\sqrt N\log^P a$ at cost $O_M(a^{-M})$ relative to the majorant for any $M$, for one sufficiently large fixed $P>C+3$. The conclusion remains true with any fixed polynomial weight in $j,a$, by the same bound with half of the shift reserved. For the Gaussian binomial, positivity gives the real bound at each integer and concavity bounds its tilted value by $\exp(L(s)-s\xi+o(1))$ using (5) of Sites. This proves the tail assertion for the whole expression.

First discard $|h_1|>\log^2 a$ for the $x$ angle. On the retained count range $n_e-j\ge\delta a$. Relative to its real value the Gaussian binomial has modulus at most
\[
                          \exp(-c A\min(1,\theta_1^2)).
\]
Indeed for the denominator use the interval of consecutive exponents $[A,2A]$ with integer endpoints rounded inward. The sum of $1-\cos$ gives the stated lower bound by the local quadratic estimate, the continuous interval limit and the geometric sum outside bounded scaled angles. The numerator changes the log modulus by at most $O(Aa^{-\kappa}\min(1,\theta_1^2))$, by its small log series and the second derivative bound near zero. Here $A/N\gtrsim1/\log a$, giving the required superpolynomial exterior estimate.

Keep now $|h_1|\le\log^2 a$ with other angles arbitrary. For $y=(j-s)/\sqrt N$ introduce
\[
  Q(y)=\exp\left(\widetilde L^e(s+\sqrt N y)
                   -\widetilde L^e(s)-\sqrt N y\,\xi\right).
\]
On a complex disk $|y|\le a^{\kappa'}$ this is bounded by two for some fixed $\kappa'>0$. In fact
$\sqrt N(\widetilde L^e_j(s)-\xi)=O(a^{-\kappa_1})$ and $N\widetilde L^e_{jj}=O(a^{-\kappa_1})$ there for some $\kappa_1>0$. For the first estimate use $L_j(s)=\xi$ at the real center, the $x$ displacement $O(\log^2 a/\sqrt N)$, and the $O(a^{-\kappa})$ difference of $L^e-L$ differentiated in $j/N$. For the second use the numerator estimates of Sites. Take $\kappa'$ small compared to $\kappa_1$. Consequently the Taylor polynomial of $Q$ through a sufficiently large fixed order $J_0$ has error $O(a^{-M})$ on $|y|\le\log^P a$, for any specified $M$. Its positive-order coefficients are $O(a^{-k\kappa'})$ at order $k$ by Cauchy.

Replace $Q$ by this polynomial in (5), then extend the sum on $j$ to infinity. The tail and Taylor errors are $O_M(a^{-M})$ relative to the real normalization. In this step $|\exp(\widetilde L^e(s))|\le\exp(L(s)+o(1))$ at the real tilt with the allowed $x$ angles. This follows from the same denominator and numerator estimates as above, which apply directly to the logarithmic series for real central $s$, including nonintegral $s$. Writing $q_k$ for the Taylor coefficients, the resulting expression is
\[
 e^{\widetilde L^e(s)-s\xi+\widetilde K^e(\xi)}
      \sum_{k=0}^{J_0} q_k N^{-k/2}
        e^{-\widetilde K^e(\xi)}
           (\partial_\xi-s)^k e^{\widetilde K^e(\xi)} .             \tag{6}
\]
In this derivative $s$ is constant. The sum in (6) costs at most a fixed power of $a$ at arbitrary remaining angles. This uses the bounds on all fixed derivatives of the colored log series by absolute summation.

The exponential in (6) suppresses all remaining exterior angles. The denominator of the Gaussian binomial still controls $x$. The colored modes at the **fixed** site phase zero control the other active variables. To see the latter assertion, use the whole main box including the axis of zero color for the phase estimate, and the unit translates for the active small angles as in Section 2. The missing axis $0\le i\le\lceil A\rceil$ costs at most $C A\min(1,\theta_1^2)$ in the sum of phase losses, which is controlled by the Gaussian denominator. Equivalently one may apply the full-box lower bound with a sufficiently small constant so that the axis contribution is paid by half of the Gaussian loss. The empty phase is zero. This proves negligibility outside $|h_i|\le\log^2 a$ for every active index. In particular this reasoning works if only one color has a growing but sublinear exponent.

On the local box the sum in (6) is $1+O(a^{-\kappa_2})$ for some $\kappa_2>0$. Indeed
\[
              \partial_\xi\widetilde K^e-s=O(\sqrt N\,a^{o(1)})
\]
by the differentiated spatial bounds, (3) and (3) of Sites. Each higher fixed derivative is $O(Na^{o(1)})$. Thus the normalized moment at each fixed order is $a^{o(1)}$ by expanding derivatives of the exponential. The coefficients $q_k$ with $k>0$ pay this cost. The statement holds holomorphically as a function of the spatial center in a neighborhood of radius $a^{-o(1)}$, using there $s(w),\xi(w)$ from Sites. All derivative estimates on $L,K$ used here still hold and the two equations defining $s,\xi$ hold identically. The earlier arbitrary-order approximation of the finite sum is needed only at the real center. No cutoff depending on a complex $s$ is used.

Thus in the local exponential use $L(s)+K(\xi)$ with $s,\xi$ fixed during angular displacement. Its centered phase is (4) since the spatial gradient is $\Lambda$ at the real solution. The replacement of $L^e,K^e$ by target values at zero final letters costs $O(a^{-\kappa_3})$ in the exponent with derivatives on the indicated neighborhoods. The final contribution is again (3). This completes the reduction of the conditioned case.

## 4. Local integration and division at ties

Here are the normalizations in more detail. Within an active group replace the original pair factor by $2\sinh((\log V_i-\log V_j)/2)$, with the half-sum shift on the linear term. Multiply each such main pair by its common scale, and a cross-group Weyl factor with later main index by the scale of that later group. Multiply each main singleton factor $1-U_i$ by its group scale. No deficit is main here. These scalar factors are all between one and $a^{O(1)}$. After normalization all amplitude functions are uniformly bounded locally with derivatives in the active coordinates. Across main groups the normalized limits are strictly positive by scale separation and the negative limiting tilts. Factors involving an active small index in a different scale or a final index tend to one except for within-final Weyl factors, already kept. The contractions $1-U_iY_j$ tend to one. Within a group a normalized pair vanishes only at equal limiting tilts, and after dividing by the tilt difference its limit is strictly positive.

The finite real tilt differences at ties are bounded below by inverse powers of $a$ and have the sign of the shifted slope differences. For a main pair the latter after normalization are at least $1/(N r_i)$ and for an active small pair at least $1/B_g$. Subtract two gradient equations and integrate the corresponding Hessian along the segment joining the real tilt to its transposition. The Hessian on that direction after scaling is bounded above and below by positive constants at coinciding limits. In the conditioned case $s,\xi$ may be held fixed, since they are invariant under the transposition and the spatial gradient is taken at fixed $s,\xi$. The long $x$ coordinate lies in a group by itself. For separated limits the sign follows as well by strict convexity of the limiting spatial objective in each group. This proves positivity of the real factor in (1) and the polynomial lower bound used in discarding errors before localization.

We spell out the relative error argument. Use a product box $|h_i|\le\log^2 a$ and recenter the exponent by its value and gradient at a variable complex critical center, treating the gradient as a function of the center. The latter agrees with the desired shifted exponents at the real solution. In the joint case vary also the site coordinate if needed. In the conditioned case use the holomorphic $s(w),\xi(w)$ in the coefficients of (6), held fixed within each angular integration. After extracting the real powers and normalizations, compare the resulting holomorphic local integral to the Gaussian with the amplitude at its center and the two linear final-letter coefficient extractions. Continue the latter using the center-dependent $\sigma_i$. Keep the multiplier (2) of Sites at its central value in the joint source calculation. Permuting center coordinates in a tied active group permutes the corresponding integration axes and the gradient, and changes the sign of the centered alternant. All other factors, including (6)'s normalized moment sum and the domain, respect these permutations. The error in the indicated comparison is alternating in every such group.

Before dividing by the differences this error is $O(a^{-\delta_3})$ for some fixed $\delta_3>0$, relative to the final-letter factors, uniformly on a complex polydisc of radius $a^{-o(1)}$. Indeed (3), (4), (6) in their respective cases and the bounded amplitude derivatives give a power saving on the box. The complement for the Gaussian has arbitrary polynomial decay by the real-part bound on $J$. The final circles cost $a^{o(1)}$ as proved in Section 1. To retain that bound while continuing the center, shrink the radius by a subpower factor if necessary, so the change in each $\sigma_i W_{0,i}$ is bounded, using $|\omega|+1=a^{o(1)}$. The final analytic coefficient factors stay within fixed multiples of their real sizes on this smaller polydisc. A branch of $\sqrt{\det J}$ is chosen from the real locus using positive real part of the quadratic form.

For clarity, a neighborhood centered at the actual tilt need not include every transposition of a pair of slowly converging tilts. Let the available radius be $r_a=a^{-o(1)}$. Within each limiting tie group link positions whose actual difference is below $r_a/(100k^2)$, with $k$ the total number of coordinates plus one. The resulting components have diameter less than $r_a/(100k)$. Differences between components cost only subpower factors. On a neighborhood containing permutations within these components the error is holomorphic and alternating. It vanishes on each internal diagonal and is divisible by the product of internal differences, by repeated holomorphic division. To bound the quotient at the center, vary the center by one complex scalar times a vector with distinct integer entries from $1$ to $k$. On the circle of radius $r_a/(4k)$ all internal differences have modulus at least $r_a/(5k)$. The maximum principle bounds the quotient at the actual center with only a factor $a^{o(1)}$. The divided real main term is bounded below by $a^{-o(1)}$ after normalization, since only differences between components can still be small and $\|J\|=a^{o(1)}$. Hence the local error is relative $o(1)$. This argument requires no lower bound by a fixed constant on the gaps between distinct parts.

Restoring the angular densities, scale factors and inverse powers gives (1)–(2). The arbitrary polynomial errors in Section 3 can be taken smaller than the initial polynomial lower bound, including measures and the final-circle estimates. All normalized determinants and the Weyl factors cost at most fixed powers of $a$, so the last lower bound following (2) holds as well.

