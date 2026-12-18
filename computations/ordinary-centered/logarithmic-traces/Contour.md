# Uniform cumulant control for one Schur weight coordinate

Local research draft. The key is a disk free of zeros at the scale of the normalized width. The radius is obtained directly by a contour calculation. The size of the logarithm in that disk then uses the variance bound of [Chain](../balanced-flags/Chain.md).

Let $\rho$ be any partition in rank $r\ge2$, with mean $\xi$, variance parameter $x=v_r(\rho)>0$, normalized width $F=B_r(\rho)$ and $w=x/F^2$. Write $X$ for one coordinate of the dimension weight law. Put
\[
              Z(z)=\mathbb E e^{z(X-\xi)},\qquad
              l_i=\rho_i-\xi+(r+1-2i)/2 .
\]
We claim there are absolute constants $c,C>0$ such that for sufficiently large $r$, the analytic logarithm $K(z)=\log Z(z)$ with $K(0)=0$ exists on $|z|\le c/F$ and
\[
 \sup_{|z|\le c/F}|K(z)|\le C w,\qquad
         |K^{(j)}(0)|/j!\le C w(F/c)^j.                             \tag{1}
\]
In particular for $|z|\le c/(2F)$ one has
\[
       K(z)=\frac{V z^2}2+\frac{C_3 z^3}6+O(x F^2 |z|^4),
 \quad V=x(1-1/r),\qquad
       C_3=\frac{2\sum_i l_i^3}{r(r+1)(r+2)}.                       \tag{2}
\]
Remainders can be differentiated up to three times with the corresponding decrease of powers of $|z|$ and absolute changes of constants on a smaller disk.

## 1. The contour

For a vector $h$ with small complex entries put
\[
                 I(h)=\frac1{2\pi i}\oint
                        \frac{e^{r u}\,du}{\prod_i(u-h_i)}
\]
on a positively oriented circle enclosing all entries. Let $l_i^0=(r+1-2i)/2$. The one-variable specialization of the Weyl formula gives
\[
           Z(z)=\frac{I((z l_i/r)_i)}{I((z l_i^0/r)_i)} .           \tag{3}
\]
Indeed expand the alternant at the exceptional eigenvalue $e^z$, divide by the internal Vandermonde at the remaining eigenvalues and take them to one as in [Terminal](Terminal.md). Dividing by dimension leaves a common factor $(r-1)!/(e^z-1)^{r-1}$ times $\sum_i e^{z(\rho_i+r-i)}/\prod_{j\ne i}(\rho_i-\rho_j+j-i)$. The common factor cancels against the formula at the zero partition. Centering supplies the shift $-\xi$ and we can subtract $(r-1)/2$ in both sets of exponents. Residues give (3) for $z\ne0$, and continuity gives it at zero.

There is an absolute $\eta>0$ such that $I(h)\ne0$ for all $|h_i|\le\eta$ and all sufficiently large $r$. In fact choose a saddle $\gamma$ close to one solving
\[
                    \frac1r\sum_i(\gamma-h_i)^{-1}=1.
\]
On $|\gamma-1|=4\eta$ the difference between the left side and $1/\gamma$ has modulus at most $\eta/((1-4\eta)(1-5\eta))<|1/\gamma-1|$ for small enough $\eta$. Rouché's theorem gives the desired root. Put $d_i=1/(\gamma-h_i)$ and $A=r^{-1}\sum_i d_i^2$, so $d_i=1+O(\eta)$ and $A=1+O(\eta)$.

Deform to the vertical line $\gamma+i y$, oriented upward. Closing by a semicircle on the left is justified by the rational decay of order $r$ and bounded exponential on that semicircle. Up to the nonzero factor $e^{r\gamma}\prod_i d_i/(2\pi)$ the integral equals
\[
       \int_\mathbb R e^{iry}\prod_i(1+i y d_i)^{-1}dy
           =\sqrt{\frac{2\pi}{r A}}+O(1/r),                         \tag{4}
\]
using the branch near $A=1$. For $|y|\le y_0$ with a sufficiently small absolute $y_0$, the log integrand is $-r A y^2/2+O(r|y|^3)$ by the saddle equation. Integrating the difference from the Gaussian costs at most $C\int r |y|^3e^{-c r y^2}\,dy=O(1/r)$. For $y_0\le|y|\le4$ every $|1+i y d_i|$ exceeds $1+c_{y_0}$ by choosing $\eta$ sufficiently small. For $|y|\ge4$ use the lower bound $|y|/2$. The two tails are exponentially small. This proves (4) uniformly, so the integral cannot vanish. Since $|l_i|/r\le 2F$, both integrals in (3) are nonzero on an absolute multiple of the claimed disk.

## 2. Controlling the log and the first terms

On this disk, reduced if needed, the real part of $K(z)$ is at most $\log Z(\Re z)\le C x(\Re z)^2\le C' w$ by (2) of Chain. If an analytic function $K$ with $K(0)=0$ has real part at most $M>0$, then $K/(2M-K)$ maps the disk into the closed unit disk. Schwarz's lemma on a disk of half the radius gives $|K|\le 2M$ there. Cauchy's estimates prove (1). This use of the real bound preserves the variance scale even when the two individual integrals in (3) have large quadratic terms.

To extract the cumulants expand $(1-z l_i/(r u))^{-1}$ on a circle. Relative to $I(0)$ the coefficient of $z^j$ in the numerator is
\[
                \frac{h_j(l_1,\ldots,l_r)}{r(r+1)\cdots(r+j-1)}
\]
with $h_j$ complete homogeneous. The sum of the $l_i$ is zero. Hence the second and third complete homogeneous functions are the corresponding power sums divided by two and three. At degree two the difference of the power sums for $l$ and $l^0$ is exactly $(r^2-1)x$. At degree three the staircase contribution vanishes by symmetry. Subtraction of the logarithms therefore gives (2), with the claimed remainders from (1).

## 3. A real tilt and larger imaginary parts

We record a bound used in [Saddle](Saddle.md). Given any sufficiently small fixed $\delta>0$, there is $c_\delta>0$ such that
\[
       |Z(t+i\theta)|/Z(t)\le e^{-c_\delta w},\qquad
       0\le t\le c_\delta/F,\qquad \delta/F\le|\theta|\le\pi .      \tag{5}
\]
On $t=0$ and angular distance from $2\pi\mathbb Z$ at least $\delta/(2F)$ this follows from [Diameter, (1)](../balanced-flags/Diameter.md) since $E$ is comparable to the squared chord distance on a one-coordinate test and the width there is at most $3F$. Write this bound $e^{-c'_\delta w}$. The same angles modulo $2\pi$ are allowed because the centering changes only a scalar of modulus one at real frequencies.

For fixed $\theta$ as in (5) take a rectangle $0\le u\le L$, $|v|\le L$ with $L=\delta/(4F)$ around $i\theta$, parameterized by $u+i(\theta+v)$. On the entire rectangle $\log|Z|\le C_\delta w$ by Chain. On the left edge it is at most $-c'_\delta w$. The function
\[
 B(u,v)=\frac{\sinh(\frac\pi2(1-u/L))}{\sinh(\pi/2)}
                                      \cos\left(\frac{\pi v}{2L}\right)
\]
is harmonic, zero on the other three edges and between zero and one on the left. Thus $\log|Z|/w\le C_\delta-(C_\delta+c'_\delta) B$ by the maximum principle, with zeros of $Z$ allowed by subharmonicity. At $v=0$ and $u/L$ sufficiently small the bound is at most $-c'_\delta/2$. Finally $Z(t)\ge1$ by Jensen. This proves (5).

