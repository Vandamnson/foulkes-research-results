# The site count at the logarithmic transition

Use [Scales](Scales.md), with the target $(n,f)=(b,d)$. Write $w$ collectively for active spatial tilt coordinates, including $t_i$ in active small groups. The linear form $\Lambda$ below denotes the centered spatial slopes before division by $L_i$. Subpower parts are omitted in finite equations. The following two constructions supply spatial phase functions and real normalizations for [Inversion](Inversion.md).

## 1. Joint site and spatial equations

Use this case if $H=o(\log a)$ or if $\rho>0$ and $\rho v(1)\ge1$. Put $G=\log\mathcal G_d(e^\xi,V)$ with final letters zero. Solve
\[
                     G_\xi=b,\qquad \nabla_wG=\Lambda .
\]
For $z=e^\xi<1$ first solve the spatial equations. Their solutions are continuous up to $z=1$ since the empty mode is independent of $w$. On the solution curve the count increases strictly by the Hessian Schur complement. At a small fixed $z>0$ it is below $b$ by [Scales, Section 2](Scales.md). As $z\uparrow1$ the empty mode forces divergence. Here the finite spatial equations need only be used on the compact interval between this fixed choice and one, covered by their local solutions. The resulting $z$ tends to $z_*$ by the limiting counts at fixed $z<1$.

We have
\[
                            (1-z)^{-1}=a^{o(1)}.                     \tag{1}
\]
It suffices to consider $z_*=1$. If $k_+$ is the mean count on colored modes, the remaining count satisfies
\[
 b-k_+=\sum_{i=0}^d\frac{zx^i}{1-zx^i}
       \ \ge\ \frac{A}{u_0}\log\frac{1-zx^d}{1-z},\qquad x=e^{-u_0/A},
\]
by integration of the decreasing function on $[0,d]$. The numerator tends to one. At $H=o(\log a)$ use $b/A=O(H)$. Otherwise $\rho>0$ and $\rho v(1)=1$. Since $N/A\sim\rho H\to\infty$, another main scale diverges. Thus the deleted zero-color slice has limiting mass zero in the colored count argument of Scales, and $k_+/a\to\rho v(1)=1$. This gives $(b-k_+)/A=o(\log a)$, proving (1).

Add $\xi$ to the active coordinates with size $N$. Write
\[
                  E=G-b\xi,\qquad J_{ij}=G_{ij}/\sqrt{L_iL_j}.
\]
The real matrix $J$ has smallest eigenvalue bounded below and norm $a^{o(1)}$. For the lower bound use a product box of exponents $0\le m_i\le\lceil R_i\rceil$ on the main coordinates with all others zero. There are order $N$ such modes including the empty one. They meet the cap since $A=o(a)$, and the rescaled affine functions $(1,m_i/R_i)$ have a positive definite limiting Gram matrix by spanning. For each active small index also take this box plus its unit exponent. Its total weight is comparable with $L_i$. Equivalently the small blocks decouple in the scaled Hessian since each derivative in a distinct small variable supplies its radius. For the upper bound and all fixed derivatives use (1) and geometric summation. In unscaled log coordinates the derivative bound is $Na^{o(1)}$ times a factor $B_g/N$ for every distinct active small index differentiated. The bounds hold on a complex ball of radius $a^{-o(1)}$ chosen sufficiently small compared with $1-z$, shrinking it by further subpower factors to keep the real part of $J$ uniformly positive. In these derivative estimates modes with nonzero extra exponents are away from the pole, so there is no loss of uniformity in the extra factors.

The real value of the unmultiplied site coefficient at $W=0$ is at most $e^E$. In local angular inversion use the phase $G$ with centered linear term from all its first derivatives. Replacing $(b,d)$ by $(a,d+q)$ with the same active letters and tilts supplies the additional multiplier
\[
                    e^{q\xi}\,\mathcal G_{d+q}/\mathcal G_d        \tag{2}
\]
with complex arguments when integrating. It tends locally at the saddle to $z_*^q$ and differs from $e^{q\xi}$ by $o(1)$ uniformly on the indicated complex neighborhood by the shell estimate of Scales.

## 2. Conditioning on the colored count

The remaining case has $H\asymp\log a$ and either $\rho=0$ or $\rho v(1)<1$ with $\rho>0$. Here $z_*=1$. Let $K(\xi,w)$ be the log product over colored modes only at $f=d$, with final letters zero. Write
\[
       L(j,w)=\sum_{i=1}^d
                       \log\frac{1-x^{b-j+i}}{1-x^i}.
\]
For integer $0\le j\le b$, $e^{L(j)}$ is the Gaussian binomial giving exactly the contribution of the zero-color modes at $b-j$ sites. This follows by taking the degree $b-j$ complete symmetric function at $1,x,\ldots,x^d$, or by its recursion according to whether a largest part occurs. Use the analytic log series for real or complex $j$ near the range below, with $\log x=-u_0/A$ on the spatial chart. Solve
\[
      s=K_\xi(\xi,w),\qquad \xi=L_j(s,w),\qquad
                      \nabla_w(L(s,w)+K(\xi,w))=\Lambda ,           \tag{3}
\]
using partial spatial derivatives. For some fixed $\delta>0$ the solutions satisfy
\[
   0\le s\le(1-2\delta)a,\qquad |\xi|\le a^{-\kappa},
                 \qquad w_{\rm main}\longrightarrow w(1)           \tag{4}
\]
for a fixed $\kappa>0$. Here and below positive saving exponents may decrease a finite number of times.

Indeed at $b-j\ge\delta a$ the numerator sum in $L$ is $O(Aa^{-\kappa})$ since $x^{b-j}\le e^{-cH}$. It satisfies the same bound for fixed derivatives in $w,j/N$ after decreasing $\kappa$, using $N/A=O(\log a)$. This follows also by complex Cauchy estimates on a sufficiently small fixed neighborhood in $w,j/N$. The denominator sum supplies the limiting zero-color pressure. For real $j$, $L_j<0$ and $L_{jj}<0$ by direct differentiation. Substitute $\xi=L_j$ in (3) and use $s/N$ as unknown. The colored count at $\xi=0$ divided by $N$ has the finite limit of Scales, including when all colors have negligible mass. Call this limit $v_+$ at $w(1)$. If $\rho>0$, another scale diverges and $v_+=v(1)$. Thus $\rho v_+<1$ in every case here. Choose $\delta$ with $\rho v_+<1-3\delta$. The substituted spatial equations divided by $L_i$ have the same limits with derivatives as the unrestricted spatial equations of Scales at $z=1$. In fact fixed additional count derivatives of $K/N$ cost at most logarithmic powers, and the small logarithmic derivatives give the same radius factors as there. The derivative in $s/N$ tends to zero in the spatial rows. The remaining equation has limit $s/N=v_+(w)$, so the limiting Jacobian is invertible. This proves (3)–(4) by the implicit function argument. Nonnegativity of $s$ follows directly from the colored count, with $s=0$ allowed.

Holding the spatial point variable, the first two equations define $s(w)/N,\xi(w)$ holomorphically on a small neighborhood. After substitution of $L_j$, the derivative of $K_\xi/N$ in $s/N$ tends uniformly to zero there. Equivalently one may solve by contraction near the limiting $s/N$. This observation will allow analytic division for tied spatial variables, without extending a sum with moving integer limits.

Define
\[
          E=L(s,w)+K(\xi,w)-s\xi,\qquad
          J_{ij}=(L_{ij}(s,w)+K_{ij}(\xi,w))/\sqrt{L_iL_j}.
\]
Here $L_{ij}$ are spatial partial derivatives of the Gaussian logarithm, and $L_i$ in the denominator are the sizes of Scales. $J$ is uniformly positive definite with bounded norm by the spatial convergence. This is the Hessian with $s,\xi$ **fixed** when varying the angles. With $s,\xi$ evaluated at the real solution, concavity gives
\[
         L(j,w)-j\xi\le L(s,w)-s\xi\quad(0\le j\le b).
\]
Summing the colored coefficients at the positive site radius therefore bounds the raw site coefficient at real spatial radii by $e^E$.

For the source write $L^S(j)$ with $(a,d+q)$. For integers $0\le j\le a$ and the same real $x$,
\[
                           L^S(j)\le L(j)+o(1)                    \tag{5}
\]
uniformly. Increasing the number $a-j$ to $b-j$ increases the Gaussian polynomial coefficientwise. Extending width by $q$ increases the logarithm by at most $\sum_{i=d+1}^{d+q}-\log(1-x^i)=o(1)$. On a fixed complex neighborhood of the central $s/N$, $L^S(j)-L(j)$ and fixed derivatives in $w,j/N$ are $O(a^{-\kappa})$. Changing width adds $q$ terms and decreasing $b$ by $q$ changes the small numerator sum by at most $Cq a^{-\kappa}$ using its derivative in $j$. The same bounds for the colored log product change follow from [Scales, Section 3](Scales.md). Thus both calculations can use the target parameters when the active letters agree.

