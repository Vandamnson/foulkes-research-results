# Splitting the remaining degree among several rows

Local research draft. This note gives the continuous estimate used to separate any **fixed** number $t\ge2$ of leading rows. Constants may depend on $t$. Use the standard normal density $\varphi$.

For $z>0$ and $h_1=0$, $h_2,\ldots,h_t\ge0$, define
\[
 \begin{split}
 J(c)&=\int_{\substack{u_i\ge0,\ i\ge2\\\sum_{i\ge2}u_i\le c}}
                       \exp\left(-\sum_{i\ge2}h_i u_i\right)du_2\cdots du_t,\\
 M(z,\beta)&=\int_{-\infty}^z e^{\beta y}J(z-y)\varphi(y)\,dy,\qquad
 f(z)=\min_\beta\log M(z,\beta).
 \end{split}                                                       \tag{1}
\]
Use zero on negative arguments of $J$. Set $u_1=c-\sum_{i\ge2}u_i$ and $c=z-y$. The normalized distribution at the minimum $\beta(z)$ is called the tilted law. The parameters $h_i$ are held fixed when $z$ varies.

## 1. Prescribing the mean of each part

For any positive $m_1\ge\cdots\ge m_t$ with sum $z$ there are $h_i$ as above, in increasing order, for which the tilted law gives $\mathbb E u_i=m_i$ for every $i$. To see this, minimize over $a\in\mathbb R^t$ the function
\[
       \log\int_{\mathbb R_+^t} e^{a\cdot(m-u)}
                              \varphi\Big(z-\sum u_i\Big)\,du .
\]
The quadratic decay in the sum gives finite moments and allows differentiation. Strict convexity follows from the positive definite covariance. The function tends to infinity with $|a|$, by integrating on a ball of radius $\varepsilon$ centered at $m-2\varepsilon a/|a|$ with $3\varepsilon<\min_i m_i$. The minimizer has the prescribed means. Swapping coordinates in the integral shows that $a_i>a_j$ implies $m_i<m_j$, by pairing points on either side of $u_i=u_j$.

At the minimizer integration of the density derivative in $u_i$ gives $a_i=\mathbb E(z-\sum u_j)$ plus the normalized face integral at $u_i=0$, so $a_i>0$. Integrating the divergence of $u$ times the density gives
\[
              \sum_i a_i m_i=t-\operatorname{Var}\big(\sum_i u_i\big).
\]
Taking $h_i=a_i-a_1$ and $\beta=a_1$ yields the density in (1), up to a fixed factor. Its $y$ mean is zero, giving the minimum in (1). In particular $h_i\le t/m_i$ and $h_i m_i\le t$.

## 2. Varying the total

For arbitrary fixed $h$ in (1) and any $z>0$, the minimum exists and is unique by strict convexity in $\beta$ and positive mass on both signs of $y$. We again have $\mathbb E y=0$. The same integrations with $a_i=\beta+h_i$ show $0<\beta z\le t$. Changing variables to $c=z-y$ and differentiating gives
\[
 f'(z)=\beta(z),\qquad
       \beta'(z)=1-\frac1{\operatorname{Var}(c)},\qquad
       \frac{d}{dz}\mathbb E u_i=\frac{\operatorname{Cov}(u_i,c)}
                                      {\operatorname{Var}(c)}.      \tag{2}
\]
Indeed the density in $u$ is proportional to $\exp((z-\beta)c-c^2/2-\sum h_i u_i)$. Differentiate $\mathbb E c=z$ and use the zero first moment of $y$ in the derivative of the minimized logarithm.

The function $J$ is log concave on $(0,\infty)$. Starting from the constant one there, each added variable replaces $g(c)$ by $e^{-h c}\int_0^c e^{h v}g(v)\,dv$. The integral of a positive log concave function $p$ from zero to $c$ is log concave because $\int_0^c p(c-u)/p(c)\,du$ is nondecreasing. Thus $(\log J)'$ is decreasing. Integrating the derivative of $(c-z)$ times the density of $c$ on $(0,\infty)$ gives
\[
               \operatorname{Var}(c)=1+\operatorname{Cov}(c,(\log J)'(c))
                                                \le1 .
\]
The density vanishes at zero since $t\ge2$. Hence $f$ is concave. For fixed $\beta$ the same variance bound with the mean in place of $z$ implies $\partial_z^2\log M(z,\beta)\le0$, including $z=0$ by continuity.

## 3. Uniform scales

Put $l=\min(1,z)$ and $L_i=\min(z,1/h_i)$ with $1/0=\infty$. We claim
\[
 \begin{split}
       e^{f(z)}&\asymp_t l\prod_{i\ge2}L_i,\qquad
                     \operatorname{Var}(c)\ge c_t l^2,\\
       \mathbb E u_i&\asymp_t L_i,\qquad \mathbb E u_i^2\le C_t L_i^2 .
 \end{split}                                                       \tag{3}
\]
Here $c_t,C_t$ are positive constants. On $z\le c\le z+l$, take every $u_i$, $i\ge2$, between $L_i/(4t)$ and $L_i/(2t)$. Then $u_1\ge z/2$ and the integrand is bounded below by a positive constant since $\beta z\le t$. This gives the lower mass bound. For the upper bound take the trial $\beta=1/z$ if $z<1$ and zero otherwise. Use
\[
              J(c)\le \prod_{i\ge2}\min(c,1/h_i)
                 \le \max(1,c/z)^{t-1}\prod_{i\ge2}L_i.
\]
For $z<1$ integrate using $e^{1-c/z}$, and for $z\ge1$ use the Gaussian. This proves the first estimate in (3). The box lower bound, restricted also to $z+l/2\le c\le z+l$, gives the variance and lower mean estimates.

For $h_i>0$, conditional on $c$ and the other variables except $u_1,u_i$, the variable $u_i$ is an exponential of rate $h_i$ truncated above. Thus its first two moments are at most $1/h_i$ and $2/h_i^2$. For the bound on the scale $z$, use $u_i\le c$ and $\mathbb E c=z$. If $z\ge1$ use $\operatorname{Var}(c)\le1$. If $z<1$, Markov gives probability at most $1/2$ above $2z$. The survival function of $c$ is log concave by the same integral ratio argument as for $J$, now applied on the right. Hence the probability above $2kz$ is at most $2^{-k}$ and the second moment is $O(z^2)$. This proves (3). In particular $|d\mathbb E u_i/dz|\le C_t L_i/l$ by (2).

## 4. Uniform extension near zero

Fix a large parameter $Q$, suppose $h_i\le t Q$, and extend $f$ below $z_*=Q^{-2}$ by its tangent there, using $\beta=f'$ everywhere. For $z\ge0$ write $z_+=\max(z,z_*)$, $L_i^+=\min(z_+,1/h_i)$. Equations (2)–(3) give
\[
 \begin{gathered}
 0\le\beta\le t Q^2,\quad z\beta\le t,\quad
          \operatorname{Lip}(\beta)\le C_t Q^4,\qquad
 -C_t\log Q\le f(z)\le C_t\log(2+z),\\
 M(z,\beta(z))\le e^{f(z)}\asymp_t
              \min(1,z_+)\prod_{i\ge2} L_i^+.                       \tag{4}
 \end{gathered}
\]
The inequality below $z_*$ uses the concavity of $\log M$ at the fixed tilt $\beta(z_*)$ and the matching value and slope there. On $z\ge z_*$ the inequality is equality. All implicit constants are independent of ratios between the prescribed means.

