# A large gap in the absolute flag integral

Research draft. Let $\nu$ be a nonnegative label of length at most $R$ and let $g=ZP_\pi$ be a phased permutation with support $k\ge2$. Write $\phi_\nu=s_\nu/s_\nu(1^R)$. Here the number of moved sites counts those moved by $\pi$, independently of $Z$.

**Proposition.** Let $1\le u\le v\le R/1024$ and suppose $\nu_u-\nu_{v+1}\ge h\ge C R$. For sufficiently large $R$ and an absolute $C$,
\[
                   |\phi_\nu(g)|\le
                       \exp(-c k u\log(h/R)).                      \tag{1}
\]
The log factor is useful when the gap is much larger than the rank. We give the proof for the absolute value inside the flag average.

## 1. Two parts of the spectrum

Diagonalize $g$. Among its eigenvalues choose a set $B$ of size $L=\lfloor R/64\rfloor$ in an arc of angular radius $1/8$, using a cover by 32 such arcs. There are at least $k/2$ eigenvalues outside the concentric arc of radius $1/2$. Indeed each moved cycle of length $l\ge2$ contributes rotated $l$-th roots of unity, of which at most $\lfloor l/(2\pi)\rfloor+1\le l/2$ lie in the latter arc. Take $q=\max(1,\lfloor k/1024\rfloor)$ of the outside indices in a set $A$. Thus $q\ge c k$ and the two sets have all cross distances at least an absolute positive constant.

Fix $u\le p\le v$. Let $V$ be the first $p$ columns of a Haar unitary in rank $R$, $P=VV^*$ the random projection. On the range of this projection the absolute compression determinant satisfies
\[
 |\det(V^*gV)|^h
  \le\exp(-h\|(I-P)gP\|_{\rm HS}^2/2)
  \le\exp(-c h\|P_{A,B}\|_{\rm HS}^2).
\]
For the first inequality use $\log x\le x-1$ on the squared singular values. For the second, the squared commutator norm is twice the displayed defect by unitarity and equals $\sum_{i,j}|z_i-z_j|^2 |P_{ij}|^2$ in an eigenbasis.

## 2. Integrating a block

Write $D=V_B^*V_B$ for the Gram matrix on rows $B$. Both $D$ and $I-D$ are positive definite almost surely. Conditional on $V_B$, the remaining rows are distributed as $W(I-D)^{1/2}$ for a uniform $p$-frame $W$ in $R-L$ dimensions. This is invariance under unitaries on those remaining rows. Hence
\[
               \|P_{A,B}\|_{\rm HS}^2
                =\operatorname{tr}(W_A D(I-D)W_A^*)
\]
in this realization. The $q$ by $p$ matrix $W_A$ has density at most $(C R)^{pq}$ in complex coordinates.

For detail put $N=R-L$ and expose the columns of the frame one at a time. Given $j-1$ columns with restricted matrix $X$, the next column is uniform on the sphere in their orthogonal complement of complex dimension $m=N-j+1$. Its restriction to $A$ is a linear image of the first $q$ coordinates of a uniform unit vector in $\mathbb C^m$, with image Gram matrix $J=I_q-XX^*$. The first $q$ coordinates have density
$\Gamma(m)(1-\|y\|^2)_+^{m-q-1}/(\pi^q\Gamma(m-q))$
on the unit ball by normalizing independent complex Gaussians. The density at the restricted column $z$ is therefore this constant times
$\det(J-zz^*)^{m-q-1}/\det(J)^{m-q}$ on $J-zz^*\succ0$, by the determinant lemma. Multiplying the conditional densities telescopes. The final determinant has power $N-p-q\ge0$ and is at most one. Each constant is bounded by $(C R)^q$, proving the density bound.

Gaussian integration over all complex $q$ by $p$ matrices now gives
\[
         \mathbb E(|\det(V^*gV)|^h\mid V_B)
                       \le (C R/h)^{pq}\det(D(I-D))^{-q}.           \tag{2}
\]

## 3. The inverse moments

We have $\mathbb E\det(D(I-D))^{-q}\le C^{pq}$. To verify this let $G$ be an $R$ by $p$ standard complex Gaussian matrix with $T=G^*G$. Its polar frame $V=GT^{-1/2}$ is uniform independently of $T$. Thus
$\det(G_B^*G_B)=\det(T)\det(D)$. As in [Separation, Section 2](Separation.md), Gram–Schmidt gives
\[
   \mathbb E\det(D)^{-2q}
      =\prod_{i=1}^p
        \frac{\Gamma(L-i+1-2q)\Gamma(R-i+1)}
             {\Gamma(L-i+1)\Gamma(R-i+1-2q)}
                       \le C^{2pq}.
\]
Each ratio is a product of $2q$ quotients bounded by $R/(L-p-2q+1)$, which is bounded absolutely for large $R$. Replacing $L$ by $R-L$ gives the same estimate for $I-D$. Cauchy–Schwarz proves the claimed inverse moment bound. In (2) we obtain
\[
                  \mathbb E|\det(V^*gV)|^h\le (C R/h)^{pq}.        \tag{3}
\]

## 4. The flag

The normalized Schur character is the Haar average of the product of the leading compression determinants to powers $\nu_p-\nu_{p+1}$, with $\nu_{R+1}=0$, by the highest weight matrix coefficient [Flow, (4)](../balanced-flags/Flow.md). After taking absolute values omit the factors outside $[u,v]$. The sum of the remaining exponents is $h'\ge h$. Apply Hölder with weights $(\nu_p-\nu_{p+1})/h'$ on the nonzero exponents, using (3) at power $h'$ for each. Since $p\ge u$ and $q\ge ck$, increasing the lower constant on $h/R$ so that $\log(h/(CR))\ge\tfrac12\log(h/R)$ proves (1).

