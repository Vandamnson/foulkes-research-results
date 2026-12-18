# Extraction when the number of sites is reduced

Local research draft, 15 December 2026. Continue with the symmetric power and the notation in [Algebra](Algebra.md), at fixed $r\ge2$ and $p\ge1$. Suppose $d\ge0$ is integral and $(d+1)^{r-1}=o(a)$. Fix a constant $C>1$ and solve
\[
        L^{p+1}(d+L)^{r-1}=Ca,\qquad D=d+L,\qquad N=a/L.
\]
The unique positive solution has $L\to\infty$, $L\le(Ca)^{1/(r+p)}$, $D=o(a)$ and
$L^pD^{r-1}=CN$. We will choose $C$ sufficiently large but fixed.

Let $n/N\to1$, $|\tilde\alpha|-|\tilde\gamma|=nd$, and take subsequences with
\[
       d/D\to\sigma\in[0,1],\qquad \tilde\gamma/a\to y,\qquad
                 \tilde\alpha/|\tilde\alpha|\to x.
\]
All parts of $x,y$ are strictly positive. In particular
\[
      \tilde\alpha/(ND)\to X_*=(\sigma+(1-\sigma)|y|)x .
\]
Both labels are partitions. We allow equal parts.

**Proposition.** If $(x,y)$ lies in a fixed compact subset of the indicated positive region, then for all sufficiently large choices of $C$ the coefficient satisfies
\[
           \log M_n^+(\tilde\alpha,\tilde\gamma)
              = N\big(\Phi(h,v,w)-h-v\cdot X_*-w\cdot y+\log C\big)
                                                        +o(N),     \tag{1}
\]
where the point and the integral below are determined by $C,\sigma,x,y$. The quantity in parentheses is bounded below by a strictly positive constant. The choice of $C$ is uniform in $\sigma$, including the two endpoints.

## 1. Limiting pressure and parameters

Use variables $z=e^h/C$ for site number, $X_i=e^{v_i/D}$, $Y_j=e^{w_j/L}$. Impose $\sum v_i=0$, writing $\Pi$ for orthogonal projection onto this hyperplane. On the real domain
\[
              h+\sigma\max_i v_i<\log C,\qquad
                   w_j+(1-\sigma)\max_i v_i<0\quad(1\le j\le p),
\]
put $S(t)=\sigma+(1-\sigma)|t|$ for $t\in\mathbb R_+^p$ and define
\[
 \begin{split}
 \Phi_a(h,v,w)&=\frac1N\sum_{\substack{t\in\mathbb N^p,\ m\in\mathbb N^r\\|m|=d+|t|}}
           -\log(1-C^{-1}\exp(h+v\cdot m/D+w\cdot t/L)),\\
 \Phi(h,v,w)&=\frac{1}{(r-1)!}\int_{\mathbb R_+^p}
          S(t)^{r-1}\int_{\Delta}
             -C\log(1-C^{-1}\exp(h+S(t)v\cdot u+w\cdot t))\,du\,dt .
 \end{split}                                                     \tag{2}
\]
Here $\Delta$ has uniform probability measure. The real points of interest satisfy
\[
                \nabla\Phi=(1,\Pi X_*,y),                          \tag{3}
\]
using Euclidean coordinates on the hyperplane. The Hessian there is positive definite. A vector giving zero quadratic form would give a linear form vanishing on every $(1,\Pi(S(t)u),t)$ with $t>0$ and $u$ in the simplex interior. Varying $u$ and then $t$ forces that vector to vanish.

Convergence of $\Phi_a$ to $\Phi$ is locally uniform with derivatives, also on small complex neighborhoods. In coordinates $(m_i/D)_{i<r},t/L$ the lattice has cell volume $1/(CN)$. At bounded scaled coordinates the region tends to the one in (2), a simplex of coordinate volume $S(t)^{r-1}/(r-1)!$ over each $t$. The boundaries have zero measure, also at $\sigma=0$. For unbounded $|t|/L$, the summands have exponential decay in that variable up to polynomial losses from derivatives and the number of $m$ divided by $D^{r-1}$. This proves the claimed Riemann convergence.

To solve (3) first let $C\to\infty$ in the integral keeping $\sigma$ fixed. This replaces $-C\log(1-e^z/C)$ by $e^z$. The resulting function is $e^h I(v,w)$ with $I$ the Laplace integral over the region above. Choose $h=-\log I$. The other equations minimize
\[
                    \log I(v,w)-v\cdot X_*-w\cdot y .
\]
The image in $(\Pi z,t)$ coordinates of $z_i\ge0$, $\sum z_i=S(t)$, $t_j\ge0$ is full dimensional and contains $(\Pi X_*,y)$ in its interior. Hence the logarithmic integral has positive definite Hessian by covariance. The objective is coercive. Along any unbounded sequence with limiting unit direction, a fixed bounded region of positive measure has pairing in that direction strictly higher than at the desired point. Its contribution proves linear growth of the objective.

On a bounded sequence approaching the boundary $w_j+(1-\sigma)\max v_i=0$, the limiting integral diverges. Keep other $t$ coordinates between one and two and let $t_j\to\infty$ from one. In the simplex of mass $S(t)\ge1$ keep all but a maximizing coordinate in a fixed small interval near zero, leaving a volume bounded below in the unnormalized simplex coordinates. The exponential there stays bounded below at the boundary. Fatou's lemma proves divergence along the sequence. The minimizer thus exists in the interior.

At $1/C=0$ this solution depends continuously on $\sigma,x,y$ including the endpoints of the interval for $\sigma$. Indeed the gradients and Hessians in the parameters are continuous by exponential domination on a common neighborhood of each interior solution. The invertible Hessian gives persistence of the solution there, and strict convexity gives uniqueness. The same argument applies for small $1/C>0$, since the logarithmic integrand and derivatives converge locally with the same domination. By compactness the solutions remain bounded uniformly with a positive margin in the $w$ inequalities for all sufficiently large $C$. Consequently the expression in (1) is $\log C+O(1)$ uniformly, which proves the stated positivity. This uniformity permits choosing $C$ before taking the subsequence that defines $\sigma$.

## 2. Coefficient extraction

Use $\rho^{(k)}_i=(k+1-2i)/2$ and the centered alternant $\mathcal A$ of [Extraction](Extraction.md). The finite real equations
\[
 \nabla\Phi_a=
  \left(\frac nN,\ \Pi\frac{\tilde\alpha+\rho^{(r)}}{ND},
                   \frac{\tilde\gamma+\rho^{(p)}}{NL}\right)
\]
have solutions converging to (3) by the same local argument. The scaled amplitude is
\[
    Q_a=D^{\binom r2}L^{\binom p2}\mathcal A(v/D)\mathcal A(w/L)
                                    \prod_{i,j} L(1-e^{v_i/D+w_j/L}).
\]
The contraction factors tend to $-(1-\sigma)v_i-w_j>0$. By symmetry and the positive Hessian, each within-group difference of the real parameters is comparable to the corresponding shifted difference in the equations when its limit is zero. Indeed subtract the transposed equations and integrate the Hessian between the two points. The projection preserves pair differences. Thus $Q_a$ is positive there and bounded below by an inverse power of $a$. It is uniformly holomorphic and bounded on a fixed small complex neighborhood.

In extracting the coefficient of the site variable and the two shifted weights, the degree equality allows us to set the last $X$ angle to zero. Subtract it from all $X$ angles, add it to all $Y$ angles, and add $d$ times that angle to the site angle. This preserves product Haar measure on the original torus and the integrand is independent of the removed angle. Write $\tau,\varphi_i,\psi_j$ for the resulting site, $X$ and $Y$ angles with $\varphi_r=0$, using principal values. The phases are
\[
                  \tau+\sum_{i<r}m_i\varphi_i+\sum_j t_j\psi_j .
\]
To control the exterior of a small neighborhood in $(\tau,D\varphi,L\psi)$, take the integer box $L\le t_j\le2L$ and $\kappa D\le m_i\le2\kappa D$ for $i<r$ with $0<2(r-1)\kappa<1$. Its remaining $m_r$ is nonnegative since $d+|t|\ge D$. The box contains order $N$ modes with real monomials in a compact subinterval of $(0,1)$. For each such mode the factor normalized by its real value has modulus at most $e^{-c(1-\cos(\mathrm{phase}))}$. Every other normalized factor has modulus at most one. If some $D|\varphi_i|$ or $L|\psi_j|$ is large, the normalized average of the phase exponential on the box has modulus at most one half by the geometric sum in that coordinate. On bounded scaled angles the Riemann average of $1-\cos$ is strictly positive off zero, since the box has interior and $\tau$ is a principal angle. Compactness gives exponential decay $e^{-c'N}$ on the exterior, paying all polynomial factors.

Locally the linear change to imaginary displacements of $(h,v,w)$ is
\[
           (\tau+d\bar\varphi,\ D\Pi\varphi,\ L(\psi+\bar\varphi\mathbf1)),
                  \qquad \bar\varphi=\sum_i\varphi_i/r .
\]
It has uniformly bounded inverse in scaled angles and gives measure a fixed positive constant times $D^{-(r-1)}L^{-p}$ times Lebesgue measure. The phase identity follows from $|m|-|t|=d$. The alternants and contraction factors also take the displayed amplitude in these coordinates.

Choose a small Euclidean ball in the displacement variables, invariant under permutations within both alphabets. As in [Extraction, Section 3](Extraction.md), rescale by $\sqrt N$ and center the exponential by the exact gradient. With the real exponential, amplitude normalization and measure removed, the local integral equals
\[
           N^{-(r+p)/2}\frac{(2\pi)^{(r+p)/2}}{\sqrt{\det\Phi_a''}}
                              Q_a(1+O(N^{-1/2})) .
\]
For the relative error here, the Gaussian estimate first gives an absolute $O(N^{-1/2})$ inside the factor $N^{-(r+p)/2}$ on a small complex neighborhood. The error is alternating in each group of coincident limits by symmetry of the ball and centering. Divide by the corresponding differences by the circle argument of Extraction, using a direction of sum zero in the $v$ variables with distinct entries. The remaining factors of $Q_a$ have nonzero limits. This yields the relative estimate even at exact ties in the labels. The exterior is negligible and the real exponential gives (1), since the shifted parts affect its logarithm by only $O(1)$ and every power factor by $O(\log a)=o(N)$.

