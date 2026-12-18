# A local multiplicity formula in a growing number of rows

Research draft, 14 December 2026. Work in characteristic zero. For $n$ tending to infinity assume
\[
                   \sqrt n\le d\le n^2,\qquad
                     3\le r\le n^{1/100}.
\]
Let $\lambda\vdash nd$ have at most $r$ parts, padded with zeros. Write
\[
 \begin{split}
 D&=\binom{d+r-1}{r-1},\qquad B=\binom{D+n-1}{n},\qquad
 L_\lambda=s_\lambda(1^r),\\
 \rho_i&=(r+1-2i)/2,\quad
 y_i=\lambda_i-nd/r+\rho_i,\quad p=r^2-1,\\
 \sigma^2&=\frac{d(d+r)}{r(r+1)},\qquad
 V=n(1+n/D)\sigma^2,\qquad
 c_r=\sqrt r\,(2\pi)^{-(r-1)/2}\prod_{i=1}^{r-1}i!.
 \end{split}
\]

**Proposition.** Uniformly in all the above parameters,
\[
 [s_\lambda]h_n[h_d]
   = B L_\lambda c_r V^{-p/2}
               \left(\exp(-\|y\|^2/(2V))+O(n^{-1/25})\right).       \tag{1}
\]
The error inside the parentheses is absolute. This is a relative estimate when the indicated Gaussian is sufficiently large. The proof includes the effect of nontrivial cycles even when $n$ is of order $D$.

## 1. Cycle representation

For real angles $t=(t_1,\ldots,t_r)$ put
\[
    f(t)=D^{-1} h_d(e^{it_1},\ldots,e^{it_r}),\qquad
    g(t)=B^{-1} h_n[h_d]\left(e^{it_1},\ldots,e^{it_r}\right).
\]
The first is the characteristic function of a uniformly random weak composition $X$ of $d$ into $r$ parts. The power sum expansion of $h_n$ gives
\[
           g(t)=\mathbb E\prod_{l\ge1} f(lt)^{C_l},                \tag{2}
\]
where the $C_l$ are independent Poisson variables with means
$D z^l/l$, $z=n/(D+n)$, conditioned on $\sum l C_l=n$. Indeed their conditional masses are proportional to $\prod_l(D/l)^{C_l}/C_l!$ and the sum of these weights is $[u^n]\left(1-u\right)^{-D}=B$. Equivalently this is the cycle law assigning probability proportional to $D^{\#\text{cycles}}$ to each permutation. Since $D\ge d^2/2\ge n/2$, $z\le2/3$.

The conditioning probability is at least $c/\sqrt n$. It equals $B(1-z)^D z^n$ by the generating function. Writing $B=\frac{D}{D+n}\binom{D+n}{n}$ and applying the factorial bounds from Stirling's formula proves the claim uniformly in $D$.

With conditional probability at least $1-Ce^{-c n^{1/16}}$ the following all hold:
\[
     C_1\ge n/6,\qquad
     \max\{l:C_l>0\}\le n^{1/16},\qquad
     \left|\sum l^2 C_l-n(1+n/D)\right|\le n^{5/6}.                 \tag{3}
\]
For the unconditioned variables, $D z=n(1-z)\ge n/3$, so a Poisson exponential bound proves the first assertion. The expected total count beyond the cutoff is at most $C n(2/3)^{\lfloor n^{1/16}\rfloor}$ using $D z\le n$. The unconditioned mean of the square sum is $D z/(1-z)^2=n(1+n/D)$ and the mean discarded is exponentially small. For the truncated centered sum its log moment generating function is at most $C n u^2$ for $|u|\le n^{-1/8}$, since $|u|l^2\le1$ and $\sum l^4 D z^l/l\le C n$. Test both signs of $u=c n^{-1/6}$. Divide all failure bounds by the conditioning probability. This proves (3). The center of the square sum here is the unconditioned mean, which is sufficient for the stated accuracy.

## 2. Size and local expansion of one symmetric power

Write $\delta(t)$ for the maximum circular angular distance of two coordinates, in $[0,\pi]$. Uniformly,
\[
             |f(t)|\le 1-c\min(1,d^2\delta(t)^2/r^2).              \tag{4}
\]
Indeed take a pair realizing this distance. Conditional on the other coordinates, splitting the pair total $s$ is uniform on $0,\ldots,s$. Its characteristic function has absolute value
\[
             \left|\frac{\sin((s+1)\delta/2)}
                         {(s+1)\sin(\delta/2)}\right|.
\]
For $s\ge1$ this is bounded by $1-c\min(1,s^2\delta^2)$. For $s\delta\le 2\pi$, square the absolute average, subtract from one and average $1-\cos((i-j)\delta)$ over all pairs. When $s\ge 4$ a fixed fraction have $s/4\le |i-j|\le s/2$, giving a lower bound $c s^2\delta^2$. For $s<4$ take adjacent indices and use $\delta\le\pi$. For $s\delta>2\pi$ the sine denominator gives an upper bound $1/2$ on the absolute average. Finally $\mathbb E s=2d/r$ and $\mathbb E s^2\le C d^2/r^2$, so $s\ge d/r$ with probability bounded below by Cauchy–Schwarz. The moments follow from
\[
 \mathbb E X_i=d/r,\quad
 \mathbb E X_i(X_i-1)=2d(d-1)/(r(r+1)),\qquad
 \mathbb E X_i X_j=d(d-1)/(r(r+1))\quad (i\ne j),
\]
by differentiating the product of geometric series for compositions.

On the hyperplane $E=\{\sum t_i=0\}$ these moments give $\mathbb E(t\cdot X)^2=\sigma^2\|t\|^2$. Since $|t\cdot X|\le d\|t\|$, the Taylor expansion for small $d\|t\|$ is
\[
              \log f(t)=-\sigma^2\|t\|^2/2+O(d^3\|t\|^3).
\]
Take the radius $U=n^{1/16}/(d\sqrt n)$. For $\|t\|\le U$ in $E$ and a choice of counts in (3), all $ld\|t\|$ on occupied lengths tend uniformly to zero. As $\sum l^3 C_l\le n^{1+2/16}$, the cubic errors sum to $O(n^{-3/16})$. The error in replacing $\sum l^2 C_l$ by $n(1+n/D)$ costs at most $C d^2 U^2 n^{5/6}=O(n^{-1/24})$. Thus
\[
        g(t)=e^{-V\|t\|^2/2}(1+O(n^{-1/24}))
                               +O(e^{-c n^{1/16}}).                \tag{5}
\]
We use the absolute additional term also when the main term is very small.

## 3. Integration on the torus modulo scalars

By unitary character orthogonality the desired coefficient divided by $B L_\lambda$ is
\[
  \frac{1}{r!(2\pi)^r}\int_{[-\pi,\pi]^r}
       g(t)\,\overline{\phi_\lambda(e^{it})}
                     \prod_{i<j}|e^{it_i}-e^{it_j}|^2\,dt,\qquad
       \phi_\lambda=s_\lambda/L_\lambda .
\]
Here $e^{it}$ denotes the diagonal unitary. The integrand is invariant under simultaneous rotation by homogeneity. Set $t_r=0$, dropping one factor $2\pi$ in the denominator. Project the resulting box orthogonally to $E$ by subtracting the mean, using the same letter $t$ thereafter. Its Euclidean volume element on $E$ satisfies $dt_1\cdots dt_{r-1}=\sqrt r\,d_E t$ for the original variables, by the determinant of $I_{r-1}-\mathbf1\mathbf1^t/r$. The projected box contains the ball of radius $U$ about zero. Outside that ball $\delta(t)\ge U/\sqrt r$, since the original differences from the last angle have absolute value at most $\pi$ and dominate the projected norm after multiplication by $\sqrt r$. Thus (2)–(4) give
\[
       |g(t)|\le e^{-c n^{1/8}/r^3}+C e^{-c n^{1/16}}
                                      \le C'e^{-c' n^{1/16}}.
\]
The other normalized character has modulus at most one. This bounds the outside contribution by the same error since the Weyl measure is a probability. The additive error in (5) contributes as little.

Inside the ball let $\Delta(t)=\prod_{i<j}(t_i-t_j)$ and
$J(t)=\prod_{i<j}\operatorname{sinc}((t_i-t_j)/2)$. The Weyl product is $\Delta(t)^2 J(t)^2$. By the [orbital identity](../random-corners/Fourier.md) the conjugate normalized character times $J(t)$ is the orbital average
\[
            \mathbb E_Q e^{-i\operatorname{tr}
                   (\mathrm{diag}(t)Q\,\mathrm{diag}(y)Q^*)}
\]
for Haar $Q$ in rank $r$, since $t$ is traceless. Also $J(t)=1+O(r\|t\|^2)$ there from the sum of squared pair differences. Thus the only local errors apart from the exponential one are bounded by $O(n^{-1/24})$ times the integral of the scalar Gaussian with weight $\Delta^2$.

## 4. Gaussian evaluation

The integral of $e^{-V\|t\|^2/2}\Delta(t)^2$ on $E$ scales as $V^{-p/2}$, by its dimension $r-1$ and the degree $r(r-1)$ of the squared Vandermonde. Its relative mass beyond $U$ is bounded by
$2^{p/2} e^{-V U^2/4}$ by halving the precision. Here $V U^2\ge c n^{1/8}/r^2$, much larger than $p\le n^{1/50}$. We may extend the Gaussian integral to the whole hyperplane.

At precision one,
\[
             \int_E e^{-\|t\|^2/2}\Delta(t)^2\,d_Et
                   =(2\pi)^{(r-1)/2}\prod_{i=1}^r i!.
\]
Indeed first integrate over all of $\mathbb R^r$, writing $\Delta$ as the determinant of monic Hermite polynomials of degrees zero to $r-1$, up to sign. Their squared norms for $e^{-x^2/2}dx$ are $\sqrt{2\pi}\,j!$ by integration by parts. Expanding the squared determinant gives $r!$ times the product of these norms. Divide by $\sqrt{2\pi}$ for the orthonormal scalar direction. Including the quotient torus factor gives $c_r V^{-p/2}$. Its logarithm is bounded in absolute value by $C r^2\log n$, so all the absolute exponential errors are negligible relative to this factor.

Finally dividing the weighted orbital integral by the scalar Gaussian integral gives exactly $e^{-\|y\|^2/(2V)}$. By [Weyl integration on Hermitian matrices](https://www.dam.brown.edu/people/menon/publications/rmt-2021.pdf#page=27), after separating the scalar coordinate this is the Fourier transform of the isotropic Gaussian of covariance $V^{-1}I$ on traceless Hermitian matrices at $\mathrm{diag}(y)$. The orbital phase has absolute value at most one, so the same absolute error control applies for every label even far from the central region. This proves (1), slightly weakening $1/24$ to $1/25$.

