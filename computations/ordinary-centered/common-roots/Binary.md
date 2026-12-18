# A comparison for binary modules by common roots

Research draft, 13 December 2026. Characteristic zero. Independent review pending.

Let $U_j=\mathrm{Sym}^j\mathbb C^2$ and $G(m,t)=\mathrm{Sym}^t U_m$. We identify duals as needed using the binary special linear group. Products of characters mean tensor products. Use $S=\mathrm{Sym}(U_n)$, the coefficient polynomial ring of a binary form $X$ of degree $n$. Let $N$ be a graded, equivariant torsion-free $S$-module with a finite graded free resolution of length at most $n$, with shifts $t$ at position $j$ satisfying
\[
                            t\le c+j.
\]
We can also start with any module and impose these conditions on its truncation in degrees $\ge c$.

**Binary comparison theorem.** Put $a=n+u$, $b=n+k$ with $k\ge u\ge1$. Suppose $c\le a-2u$. For $k-u$ even,
\[
                 N_a G(n+u,k)\succeq N_b G(n+k,u).                 \tag{1}
\]
There is a more precise lower bound for either parity. Write $Z_i$ for the spaces in Section 2. Then
\[
\begin{split}
 N_b G(n+k,u)&=\sum_{i=0}^{\min(u,n)} Z_i G(k+i,u-i),\\
 N_a G(n+u,k)&\succeq\sum_{i=0}^{\min(u,n)} Z_i G(u+i,k-i).
\end{split}                                                       \tag{2}
\]
All $Z_i$ are genuine binary characters. A further term with $i>u$ can be included on the second line whenever $i\le n,k$ and $c\le a-u-i$. For $u=0$ ordinary generation gives (1) directly.

## 1. The calculation with free coefficients

For $p\ge v$ and $w\ge0$ there is a binary character identity
\[
 G(n,p)G(n+v,w)=
 \sum_{i=0}^{\min(n,w)}
           G(n-i,p+w)G(i,p-v-i)G(v+i,w-i),                     \tag{3}
\]
with negative symmetric degrees giving zero. We include a proof which identifies the terms by restriction.

The spaces on the left consist of polynomials on pairs $(X,Y)$ of degrees $n,n+v$ in the binary variables, with coefficient degrees $p,w$. Evaluate successively at
\[
       X=HL,\qquad Y=HQ,\qquad
       \deg(H,L,Q)=(n-i,i,v+i),\qquad i=0,1,\ldots .
\]
Thus we begin with $X$ dividing $Y$ and decrease the required degree of a common factor. In step $i$ evaluate the kernel of the preceding steps. For $i>0$ the resulting polynomial must vanish whenever $L,Q$ have a common root. Thus it is divisible by the resultant, of bidegree $(v+i,i)$ in $L,Q$. For instance after pulling back to linear factors, divisibility follows from the pair bracket of each root of $L$ with each root of $Q$. The product is symmetric on each set of roots, and after division a symmetric polynomial in roots of equal degree per point is a coefficient polynomial by binary factorization. When $i=0$ dehomogenize the constant $L$ to $1$ throughout and omit the resultant. After division the possible space is bounded by the $i$th term on the right. For $p-v-i<0$ or $w-i<0$ and $i>0$ it is zero. At $i=n$ the generic pair is tested.

Here is the spanning assertion used for the reverse inclusion. On binary forms $H,F$ of degrees $m,l$, the product of forms of coefficient degree $s$ on $H$ and degree $t$ on $HF$ spans the whole bidegree $(s+t,t)$ on $H,F$ whenever $s\ge l$. For $m=0$ this is immediate. Otherwise on $\mathbb P^m$ use the dual of multiplication by the universal form
\[
      0\to E\to U_{m+l}^*\mathcal O\to U_l^*\mathcal O(1)\to0.
\]
The degree-$t$ Koszul resolution after twisting by $s$ needs $H^j(\wedge^j E(s))=0$ for $1\le j\le\min(m,t)$. Use $\wedge^j E(s)=\wedge^{m-j}E^*(s-l-1)$ and the exterior-power resolution from the dual sequence. All its twists $s-l-1-h$ for $0\le h\le m-j$ are at least $-m$. This proves the vanishing and hence surjectivity. In step zero this assertion alone suffices since $p\ge v$.

For $i>0$ use the maximal minors of the map
\[
  U_{v+i-1}\oplus U_{i-1}\longrightarrow U_{n+v+i-1},\qquad
                      (R,T)\longmapsto RX+TY .
\]
They have coefficient bidegree $(v+i,i)$ and vanish on all preceding steps by the larger common factor. In step $i$ they split into the resultant of $L,Q$ and the maximal minors of multiplication by $H$ on $U_{v+2i-1}$. The latter minors span all degree $v+2i$ polynomials on $H$. Indeed with consecutive columns starting at zero, the entry of row $s$ and column $j$ is $h_{s-j}$ with out-of-range coefficients zero. For increasing chosen rows, the diagonal term uniquely minimizes the sum of squared subscripts by strict rearrangement. These terms run once through the degree $v+2i$ monomials, giving a triangular basis.

Multiply the minors by arbitrary forms of degrees $p-v-i,w-i$ on $X,Y$. After removing the resultant, the degree $v+2i$ on $H$ allows first the split of $L$, then that of $Q$ by the spanning assertion. This produces the entire indicated term. Successive restriction and semisimplicity now prove (3).

For later use extend $G(m,t)$ in the second argument to **all integers** as the equivariant Euler characteristic of $\mathcal O(t)$ on $\mathbb P^m$. This agrees with
\[
                   \prod_{j=1}^m\frac{[t+j]}{[j]},\qquad
            [j]=\frac{z^j-z^{-j}}{z-z^{-1}}.
\]
For $-m\le t<0$ both sides vanish. Further left use Serre duality, and for $m=0$ the product is one. With this convention (3) holds as a virtual character for every integer $p$. Both sides are Laurent polynomials in $z^p$ over the rational function field in $z$ and agree for infinitely many $p$. For $p\ge v$ no term of the sum changes under the new convention.

## 2. The common coefficient space

For $0\le i\le\min(u,n)$ let
\[
      \pi_i:\mathbb P^{n-i}\times\mathbb P^i\longrightarrow\mathbb P^n,
             \qquad (H,L)\longmapsto HL.
\]
The map is finite flat. Indeed it is proper with finite fibers by factorization with multiplicities. On the open set where a fixed point of the line is not a root, take monic coordinates. The ordered-root polynomial ring is free over the symmetric coefficient ring by the elementary symmetric polynomial basis theorem, and taking invariants under the two block permutations is a direct summand. Thus the algebra of the product is flat there. These opens cover.

Let $\mathcal N$ be the sheaf of $N$ and set
\[
         Z_i=H^0(\pi_i^*\mathcal N\otimes\mathcal O(a+k,a-u-i)).
\]
For any free summand in position $j$ of shift $t$, its line bundle after this operation has degrees
\[
                         a+k-t,\quad a-u-i-t.
\]
Both are at least $-j$. Hence all its positive cohomology groups in degrees $\ge j$ vanish by Künneth. For $j=0$ there is also no positive cohomology. The pulled-back resolution is exact by flatness. By the cohomology of this resolution the space of sections is spanned from the degree-zero term of the resolution, and the higher cohomology of the resolved sheaf vanishes. Explicitly in the first spectral sequence with entries in positions $(-j,q)$ all positive total degrees vanish and the only possible total degree zero is $(0,0)$. In particular the character of $Z_i$ is the alternating sum over free summands of
\[
               G(n-i,a+k-t)\ G(i,a-u-i-t)                        \tag{4}
\]
with the extended convention. We use the same definition and proof for extra $i\le n,k$ with $c\le a-u-i$.

To compute $N_b G(n+k,u)$ apply (3) with $p=b-t,v=k,w=u$ on each summand of a free resolution. The extended convention agrees with the module dimension in degree $b$ since $t\le c+n\le b+n$. The two factors in (4) result, using $b+u=a+k$ and $b-k=a-u$. Summing gives the first line of (2).

For the other inequality, repeat the restrictions of Section 1 with $v=u,w=k$, now on $N_a G(n+u,k)$ as sections. It suffices to exhibit the indicated images, with no need to describe the entire kernel. On each free generator of shift $t$ we have $p=a-t\ge2u$. Apply the maximal-minor construction, or the spanning assertion for $i=0$. The resulting elements in the image of the free presentation vanish on all preceding restrictions. On the step in question the resulting sections give, after removing the common resultant, exactly the products from the degree-zero term of the resolution for $Z_i$, tensored by $G(u+i,k-i)$. Together these span $Z_i G(u+i,k-i)$. Pullback preserves the injection of the torsion-free sheaf into its generic vector bundle after clearing denominators, so multiplication by the resultant is injective. When $i=0$, the constant factor of $\mathbb P^0$ is immaterial. This proves the second line of (2). The same construction includes any stated extra layers.

## 3. Comparing the remaining factors

For $k-u$ even and $W=U_{k+u-1}$, the representation $W$ has an invariant symplectic form. The binary Vandermonde identification gives
\[
              G(k+i,u-i)=\bigwedge^{u-i}W,\qquad
              G(u+i,k-i)=\bigwedge^{u+i}W.
\]
Indeed dividing alternating binary polynomials of site degree $k+u-1$ by their Vandermonde gives the symmetric power of the residual degree, followed by binary reciprocity. Multiplication by the $i$th power of the inverse symplectic bivector is injective between these exterior powers because $(u-i)+(u+i)\le\dim W$. This follows from the usual $\mathfrak{sl}_2$ action of wedge and contraction, or by tensoring the two-dimensional symplectic planes, each of whose exterior algebra is a doublet and two trivial representations. The map is equivariant and proves (1).

For odd $k-u$ the invariant bilinear form on $W$ is symmetric. The two lines of (2) remain true, but comparison of the last factors alone can fail. The general sufficient test is nonnegativity of every binary multiplicity of the difference of the two sums, with any available extra layers included.

