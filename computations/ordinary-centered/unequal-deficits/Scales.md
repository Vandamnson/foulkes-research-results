# Reduced sites with a separate scale for each deficit

Local research draft, 15 December 2026. This extends [Reduced](../harmonic-products/Reduced.md) to partially discrete limits. Throughout $r\ge2,p\ge1$ are fixed, $d\ge0$ and $(1+d)^{r-1}=o(a)$. The sign is symmetric.

Use a nonnegative list $g_j=O(a)$ of length $p$ with $g_1\asymp a$. Assume $g_j/a\to\lambda_j$ with $\lambda_1>0$. Write $\tilde\gamma$ for the required deficit partition with the following properties.
* If $\lambda_j>0$, then $\tilde\gamma_j/a\to\lambda_j$.
* If $\lambda_j=0$, then $\tilde\gamma_j=g_j$ exactly.

Given a constant $C\ge1$, define $L$ by
\[
           L(d+L)^{r-1}\prod_{j=1}^p(1+L g_j/a)=Ca.
\]
Put $D=d+L$, $N=a/L$ and $U_j=1+g_j/N$. Then
\[
                D^{r-1}\prod_j U_j=CN,\qquad
                L\to\infty,\qquad L=O_C(a^{1/(r+1)}).
\]
The bounds follow by testing fixed $L$ and using $g_1\asymp a$. In particular $N$ grows at least as a fixed power of $a$. Take $n/N\to1$ and partitions $\tilde\alpha,\tilde\gamma$ satisfying $|\tilde\alpha|-|\tilde\gamma|=nd$, $\tilde\alpha/|\tilde\alpha|\to x$ with $x_i>0$. The partitions and $n$ may depend on $C$ as long as the limiting data $x,\lambda$ and the reference list $g$ are the same.

**Claim.** After passage to a subsequence as specified below, one can fix $C$ large enough that
\[
                       \liminf N^{-1}\log M_n^+(\tilde\alpha,\tilde\gamma)>0 .   \tag{1}
\]

## 1. Limits and the choice of scales

First take subsequences at $C=1$ so that every $U_j$ has a limit in $[1,\infty]$. Put in the main group $I$ exactly the indices with limiting $U_j>1$. The others have $\tilde\gamma_j=o(N)$ and are called extra variables. Since $L(1)\le L(C)\le C L(1)$ by monotonicity, the division is unchanged at every fixed $C\ge1$. There is a common $h_*<1$ bounding $\limsup U_j^{-1}$ on $I$, independently of $C$. The group $I$ is an initial segment by the order of the prescribed parts. After choosing $C$ take further limits
\[
       d/D\to\sigma,\qquad U_j^{-1}\to h_j\in[0,h_*]\quad(j\in I).
\]
Then $U_j/L\to\lambda_j$ and $h_j\lambda_j=0$. Also
\[
      \frac{\tilde\gamma_j}{NU_j}\to1-h_j\quad(j\in I),\qquad
      \frac{\tilde\alpha}{ND}\to X_*=(\sigma+(1-\sigma)|\lambda|)x.
\]
For $h>0$ let $\mu_h=h\sum_{k\ge0}\delta_{kh}$, with $\mu_0$ Lebesgue measure on the positive half-line including its endpoint. The measures converge locally against continuous compactly supported functions as $h$ varies down to zero. Use $\mu=\bigotimes_{j\in I}\mu_{h_j}$.

## 2. Pressure

Choose site variable $z=e^H/C$, $X_i=e^{v_i/D}$ with $\sum v_i=0$, $Y_j=e^{w_j/U_j}$ for $j\in I$ and ordinary variables $Z$ for the others. Write
\[
      S(t)=\sigma+(1-\sigma)\sum_{j\in I}\lambda_j t_j,\qquad
                    E=H+S(t)v\cdot u+w\cdot t.
\]
Use the real domain
\[
             H+\sigma\max_i v_i<\log C,\qquad
                       w_j+(1-\sigma)\lambda_j\max_i v_i<0 .
\]
At zero extra variables the limiting normalized log product is
\[
        \Phi(H,v,w)=\int\frac{S(t)^{r-1}}{(r-1)!}
                 \int_\Delta -C\log(1-e^E/C)\,du\,d\mu(t).          \tag{2}
\]
Here the simplex has uniform probability measure. Indeed the finite expression sums terms
\[
  -N^{-1}\log(1-C^{-1}e^{H+v\cdot m/D+\sum_{j\in I}w_j k_j/U_j}Z^e),
                    \qquad |m|=d+|k|+|e|
\]
over nonnegative compositions and deficit exponent lists $k,e$ in the main and extra groups. The coordinates $k_j/U_j$ have meshes tending to $h_j$. At fixed bounded scaled coordinates and fixed $e$, the first $r-1$ positive exponents divided by $D$ fill the simplex of mass tending to $S(t)$. Its coordinate volume is $S(t)^{r-1}/(r-1)!$. This Riemann sum assertion is uniform on bounded sets, including a shrinking simplex by the bound $O((|m|/D+1/D)^{r-1})$ for its normalized count. The normalizing density uses $D^{r-1}\prod_{j\in I}U_j/N\to C$. Exponential tails in $\sum k_j/U_j+|e|$ for small $Z$, with fixed polynomial losses, give convergence on a complex neighborhood with derivatives. This works also for the varying discrete meshes, since the normalized mass of any interval of unit length is bounded. For $e$ a unit vector, taking the derivative at zero replaces the inner logarithmic integrand in (2) by $e^E$. The resulting integral is strictly positive.

## 3. Interior critical point

With $\Pi$ projection onto the sum-zero hyperplane, the desired gradient is
\[
                    (1,\Pi X_*,(1-h_j)_{j\in I}).
\]
First replace the integrand $-C\log(1-e^E/C)$ by $e^E$, which corresponds to $1/C=0$ in the limiting equation. Normalize the $H$ derivative to one by adding a constant to $H$. The other equations minimize the logarithm of the Laplace integral at $H=0$ minus the required linear form.

In the support $(\Pi z,t)$ one has $t_j\ge0$, $z_i\ge0$, $\sum_i z_i=S(t)$, with the discrete constraints $t_j\in h_j\mathbb N$ at $h_j>0$. Since then $\lambda_j=0$, each discrete variable separates from the simplex and its convex hull fills its entire half-line. The closed convex hull of the support is thus the full indicated region without the lattice constraints. In particular the target is an interior point since $1-h_j>0$, $x_i>0$ and $S((1-h_j)_j)=\sigma+(1-\sigma)|\lambda|>0$. The log integral has positive definite Hessian by covariance and the objective is coercive by the same positive-measure directional argument as in [Reduced](../harmonic-products/Reduced.md).

At a bounded boundary point, divergence in a discrete direction follows from its geometric series. For a continuous direction, hold the other coordinates in bounded intervals of positive measure with the coordinate of index one at least one when it is held fixed. If index one is free let it grow from one. The simplex mass is then bounded below by a positive constant. Keep all but a maximizing coordinate in a small fixed box near zero in the unnormalized simplex. Its volume is bounded below and the boundary exponential fails to decay along the free coordinate. This proves divergence, hence interior existence.

The full Hessian including $H$ is positive definite by the same support argument applied to linear forms with an intercept. The critical point persists uniformly for small $1/C$ by compactness in $\sigma\in[0,1]$ and $h_j\in[0,h_*]$ with $h_j\lambda_j=0$. Indeed the gradients and Hessians are continuous in these parameters on interior neighborhoods by exponential domination and mesh convergence at zero. Local persistence follows from invertibility, and strict convexity gives uniqueness. This is the reason for first fixing the division into groups at $C=1$. The solution stays bounded and the inequalities on $w$ stay strict with uniform margins. In particular for a sufficiently large fixed $C$ the quantity
\[
              \Phi-H-v\cdot X_*-\sum_{j\in I} w_j(1-h_j)+\log C   \tag{3}
\]
is strictly positive uniformly in the possible limit data on this subsequence.

## 4. Alternants and angular bounds

Take further subsequences with all ratios of main $U_j$ converging in the extended sense. Group these variables by comparable $U_j$ and replace their logarithmic coordinates by common scales $R$ within each group. Use $R=1$ for bounded $U_j$ and otherwise the largest $U_j$ in the group. Thus $w_j/U_j=\hat w_j/R$, a change with bounded invertible limiting matrix. The pressure and its Hessian have the same properties in these coordinates. Permutations in a common block now preserve the finite log product. Use centered alternants and centered shifts inside each block and factors $1-Y_k/Y_j$ between blocks.

For diverging $R$ normalize the centered alternant by $R^{\binom m2}$ for a block of length $m$. For two different blocks with $j<k$ one has $U_k/U_j\to0$. Multiply the cross factor by $U_k$. Its limit is $-w_k>0$ when $U_k$ diverges and $(1-e^{h_k w_k})/h_k>0$ otherwise. Multiply the contraction factor for $Y_k$ by $U_k$ as well. Its limit in the first case is $-w_k-(1-\sigma)\lambda_k v_i>0$ for row $i$, and in the second case it is the same finite positive limit as for the cross factor. Use the positive-letter alternant normalized by $D^{\binom r2}$. Thus all main factors have the local properties needed in [Rare](Rare.md), with shifted slope differences at least $1/(NR)$ or $1/(ND)$ in the respective tied blocks. Strict ordering at separated limits follows by symmetry and strict convexity. The normalizations are by constants independent of the tilts.

For decay use the site angle $\tau$, positive-letter angles $\varphi_i$ with $\varphi_r=0$ and deficit angles $\psi_j$ of [Reduced, Section 2](../harmonic-products/Reduced.md). Use the box of modes with no extra units,
\[
       \lceil U_j\rceil\le k_j\le \lceil U_j\rceil+2\lceil U_j\rceil,\qquad
       \kappa D\le m_i\le 2\kappa D\quad(i<r).
\]
Here $d+|k|\ge c_0 D$ since $U_1/L\to\lambda_1>0$, so a small fixed $\kappa>0$ suffices. The box contains order $N$ modes with real monomial values bounded above away from one and below away from zero. A large $D|\varphi_i|$ or $U_j|\psi_j|$ gives geometric cancellation as before. On bounded scaled angles pass to constant integer endpoints for bounded $U_j$ on a subsequence. The limiting box has a continuous interval in every growing coordinate and consecutive values in every bounded one. A phase identically one therefore requires the zero angles in every coordinate, then also $\tau=0$ modulo $2\pi$. This gives the exponential exterior bound. The reduction of the last positive angle and the local linear change in Reduced preserve the extra angles as independent arguments after translation. Its inverse remains bounded in scaled angles since $U_j/D$ is bounded.

Apply [Rare](Rare.md) to these data, or its main Gaussian calculation alone when the extra group is empty. The logarithm of the coefficient divided by $N$ tends to (3), by the scales for the site and the two alphabets. All polynomial normalizations cost $o(N)$ in logarithm. This proves (1).
