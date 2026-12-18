# Interior parameters from support and a rectangular reserve

Local research draft, 15 December 2026. Fix $r\ge2$, $q\ge1$, $l\ge0$, $p=q+l$. Use [Extraction](Extraction.md) with limiting $s\ge0$. Use target slopes $x_i>0$, $\sum_i x_i=1$, and $y=(\xi^q,y')$ with $\xi>0$ and all $y'_j>0$. Both lists are weakly decreasing. In the sum defining $\Psi$, call the terms with $t_1=\cdots=t_q=0$ the source slice and write $\Psi_{\rm slice}$ for their contribution. The remaining terms are positive. In particular the whole $t=e_1$ term is absent from this slice.

We establish three parameter choices for the coefficient comparison. In each case the equations for $w$ are $\nabla_w\Psi=y$.

## 1. The case $s=0$

For either sign, $\Psi=(\int_\Delta e^{v\cdot u}\,du)\prod_j(1-e^{w_j})^{-1}$. Take $e^{w_j}=y_j/(1+y_j)$ and choose $v$ such that $\Psi=1$ and $\nabla_v\Psi=x$. To see existence, first minimize $\log\int e^{v\cdot u}\,du-v\cdot x$ on the hyperplane of sum zero. This function has positive Hessian there and is coercive since $x$ is in the simplex interior. Explicitly along an unbounded sequence with a limiting unit direction, that direction achieves values strictly above its value at $x$ on a set of positive measure. The critical point gives the required proportions. Adding a common constant to all $v_i$ then normalizes $\Psi$.

## 2. Exterior power at $s>0$

Assume the following support condition for every $h\in\mathbb R^r$ and every strictly negative $k\in\mathbb R^p$, with $z_+=\max(z,0)$ and $y^0=(0^q,y')$.
\[
      h\cdot x+k\cdot y^0\le
             s^{-1}\sum_{t:\ t_1=\cdots=t_q=0}
                      \int_\Delta(h\cdot u+k\cdot t)_+\,du .        \tag{1}
\]
It then holds for $k\le0$ by monotone convergence, allowing infinity. We prove $\nabla_v\Psi=x$ and $\nabla_w\Psi=y$ have an interior solution for the minus sign.

Consider $\Psi-v\cdot x-w\cdot y$ on the real domain. If $(v,w)$ is unbounded along a sequence, pass to a limiting unit direction $(h,k)$ with $k\le0$. After dividing by the norm, the liminf of $\Psi$ is at least
\[
                      s^{-1}\sum_t\int_\Delta(h\cdot u+k\cdot t)_+\,du
\]
by nonnegativity and the large-argument slope of $\log(1+s e^z)$. If some $k_j<0$ for $j\le q$, (1) alone makes this strictly greater than $h\cdot x+k\cdot y$, since $k\cdot y^0>k\cdot y$. If all the new $k_j$ vanish and some $h_i>0$, the extra term at $t=e_1$ is strictly positive, giving the same strict inequality. If all $h_i\le0$, the latter scalar is strictly negative by the positivity of all slopes and the unit direction condition. Thus the objective tends to infinity on unbounded sequences. For bounded parameters with some $w_j\uparrow0$ the sum diverges by considering $t=m e_j$ for successive integers $m$. Consequently the objective attains its minimum in the interior. Its Hessian is positive by [Extraction, Section 1](Extraction.md), proving the assertion.

Here is why nonzero source multiplicity implies (1) in our application. Suppose $s_a=a/H_d\to s>0$, $d\to\infty$ and
$M_a^-(\alpha,\beta)>0$ at site degree $d+q$, where $\alpha/(ad)\to x$, $\beta/a\to y'$. A nonzero highest vector of that weight in the kernel of [Algebra, Section 1](Algebra.md) has a nonzero coordinate on a wedge of $a$ distinct monomials in the underlying alphabet. Their ordinary degrees sum to $\alpha$ in the positive variables and $\beta$ in the old deficits. Append zeros to the deficit exponents in the first $q$ positions. The resulting modes still have site degree $d+q$. Thus
\[
      h\cdot\frac{\alpha}{ad}
            +k\cdot(0^q,\beta/a)
           \le \frac1a\sum_{\substack{t\ \mathrm{in\ slice}\\ |m|=d+q+|t|}}
                                    (h\cdot m/d+k\cdot t)_+ .
\]
For fixed strictly negative $k$ only bounded $|t|$ contribute, uniformly for large $d$, since $h\cdot m/d\le\|h\|_\infty(1+(q+|t|)/d)$. The Riemann limit gives (1) since $(d+q+|t|)/d\to1$ at each fixed $t$. This uses no strict slack in the original exterior-power support.

## 3. Symmetric power at $s>0$

The desired target proportions may approach the boundary $s e^{\max v_i}=1$. Instead fix a small number $\zeta>0$ and write $u_i^*=v_i+\log s$. Minimize the modified objective
\[
                \Psi(v,w)-v\cdot x-w\cdot y
                                      -\zeta\sum_i\log(-u_i^*)     \tag{2}
\]
over $u_i^*<0$ and $w_j<0$. For $0<\zeta\le1$ the minimizers lie in a common bounded set. Indeed $\Psi\ge0$ and the linear terms grow at least linearly when any of the negative coordinates tends to $-\infty$, whereas the negative part of the logarithmic penalty grows at most logarithmically. Compare to any fixed interior point. On this bounded set the penalty forces an interior $u^*$ for fixed $\zeta$, and $\Psi$ forces every $w_j$ away from zero by the same series argument as before. Existence and uniqueness follow by strict convexity.

The gradient equations now give
\[
        \nabla_v\Psi=x-z,\qquad z_i=\frac{\zeta}{-u_i^*}>0,\qquad
              \sum_i z_i u_i^*=-r\zeta .                           \tag{3}
\]
Every entry of $x-z$ is positive by the derivative of $\Psi$. The lists $u^*,z,x-z$ are all decreasing in the weak sense and have precisely the ties of $x$. Indeed exchanging two $v$ coordinates preserves the symmetric part of (2) and strict convexity makes its gradient strictly ordered between unequal coordinates. The same argument works for $\Psi$ alone. The $t=e_1$ term in $\Psi$ is bounded below uniformly for these minimizers since $v,w$ are bounded. Choose $\zeta$ sufficiently small and fixed such that
\[
                          \Psi-\Psi_{\rm slice}> r\zeta .          \tag{4}
\]
This is possible without a bound on the distance of the limiting solution at $\zeta=0$ from the boundary.

For integral $\alpha$ with $\alpha/(ad)\to x$, form a partition $\rho$ using the successive differences
\[
          \rho_i-\rho_{i+1}=2d\left\lfloor
                       \frac{a(z_i-z_{i+1})}{2}\right\rfloor,
                       \qquad z_{r+1}=\rho_{r+1}=0.
\]
Then $\rho/(ad)\to z$ and $\alpha-\rho$ is eventually a partition. At a limiting tie no difference is subtracted. At a strict limiting difference the positive difference of $x-z$ supplies strict slack, including the last part. By [Algebra, Section 3](Algebra.md) this $\rho$ occurs at $m=|\rho|/d$ sites, and $m/a\to\sum z_i<1$. Hence [the multiplication inequality](Algebra.md) reduces the target lower bound at $\alpha$ to the one at $\alpha-\rho$ and $b-m$ sites. The latter has the strictly interior parameters in (3).
