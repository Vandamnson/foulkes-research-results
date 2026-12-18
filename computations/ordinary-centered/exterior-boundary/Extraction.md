# The alternating factor at close rows

Continue [the phase calculation](Phases.md) with $\bar w$ in the angular coordinates, Jacobian $J$ and covariance $\Sigma$. Recall $N=a/L$. Use $x_i=\exp(-\bar w_i)$, $G=\prod_i(1-x_i)^{-1}$. Denote by $D_{\rm out}(X)$ the product $D$ of [the main proof](Theorem.md) with the within-group pairs omitted. For a group of $k$ indices numbered locally, set
\[
 H_g=k(k-1)/2,\quad \rho_i=(k+1-2i)/2,\qquad
 t_i=\frac{\mu_i+\rho_i-\bar\mu_i}{r_g\sqrt N},\qquad
 \Delta(t)=\prod_{i<j}(t_i-t_j).
\]
Use these vectors separately in each group, including singleton groups. They are bounded by [Phases, (5)](Phases.md), sum to zero and are strictly decreasing within nonsingleton groups. Write
\[
                  Y_i=r_g\sqrt N\,(\phi_i-\operatorname{avg}_g\phi).
\]
Here $Y$ denotes a real phase difference vector, separate from the formal deficit alphabet in the main proof. It depends linearly on the scaled coordinates $v$ in Phases, with bounded coefficients. Indeed the common $\bar w_i s$ cancels in each group.

Give $v$ the centered normal law with precision matrix $\Sigma$. Within each nonsingleton group the random vector $Y$ has covariance $V_g I$ on its sum-zero space, with $V_g\asymp1$. The vectors for different groups are independent. To see this, the quadratic form
\[
                     v^{\mathsf T}\Sigma v
              =\sum_u\bar\pi_u(1-\bar\pi_u)(\phi_0+u\cdot\phi)^2
\]
is invariant under group permutations of the original spatial phases. Their conjugates under the invertible change of coordinates have absolute determinant one. Thus the Gaussian law is invariant under independent permutations of the entries of each $Y$. The assertions about scalar covariance and vanishing cross covariance follow by the sum-zero condition. For uniform nondegeneracy, the map to the sum-zero space is the projection of the coordinates $r_g y_i/R_i$ with the pivot coordinate set to zero if present. This has a bounded right inverse by comparability of the scales, and [Phases, (4)](Phases.md) bounds the full covariance in both directions.

Define the common positive factor
\[
 K=e^{\mathcal F(\tau,\bar w)}
 \frac{J D_{\rm out}(x)}{(2\pi)^{(d+1)/2}\sqrt{\det\Sigma}}
 \prod_{g:k\ge2}
       \frac{\Delta(t)\,V_g^{H_g}}{(r_g\sqrt N)^{H_g}}
                         \exp(-V_g\|t\|^2/2).                     \tag{1}
\]
The factor after the exponential of $\mathcal F$ is bounded above and below by powers of $a$. Indeed all within-group gaps of $t$ are at least $1/(r_g\sqrt N)$ and the outside pairs satisfy $\min(R_i,R_j)\sqrt N\,|\bar w_j-\bar w_i|\to\infty$. The singleton factors are bounded below by a multiple of $\min(1,L/R_i)$.

## 1. Claim

In (4) of [the theorem](Theorem.md) put $h=n_*+r-n$, $v_0=|\sigma|+|\eta|$. For $h=0$, or for any of these fixed $h$ if $L\le\log^2 a$, the absolute value of that term is at most
\[
              C K e^{-h\tau} G^{v_0-r}\exp(r\bar w_d).             \tag{2}
\]
For $r=0$ under the same hypotheses its value is
\[
                  (1+o(1)) K e^{-h\tau}G^{v_0}D_\sigma D_\eta.     \tag{3}
\]
In all cases the absolute upper bound (2) holds with an additional factor $a^C$ by taking absolute values at the prescribed radii, using [Tilt, Section 4](Tilt.md), (7) of the theorem, $|D(X)|\le 2^{d(d+1)/2}$ and the polynomial comparison after (1).

## 2. Symmetrizing the small differences

Use the angular integral at $e^\tau,x$. The product $P_f$ at the real center times the real coefficient factor gives $e^{\mathcal F(\tau,\bar w)-h\tau}$. For $P_{f+q}$ include the symmetric factor from [Tilt, Section 4](Tilt.md), which is uniformly $1+o(1)$. Symmetrize the original integral on the torus **before** changing the angular coordinates. The radii agree within groups. All factors except the internal Weyl factors and the spatial coefficient exponential are invariant.

Within a group the symmetrized product of the internal factors and $e^{-i\mu\cdot\phi}$ is exactly
\[
 e^{-i\bar\mu\cdot\phi}
 \frac{1}{k!}\prod_{i<j} 2i\sin((\phi_i-\phi_j)/2)
                                      \det[e^{-i Y_i t_j}]_{i,j}. \tag{4}
\]
This follows by separating the phases $e^{-i\rho\cdot\phi}$ in the Weyl factors, then antisymmetrizing. The imaginary unit in $2i$ and the exponentials is distinct from the indices. The entire expression is periodic in each phase, so the lifted domain of Phases is legitimate even if the individual half phases have different periods.

Divide the part after the exponential in (4) by $\Delta(t)/(r_g\sqrt N)^{H_g}$. It is bounded by a polynomial in $\|v\|$ uniformly on the full domain, and on compact sets differs by $o(1)$ from
\[
                \frac{i^{H_g}\Delta(Y)}{k!}
                             \frac{\det[e^{-i Y_i t_j}]}{\Delta(t)}.   \tag{5}
\]
Indeed $2|\sin(x/2)|\le|x|$, and the determinant is alternating in $t$. Divide it successively by the linear differences on a fixed real box containing all $t$. For each factor use integration of a partial derivative from the diagonal. The quotient continues to vanish on every other required diagonal by continuity from distinct entries. Each needed derivative of the original determinant is bounded by a polynomial in $\|Y\|$ there. This controls the quotient uniformly even at collisions.

The outside factors divided by $D_{\rm out}(x)$ also have polynomial bounds in $\|v\|$ and tend to one on compact sets. For a singleton use
\[
          \frac{e^{-\bar w_i}}{1-e^{-\bar w_i}}|\phi_i|
                  \le |\phi_i|/\bar w_i=O(\|v\|/\sqrt N).
\]
For an outside pair replace $\bar w_i$ by the positive difference $\bar w_j-\bar w_i$ and the phase by $\phi_j-\phi_i$. The shear part of this ratio is bounded by $|s|/\sqrt N$, and the other part is $O(\|v\|)/(\min(R_i,R_j)\sqrt N\,|\bar w_j-\bar w_i|)$. This proves the assertions.

## 3. Marked factors and integration

For $B_{F,\eta,r}$ use the absolute bound (7) of the main proof. At $r=0$ we also have on compact phase sets
\[
                 B_{F,\eta,0}(X)/G^{v_0}=D_\sigma D_\eta+o(1).
\]
In fact $E_{F\pm1}(X)/G\to1$ by the singleton estimate and a geometric tail bound. The omitted sum at positive radii is at most $2^d G\exp(-\kappa L a/R)$ by reserving half of each exponent. For each higher power sum of the monomial alphabet the absolute value is at most $G$. Thus in a Schur function of fixed size on that alphabet only the term with all powers one survives after normalization by $G$ per box. Its coefficient is $f^\eta/|\eta|!$ for the transposed label too, by the permutation character formula and invariance of the tableau count under transpose. Apply (6) of the main proof. This uses $G\to\infty$.

After (4) the remaining prescribed spatial slope is $\bar\mu$. The remaining linear phase after centering the Bernoulli factors tends to one on compact sets by [Phases, Section 3](Phases.md) under the hypotheses on $h$. Use (3) and (4) of Phases for the transform and its tails. After removing all the explicit factors above, the integral is bounded uniformly. This proves (2), since $V_g^{H_g}e^{-V_g\|t\|^2/2}$ is bounded above and away from zero. At $r=0$ the error in replacing the normalized integrand by its Gaussian expression tends to zero in integral. This follows by first restricting to a fixed ball, then using the uniform polynomial bounds and (4) of Phases outside the ball. No convergence of the finite covariance matrices or scaled differences is needed.

It remains to integrate (5). For a centered Gaussian $Y$ on the sum-zero space with covariance $V I$ there and $t$ in that space,
\[
 \mathbb E\left[i^{H_g}\Delta(Y)e^{-iY\cdot t}\right]
                 =V^{H_g}\Delta(t)\exp(-V\|t\|^2/2).
\]
One may add an independent normal in the common direction so that the ambient covariance is $V I$, since neither factor changes. Differentiate the Gaussian transform with $(-1)^{H_g}\Delta(\partial_t)$. The polynomial multiplying the transform has the indicated top term, and all lower degrees vanish since an alternating polynomial is divisible by $\Delta$. In the determinant expansion of (5) the $k!$ transforms agree after the permutation signs, and the factor $\Delta(t)$ cancels. The resulting positive expectations multiply by independence. Restoring the Gaussian integral and the Fourier normalization gives (1) and (3).
