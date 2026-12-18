# Cumulative count and the two alternants

Use [Tilt](Tilt.md) and a convergent subsequence of [the joint limit](Limit.md). The spatial position of the limiting density $g$ is written first. Choose all active spatial radii $V_0$ and $z$ as in Tilt. Let $p_0$ denote the active exponents and $d_0$ their number. Write $P_{\rm act}$ for the real multiplier (3) of [Scales](../finite-colors/Scales.md) restricted to active letters, with uncentered Weyl factors. Define
\[
 \begin{split}
      D_0&= z \prod_{i\ {\rm active}}(1-V_{0,i})^{-1}
                          \sim N C(z_*),\\
      \mathcal T(\omega)&= D_0^{|\omega|} f^\omega/|\omega|!,\\
      Q&=\min(1,1/(\sigma(1-z))),\\
      F_n&=\frac1{\sigma}\sum_{j=0}^{n}z^j
                         g\left(0,\frac{n-j-k}{\sigma}\right).
 \end{split}
\]
Use $Q=1$ at $z=1$ and $\mathcal T(\varnothing)=1$. Here $D_0$ is the derivative in a final variable of the nonempty raw logarithm with degree bound removed. Its asymptotic follows by geometric summation at the limiting radii.

**Claim.** At $n=b$ the target has the estimate
\[
  P(z,V_0)z^{-n} V_0^{-p_0}\,P_{\rm act}
       \left(\prod_{i=1}^{d_0}\frac1{r_i\sqrt{L_i}}\right)
       \mathcal T(\omega_U)\mathcal T(\omega_Y)
                   \left(F_n+o(Q)\right).                          \tag{1}
\]
Here $F_b\asymp Q$, and $F_a/F_b\to1$. When the deficits are all final, the source has the same estimate at $n=a$ using its own final deficit partition and the target tilt. The displayed expression is a multiplicity asymptotic, not a positive formula for each summand after the two alternants.

## 1. Smoothing the count inversion

For the centered characteristic function $\Phi_w$ of [Limit](Limit.md) integrate in the spatial phases $h$ and site phase $y$, using the scaling and domains there. Multiply by $e^{-ity}$ and use Fourier normalization $(2\pi)^{-d_0-1}$. Insert smooth even cutoffs equal to one on $|h_i|\le\log^2 a$ and on $|y|\le\pi\sigma/2$, vanishing outside twice those spatial intervals and $|y|<3\pi\sigma/4$, respectively. Choose the same spatial cutoff on every axis. The lost absolute integral is smaller than any inverse power of $a$ by (1)–(2) of Limit, since $\sigma\gtrsim\sqrt a$. The same is true with any fixed real center derivatives. Write $I_w(t)$ for this transform. Integration by parts in $y$ under these cutoffs gives, for all fixed $M$ and derivative orders $\alpha$,
\[
               |\partial_w^\alpha I_w(t)|
                           \le C_{M,\alpha}(1+|t|)^{-M}.            \tag{2}
\]
All derivatives use recentering at the varying real spatial point and keep $t$ fixed. The estimate follows from the derivative bounds of Limit. At the actual point the transform converges uniformly on compact $t$ sets to $g(0,t)$ by the characteristic function convergence and dominated tails. In particular $g(0,t)$ has all polynomial orders of decay.

The sum of $(1+|t|)^{-2}$ at $t=(n-j-k)/\sigma$, weighted by $z^j/\sigma$ for $0\le j\le n$, is $O(Q)$. Bound first by the geometric sum and then by summing on the mesh of size $1/\sigma$ without weights. The same reasoning with one more power makes the tails uniformly small after division by $Q$. Thus replacing $I_w$ by the limiting density at the actual point after this summation costs $o(Q)$.

For $z<1$ the target has $k=b$. The contribution to $F_b$ from $0\le j\le\varepsilon\sigma$ gives a lower bound comparable with $Q$ by positivity near zero, and the upper bound follows from the decay. If $z=1$, $b-k\ge0$ and $k/\sigma\to\infty$, so one can sum on $-\varepsilon\le(b-j-k)/\sigma\le0$ for the lower bound. Changing $n$ by $-q$ moves all positions by $-q/\sigma$ and drops a bounded number of terms at the far end, where $k/\sigma\to\infty$. Uniform continuity on compact sets and the same tail bound prove $F_a/F_b\to1$.

## 2. Final letters

Take positive final parts only and use radii $W_{0,i}=\omega_i/D_0$ of size $a^{-1+o(1)}$. In each alphabet retain the full final Weyl factor. The real monomial majorant $W_0^{-\omega}e^{D_0\sum W_{0,i}}$ is at most $a^{o(1)}$ times the product of the two $\mathcal T$ factors by Stirling and the fixed-length hook formula, as in [the conditioned calculation](../finite-colors/Inversion.md). Each factor involving a final and an active variable, or a singleton or contraction involving a final variable, is $1+O(a^{-\delta_0})$ for a fixed $\delta_0>0$. This uses the positive logarithmic orders of the active small parts.

The additional log product at the angularly displaced point is
\[
                 D(w,h,y)\sum_i W_i+O(a^{-1+o(1)}),
 \qquad D(w,h,y)=ze^{iy/\sigma}
       \prod_i(1-V_i(w)e^{ih_i/(r_i\sqrt{L_i})})^{-1}.
\]
Indeed all modes using final letters are away from their poles and fixed ordinary derivatives have size $O(N)$ on a small polydisc, by geometric summation. This estimate and its fixed spatial center and $y$ derivatives hold on the cutoff region. At zero phases denote $D(w,0,0)$ by $D(w)$. Replacing $D(w,h,y)$ by $D(w)$ in the exponential costs a relative power saving after multiplication by the centered phase and integration. Here are details of the uniformity needed for (2). On the region of integration,
\[
  |\partial_w^\alpha (D(w,h,y)-D(w))|
     \le C_\alpha N\left(\frac{\|h\|}{\sqrt{\min_i L_i}}+
                                                 \frac{|y|}{\sigma}\right).
\]
Fixed positive $y$ derivatives have bound $C_\alpha N/\sigma$ by the explicit formula. At real center $|D(w,h,y)|\le D(w)$. Interpolate along the segment between the two values inside the exponential. On the final circles all such exponentials are bounded by $e^{D(w)\sum W_{0,i}}$. Derivatives of fixed order add at most subpower factors and polynomial factors in the phases. Restrict the center neighborhood to radius $a^{-o(1)}$ small enough that $(D(w)-D_0)\sum W_{0,i}=O(1)$. It follows that the error after extracting the final letters, relative to $\mathcal T(\omega_U)\mathcal T(\omega_Y)$ at the actual radii, obeys (2) with an additional factor $a^{-\delta_1}$ for some $\delta_1>0$. This includes any prescribed finite list of derivative orders, using (2) of Limit and integration by parts. The linear exponential at $D(w)$ gives the two tableau factors exactly at the center by Pieri. The variation of these factors is common to indices in each tied active group. Normalize by the actual tableau factors during continuation.

## 3. Active Weyl factors

Center the within-group factors using $\rho_i^{(g)}$ as in Tilt. Multiply each such main pair by its common $r_i$, each cross-group pair with later index main by the later common scale, and main singletons by their common scales. The normalized active amplitude and all fixed derivatives in real tilt coordinates are bounded locally, with nonzero limits after dividing by the within-group differences at limiting ties. This follows from $1-e^v\sim-v$, separation of scales between groups and the strictly negative main tilts. All deficits are small, so mixed factors involving them tend to one. The shifted differences have positive sign by symmetry and positive Hessian along the segment between a point and its transposition. At ties in the same group the normalized slope difference is at least $1/(N r_i)$ for main letters, $1/B_g$ for active small letters. These give polynomial lower bounds for the finite differences by the uniform upper Hessian bound. For separated tilts use the limiting equations.

The angular amplitude differs from its centered value by $O(\|h\|/\sqrt{\min L_i})$ with the same bound on fixed real tilt derivatives. After restoring the active spatial linear terms this is the amplitude against $\Phi_w$ at the actual center. When varying $w$ use the centered characteristic function with its own spatial and site means, and hold the offset $t=(n-j-k)/\sigma$ fixed at its **actual** value in the transform. This defines a smooth continuation of the normalized integral at the actual point, without differentiating an integer cutoff. The continuation is alternating in the center entries in each tied group. Indeed the means transform equivariantly and the cutoff domains, $t$, $z$, $\sigma$ and shifts of the final circles respect permutations. Centered shifts have been absorbed in the prescribed slopes at the actual center, and no fixed nonsymmetric slope is used in the continuation.

Replace the active amplitude by its central value and make the final-letter replacement from Section 2. The resulting error is alternating and its fixed spatial center derivatives obey (2) with the extra power saving. Summation over $j$ with the factors $z^j/\sigma$ preserves this with a factor $O(Q)$. At the actual point divide this error by all small differences. We give the real-variable justification since only real derivatives were used. Let the available real neighborhood have radius $r_a=a^{-o(1)}$. In each tied group of at most $d_0$ indices, link indices within $r_a/(100(d_0+1)^2)$ at the actual point. Each resulting component lies in an interval of diameter at most $r_a/(100(d_0+1))$. Use a common interval for all coordinates in each component, with slightly enlarged radius, so the product stays in the neighborhood. For a smooth function vanishing at $x_i=x_j$, divide by $x_i-x_j$ by integrating its $i$-th partial derivative along the segment from $x_i=x_j$ to its given value. This loses one derivative and bounds every lower derivative on the same product intervals. After each division the quotient continues to vanish on all remaining diagonals, by continuity from their dense open subsets. Iterate for every internal pair. Across components the factors to divide out at the actual point cost only $a^{o(1)}$. This proves that the error divided by the normalized central active amplitude is $o(Q)$.

Finally restore original Weyl factors and the ordinary exponents. Spatial angular densities give $\prod_i (r_i\sqrt{L_i})^{-1}$, the site density is $1/\sigma$ and the Fourier constants were included in $I_w$. Summation of the empty slots gives the weights $z^j$ from [Tilt, (4)](Tilt.md). The discarded absolute errors were superpolynomial, and the central comparison has at most polynomial losses since $Q\ge 1/(1+\sigma)$ and the real Weyl differences have the bounds above. This proves (1), including the assertion for the source when all deficits are final. In that case the active nonempty product is exactly the same after removal of the two width caps.

