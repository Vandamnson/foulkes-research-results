# A site limit at critical mean

Local research draft, 15 December 2026. This note sets up an estimate for the transition at which a symmetric product first needs its full complement of sites. The exponent giving the largest spatial scale is now allowed to share its scale with other indices. We exclude the empty mode from the random count and sum over its possible occupancies at the end.

## 1. The regime and the choice of tilt

Keep the notation of [the two-cutoff comparison](../free-deficits/Comparison.md). In particular $b=a+q$, $0<c=o(a)$ is even and $\mu=(\alpha_2,\ldots,\alpha_r)$, $\gamma=(c^q,\beta)$ have bounded lengths. Write $p=(\mu,\gamma)$, $N=\prod_i R_i$, $R_i=1+p_i/N$ and $R_*=\max R_i$. Assume
\[
                   N\asymp a,\qquad R_*\log a=o(a).                 \tag{1}
\]
Use the subsequences, groups and active spatial tilts of [Scales, Section 3](../finite-colors/Scales.md). For clarity the main letters have limiting $h_i=\lim 1/R_i<1$, and use $V_i=e^{w_i/R_i}$. Within comparable groups use common scales $r_i$ by the bounded coordinate change there. The main equation sizes are $L_i=N$. Other active letters are in groups of comparable exponents $p_i\asymp B_g=o(N)$ with $B_g\ge a^\delta$ for a fixed $\delta>0$. Their radii are $(B_g/N)e^{w_i}$ and $L_i=B_g$, $r_i=1$. The last group in each alphabet has total size $a^{o(1)}$, with variables $W$ and partitions $\omega_U,\omega_Y$. Take limits of all logarithmic orders, so this split suffices. Zero trailing parts may be dropped. At least two main scales tend to infinity, since a unique diverging one would be comparable to $a$.

Use $W=0$ in the equations. On all active spatial exponents $m\ne0$ define
\[
       P(z,V)=\prod_{m\ne0}(1-zV^m)^{-1},\quad
       G=\log P,\quad 0<z\le1,\quad \xi=\log z .
\]
Neither a site limit nor an individual degree bound occurs in $P$. Write $w$ collectively for all active log tilt coordinates. The main limiting pressure is
\[
    \Psi_z=\int -\log(1-z e^{w\cdot t})\,d\nu(t)
\]
in the original main coordinates. Here $\nu$ is the product of Lebesgue measure on axes with $h_i=0$ and $h_i\sum_{j\ge0}\delta_{jh_i}$ on the others. Set $\zeta_i=1-h_i$. For fixed real $z$ solve
\[
                 G_w=\Lambda,\qquad
                 \Lambda_i=(p_i+\rho_i^{(g)})/r_i
\]
with the centered half-sum shifts within active groups as in Scales. On compact intervals of $z\in(0,1]$ the solution exists near the limiting one by the spatial estimates of [Free](../free-deficits/Free.md) and the triangular small-variable equations of Scales. The main limit solves $\nabla\Psi_z=\zeta$ at $w(z)$ and the ordinary small-variable derivative divided by $N$ tends to
\[
                     C(z)=z\int e^{w(z)\cdot t}\,d\nu(t).
\]
For small active letters the real radii are $p_i/(N C(z))(1+o(1))$. The scaled spatial Hessian with entries $G_{w_iw_j}/\sqrt{L_iL_j}$ is bounded above and below by positive constants as a quadratic form.

Let $k=G_\xi$ be the mean occupied count with multiplicity, and $\sigma^2=G_{\xi\xi}$ its variance, both at the solution. The limit of $k/N$ for $z\to z'\in(0,1]$ is
\[
               v(z')=\partial_{\log z'}\Psi_{z'}(w(z')),
\]
taking the partial derivative first. To justify this also at $z'=1$, put $u(m)=\sum_i m_i/R_i$. For $0<t\le1$ the number with $0<u(m)\le t$ is at most $C(tR_*+t^2N)$ by splitting according to the subset of positive coordinates. All lengths are at least $1/R_*$. At small lengths the mean contribution per mode is at most $C/u(m)$. Dyadic summation below $\delta_0$ therefore costs $O(R_*\log(2R_*)+\delta_0 N)$. Equation (1) removes the first term after normalization. At other lengths use Riemann summation and exponential tails, with the active small letters costing $o(N)$. The integral is finite at one since at least two axes are continuous.

The count on the solution curve is strictly increasing for $z<1$ by the joint Hessian Schur complement. The affine spanning of the modes gives strict positivity. As in [Scales, Section 2](../finite-colors/Scales.md), $v$ increases strictly and tends to zero as $z\downarrow0$. Choose $z=1$ if the count there is at most $b$. Otherwise choose the unique $z<1$ giving $k=b$. In particular
\[
                k\le b,\quad (1-z)(b-k)=0,\qquad z\to z_*>0 .      \tag{2}
\]
With $\rho=\lim N/a$, the limiting value is one if $\rho v(1)\le1$ and otherwise satisfies $\rho v(z_*)=1$. No rate of approach to the critical value is assumed.

## 2. Size and removal of the width bound

Let $t_m=zV^m$ and $s_m^2=t_m/(1-t_m)^2$. At the real tilts and uniformly on a small neighborhood of spatial centers with $z$ fixed,
\[
       N\lesssim \sum_m s_m^2\lesssim N\log(2R_*)+R_*^2=o(N^2).
                                                                    \tag{3}
\]
Use the preceding dyadic sum with $C/u(m)^2$ at small lengths, and a product box in the main coordinates at lengths of order one for the lower bound. We will also need comparability with the actual $\sigma^2$, even when it is much larger than $N$. For main-only modes of bounded length, $1-t_m$ is comparable to $(1-z)+u(m)$ and $t_m$ is bounded below uniformly. Modes of lengths at least one or using active small letters contribute $O(N)$ uniformly. This proves comparability. In particular $k\asymp N$ and $\sqrt N\lesssim\sigma=o(N)$.

For a cap $f=d$ or $d+q$ with $d=a-c$, forbidden modes have $u(m)\ge f/R_*$. At the real radii, including final circles of radii $a^{-1+o(1)}$, their total geometric probabilities are at most $C N e^{-\kappa f/R_*}$ by geometric summation with half the decay reserved. This beats every power of $a^{-1}$ by (1). The same bound holds with shared spatial letters only. In the site coefficients we use the exact empty-mode identity
\[
 [z^n]\,(1-z)^{-1}P(z,V)=\sum_{j=0}^{n}[z^{n-j}]P(z,V).               \tag{4}
\]
Here the occurrence of $z$ inside coefficient brackets denotes a formal variable. After multiplying by the chosen real $z^n$, these terms have additional weights $z^j\le1$. Consequently for either finite site count the absolute omitted sum is at most the preceding probability bound times the raw product at the radii, after the same multiplication. The Weyl and contraction factors from [the finite formula](../finite-colors/Scales.md) cost at most powers of $a$ on those circles. The lower bound proved in [Extraction](Extraction.md) justifies ignoring the width restriction at the stated precision.

