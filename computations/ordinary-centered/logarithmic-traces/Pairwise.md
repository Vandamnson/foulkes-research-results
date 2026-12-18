# A character estimate at all angular scales

Local research draft, 14 December 2026. For a unitary $g$ with eigenvalues $z_i$, use $W=1+(\lambda_1-\lambda_n)/n$, $D_n=s_\lambda(1^n)$ and $v=(L+R)/(n^2-1)$ as in [Lower](Lower.md). We prove
\[
 \boxed{\displaystyle
    |\phi(g)|=\frac{|s_\lambda(g)|}{D_n}
       \le \exp\left(-\frac{c v}{n}
             \sum_{i,j}\frac{|z_i-z_j|^2}{1+W^2|z_i-z_j|^2}\right).} \tag{1}
\]
The constant is absolute. [Diameter](../balanced-flags/Diameter.md) used a single denominator for the whole spectrum. Here each pair contributes according to its own separation.

## 1. A multiplier on matrices

Diagonalize $g$ and subtract the smallest part of the label by a determinant twist. Write $\Delta X=gXg^{-1}-X$. Put $d_{ij}=|z_i-z_j|$ and set
\[
   \|X\|_a^2=\sum_{i,j}\frac{d_{ij}^2|X_{ij}|^2}{1+W^2d_{ij}^2},
   \qquad
   \|X\|_b^2=\|X\|_2^2+W^2\|\Delta X\|_2^2 .
\]
Here $\|\cdot\|_2$ is Hilbert–Schmidt norm, $\|\cdot\|$ operator norm. The first quantity is a seminorm. Define
\[
          (MX)_{ij}=m(z_i/z_j)X_{ij},\qquad
          m(z)=\frac{z-1}{1+W^2|z-1|^2}\quad(|z|=1).
\]
The following estimates will be used:
\[
 \begin{gathered}
 \|MX\|_b=\|X\|_a\le W^{-1}\|X\|_2,\quad
 |\operatorname{tr}((\Delta X)^*Y)|\le\|X\|_a\|Y\|_b,\\
 \|MX\|\le C\|X\|/W,\qquad
 \|XY\|_b\le C(\|X\|\|Y\|_b+\|X\|_b\|Y\|).                          \tag{2}
 \end{gathered}
\]
The Hilbert–Schmidt assertions follow entrywise and the product estimate follows from $\Delta(XY)=(\Delta X)gYg^{-1}+X\Delta Y$. For the operator estimate, choose $0<r<1$ with $r+r^{-1}=2+1/W^2$. On the circle,
\[
  (1+W^2|z-1|^2)^{-1}=(1+4W^2)^{-1/2}\sum_{l\in\mathbb Z} r^{|l|}z^l
\]
by the geometric series. Multiplication by $z-1$ takes first differences of the Fourier coefficients. Their absolute sum is $2/\sqrt{1+4W^2}$ by monotonicity on each side. Each $z^l$ acts by isometric conjugation by $g^l$, proving the bound. Also $|m(z)|\le1/(2W)$ and $|m(z)-m(z')|\le C|z-z'|$, by differentiating the real planar map $x\mapsto x/(1+W^2|x|^2)$.

## 2. Deformation

Use the holomorphic cycle of [Flow, Sections 2 and 3](../balanced-flags/Flow.md). With $U$ the starting Haar unitary, define
\[
 H_0=U\operatorname{diag}((\lambda_i-d)/n)U^*,\quad
 H_t=V_t H_0 V_t^{-1},\quad V_t'=\alpha M(H_t)V_t,\quad V_0=I .
\]
Take $\alpha>0$ a sufficiently small absolute constant. The multiplier is fixed, complex linear, and sends Hermitian matrices to Hermitian matrices. It does not depend on the deformed frame. Write $D=\|H_0\|_a$. By (2), continuation with $\|H_t\|\le2W$ gives $\|V_t-I\|+\|V_t^{-1}-I\|\le C\alpha$ up to time one. In Hilbert–Schmidt norm,
\[
           \|H_t'\|_2\le C\alpha W\|H_t\|_a .
\]
Since $\|\cdot\|_a\le\|\cdot\|_2/W$, Gronwall gives $\|H_t\|_a\le C D$ and $\|H_t-H_0\|_a\le C\alpha D$. Applying (2) to the integral equation for $V_t-I$ now gives
\[
 \|V_t-I\|_b\le C\alpha D,\qquad
             \|Z-\alpha M(H_0)\|_b\le C\alpha^2 D,\quad Z=V_1-I . \tag{3}
\]
Indeed the product $M(H_t)(V_t-I)$ has $b$-norm at most $C\|V_t-I\|_b+C\alpha D$. Integrate first for $V_t-I$ and then subtract the linear term using the bound on $H_t-H_0$.

The divergence of the vector field in right trivialization equals $\alpha\operatorname{tr}(C_g H_t)$, with diagonal entries
\[
                       (C_g)_{ii}=\sum_l(m(z_l/z_i)-m(z_i/z_l)).
\]
This follows by tracing $X\mapsto M([X,H_t])$ in matrix units. These entries are purely imaginary, and their pairwise differences have modulus at most $C n\min(d_{ij},1/W)$ by the bounds on $m$. Consequently $\|[H_t,C_g]\|_2\le C n\|H_t\|_a$. The initial divergence has zero real part. Its derivative has modulus
\[
             \alpha^2|\operatorname{tr}([H_t,C_g]M(H_t))|
                                    \le C n\alpha^2 D^2.
\]
Thus the logarithm of the modulus of the holomorphic Jacobian is at most $C n\alpha^2 D^2$.

## 3. Compression estimates

Let $G=V_1^{-1}gV_1$ and $P_h$ be the original rank $h$ flag projectors with gaps $m_h=\lambda_h-\lambda_{h+1}$, $\lambda_{n+1}=0$. From (3),
\[
 \|G-g\|_2\le C\alpha D/W,\qquad
       \|G-g-[g,Z]\|_1\le C\alpha^2D^2/W ,
\]
using $G-g=V_1^{-1}[g,Z]$ and the Hilbert–Schmidt product inequality for trace norm. As in [Diameter, (3)](../balanced-flags/Diameter.md), each log absolute compression determinant is at most
\[
       \tfrac12\operatorname{tr} P_h(G^*G-I)
                            -\tfrac12\|(I-P_h)GP_h\|_2^2 .
\]
In the first terms sum with multiplicity, using $\sum_h m_h P_h=nH_0+dI$ of norm at most $nW$. The result is
\[
 \begin{split}
      \operatorname{Re}\operatorname{tr}((nH_0+dI)g^*[g,Z])
                        +O(n\alpha^2D^2)
      &=-n\operatorname{Re}\operatorname{tr}((\Delta H_0)Z)
                        +O(n\alpha^2D^2)\\
      &=-n\alpha D^2+O(n\alpha^2D^2).
 \end{split}
\]
Indeed $\Delta H_0$ is Hermitian, $\operatorname{tr}((\Delta H_0)^*M(H_0))=D^2$, and (2) controls the pairing with the remainder in (3). For the second terms, use $\|x+y\|^2\ge\|x\|^2/2-\|y\|^2$ and $\sum_h m_h\le nW$. The contribution is at most $-F_g/2+C n\alpha^2D^2$, where $F_g=\tfrac12\sum_h m_h\|(I-P_h)gP_h\|_2^2$. Including the Jacobian, choose $\alpha$ sufficiently small and obtain
\[
           |\phi(g)|\le \mathbb E\exp(-F_g/2-n\alpha D^2/2).       \tag{4}
\]

## 4. Haar averaging

We have $F_g=\tfrac14\sum_h m_h\|\Delta P_h\|_2^2$ since the two off-diagonal blocks of a unitary about a projection have equal squared Hilbert–Schmidt norms. Hence it majorizes $F_*=\tfrac14\sum_h m_h\|P_h\|_a^2$. Set $Y=F_*+nD^2$. Its gradient satisfies $\|\nabla Y\|_2^2\le C nY$. In a unit tangent direction the derivatives of $P_h,H_0$ have Hilbert–Schmidt norms at most $2,2W$ respectively. In the seminorm they are at most $2/W,2$, so differentiating the sum of squared norms and applying Cauchy–Schwarz gives the assertion. The function is scalar-invariant. By the relative logarithmic Sobolev estimate [Relative, (4)](../balanced-flags/Relative.md), (4) is at most $\exp(-c\mathbb E Y)$, using a small enough fixed exponent.

For $i\ne j$ the mean squared $(i,j)$ entry of $P_h$ is $h(n-h)/(n(n^2-1))$, and that of $H_0$ is $L/(n^2(n^2-1))$ by the Haar second moments in Flow. Thus
\[
          \mathbb E Y=\frac{L+R/4}{n(n^2-1)}
                         \sum_{i,j}\frac{d_{ij}^2}{1+W^2d_{ij}^2}.
\]
This proves (1). All pairwise denominators are fixed before the deformation.

