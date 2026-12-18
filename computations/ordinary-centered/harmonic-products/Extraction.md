# Extraction in a product with finitely many deficit variables

Local research draft, 15 December 2026. Use the notation of [Algebra](Algebra.md) with fixed $r\ge2$, $p\ge1$. Let $a\to\infty$, $d\to\infty$ with $d\le a$, and put
\[
              H_d=\binom{d+r-1}{r-1},\qquad
                          s_a=a/H_d\longrightarrow s\in[0,\infty).
\]
Let $n/a$ tend to a strictly positive number. Let $\alpha,\gamma$ be partitions padded to $r,p$ parts respectively, $|\alpha|-|\gamma|=nd$, with
$\alpha/(ad)\to x$, $\gamma/a\to y$. The sign $\epsilon=+1$ denotes symmetric and $\epsilon=-1$ exterior powers. Write
\[
         L_\epsilon(t)=-\epsilon\log(1-\epsilon t).
\]
The real domain for $v\in\mathbb R^r,w\in\mathbb R^p$ has $w_j<0$, and for $\epsilon=+1$ also $s e^{\max v_i}<1$. Define
\[
 \begin{split}
    \Psi_a(v,w)&=\frac1a\sum_{t\in\mathbb N^p}
                   \sum_{\substack{m\in\mathbb N^r\\ |m|=d+|t|}}
                   L_\epsilon(s_a e^{v\cdot m/d+w\cdot t}),\\
   \Psi(v,w)&=\sum_{t\in\mathbb N^p}\int_{\Delta}
                 s^{-1} L_\epsilon(s e^{v\cdot u+w\cdot t})\,du .   \tag{1}
 \end{split}
\]
The simplex $\Delta$ of $r$ parts has uniform probability measure and $\mathbb N$ includes zero. At $s=0$ interpret the last integrand as $e^{v\cdot u+w\cdot t}$.

**Proposition.** If $\nabla\Psi(v,w)=(x,y)$ at an interior real point, then
\[
      M_n^\epsilon(\alpha,\gamma)>0,\qquad
      \log M_n^\epsilon(\alpha,\gamma)+n\log s_a
         =a\big(\Psi(v,w)-v\cdot x-w\cdot y\big)+o(a).              \tag{2}
\]
This includes exact ties and ratios of successive differences tending to zero arbitrarily fast. All claims are along the specified sequences.

## 1. Real tilt and alternants

Set $X_i=e^{v_i/d}$, $Y_j=e^{w_j}$. At the extra variable $z=s_a$ recording the number of sites, the product generating $F_n^\epsilon[W_d]$ over all $n$ is
\[
        \mathcal P=\prod_{t,m}(1-\epsilon z X^mY^t)^{-\epsilon},
                             \qquad \log\mathcal P=a\Psi_a .
\]
The product converges absolutely at fixed interior parameters for large $a$. The functions $\Psi_a$ converge locally with derivatives to $\Psi$. In fact on a small fixed complex neighborhood the factors at large $|t|$ are bounded by $C s_a e^{-c|t|}$ in their logarithms, with a fixed polynomial loss for derivatives. The count of $m$ is at most $C H_d(1+|t|)^{r-1}$. For bounded $|t|$ there are local analytic log branches, including for the exterior sign when the argument exceeds one on the real locus. Riemann sums on the compositions of $d+|t|$ give (1). The Hessian of $\Psi$ is strictly positive since its quadratic form is a positive weighted integral of squares of linear forms on $(u,t)$. The supports at $t=0,e_1,\ldots,e_p$ span $\mathbb R^{r+p}$.

For $l$ letters write $\rho^{(l)}_i=(l+1-2i)/2$. Use the finite critical equations
\[
          \nabla\Psi_a(v_a,w_a)=
            ((\alpha+\rho^{(r)})/(ad),(\gamma+\rho^{(p)})/a).
\]
There are unique solutions near the limiting point converging to it by nonsingularity and local convergence with derivatives. Define
\[
       \mathcal A(Z)=\prod_{i<j}2\sinh((Z_i-Z_j)/2),\qquad
       Q_a(v,w)=d^{\binom r2}\mathcal A(v/d)\mathcal A(w)
                                     \prod_{i,j}(1-e^{v_i/d+w_j}).
\]
These functions are uniformly bounded and holomorphic on a small fixed complex neighborhood. At the real critical point $Q_a>0$ and $Q_a\ge a^{-C}$ for some fixed $C$. Indeed directions with distinct limiting parameters have separated differences. In a group of equal limits, transposing two coordinates in the gradient equations and integrating the Hessian on the connecting segment gives
\[
      v_{a,i}-v_{a,j}\asymp(\alpha_i-\alpha_j+j-i)/(ad),\qquad
      w_{a,i}-w_{a,j}\asymp(\gamma_i-\gamma_j+j-i)/a \quad (i<j)
\]
within the respective groups. The signs are positive by strict convexity and symmetry, also for separated limits by the same argument on the limiting segment. The contraction product has positive limit by $w_j<0$.

## 2. Fourier domain and its exterior

At $z=s_a$, extracting $X^{\alpha+\rho^{(r)}}Y^{\gamma+\rho^{(p)}}$ from the product $\mathcal P$ times $P(X,Y)\mathcal A(\log X)\mathcal A(\log Y)$ gives $s_a^n M_n^\epsilon$. This is the two Weyl alternants in centered form. Half powers cancel against the shifted target. Since the alternants and $P$ preserve the total degree difference, only the required site number occurs. Let $\varphi_i,\psi_j$ be the angles for $X_i,Y_j$. Use the angular coordinates
\[
        \tau=d\varphi_r,\quad \theta_i=d(\varphi_i-\varphi_r)
                  \quad(i<r),\qquad \zeta_j=\psi_j+\varphi_r ,
\]
taking principal values before the factor $d$ on differences, and taking $\tau,\zeta_j$ modulo $2\pi$. These coordinates have uniform product measure with density $d^{-(r-1)}(2\pi)^{-(r+p)}$ on the corresponding box. To see this first use $\varphi_r$ and the translated angles. The entire integrand depends on $\varphi_r$ only through multiples of $d\varphi_r$ by the degree difference. Its uniform pushforward in $\tau$ accounts for all $d$ periods.

A mode $(m,t)$ has phase $\tau+\sum_{i<r}\theta_i m_i/d+\zeta\cdot t$. Each product factor has modulus at most its real value. For $t=0$ or $e_j$ the ratio is at most
\[
                    \exp[-c s_a(1-\cos(\text{phase}))].
\]
Indeed the real monomial value is comparable to $s_a$ and bounded, separated from the pole for the symmetric sign. The estimate follows by squaring moduli in the geometric or binomial factor. On any bounded angular box away from a small neighborhood of zero, the normalized sum of $1-\cos$ over these modes is bounded below after division by $H_d$. The Riemann integral vanishes only at zero modulo the stated periods, by the simplex and the $p$ unit vectors. Endpoints at $\pm\pi$ cause no extra zeros.

If some $|\theta_i|$ exceeds a sufficiently large constant, use $t=0$ and sum the two exponents $m_i,m_r$ at fixed total. The geometric sum has modulus at most $C d/|\theta_i|$ on the whole principal domain. The remaining choices are $O(d^{r-2})$, so the total complex phase sum has modulus $\le C H_d/|\theta_i|$. These two arguments give $e^{-c'a}$ decay relative to the real product everywhere outside a fixed small neighborhood, using $s_a H_d=a$. This pays all polynomial losses from alternants and measure.

## 3. Local integral

Locally put $\theta_r=0$ and $u=(\tau\mathbf1+\theta,\zeta-\tau\mathbf1/d)$. This linear change has absolute determinant one and uniformly bounded inverse. The phase of every mode equals $u_X\cdot m/d+u_Y\cdot t$. It follows from homogeneity that the full local integral takes the standard form in these coordinates. Use a small Euclidean ball in $u$ about zero, which is contained in the above domain. With $z_0=(v_a,w_a)$ the integrand, after extracting the real exponential, the power $d^{-\binom r2}$ and the measure, is
\[
             \exp\{a(\Psi_a(z_0+i u)-\Psi_a(z_0)
                       -i\langle\nabla\Psi_a(z_0),u\rangle)\}
                                                        Q_a(z_0+i u).
\]
After $u=\xi/\sqrt a$ extract $a^{-(r+p)/2}$. Continue this centered integral in the point $z_0$ on a fixed smaller complex neighborhood of the limit. The real part of its quadratic form is uniformly positive in the Hessian, giving a Gaussian majorant on the small ball. Taylor expansion through the quadratic term inside $\|\xi\|\le a^{1/16}$ and Gaussian decay outside give
\[
       \frac{(2\pi)^{(r+p)/2} Q_a(z_0)}
              {\sqrt{\det\Psi_a''(z_0)}}+O(a^{-1/2})
\]
uniformly on the complex neighborhood. The error is alternating in coordinates within each group of equal limiting parameters. Divide by the product of their pair differences using [analytic division](../row-scales/Integration.md). Explicitly, the quotient is holomorphic as the error vanishes on each corresponding diagonal. Take a fixed complex direction with distinct entries inside each group. On a small circle in that direction from each point in a sufficiently small ball all the dividing differences are bounded away from zero. The maximum principle gives the same $O(a^{-1/2})$ bound for the quotient there. All other factors of $Q_a$ after division have nonzero limits at the real point. Thus the error is $O(a^{-1/2} Q_a(z_0))$ there.

In particular the local main term is positive and dominates the exterior. All prefactors outside the exponential have logs $O(\log a)$ by Section 1. The finite real exponent divided by $a$ tends to $\Psi(v,w)-v\cdot x-w\cdot y$. This proves (2).
