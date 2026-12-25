# A supply of rotations on pure linear sites

Companion to [the quadratic comparison](Proof.md). Let $K=\mathrm{SO}(3)$ act on complex tensors, and write $H_m$ for its irreducible of spin $m$, of dimension $2m+1$. The module $H=H_3$ is the seven-dimensional space of traceless symmetric cubics. These are the pure linear core coordinates that survive on a slice at the identity quadratic.

## 1. The multiplicity estimate

**Lemma.** Fix a nonnegative integer $M$. Suppose a partition $\zeta=(l,\eta)$ has length at most seven, $|\eta|\le M$. If $l\ge 200(M+1)$ and $0\le m\le l/28$ is integral, there are at least
$$
                          (l/60)^3(2m+1)                            \tag{1}
$$
copies of $H_m$ in $\mathbb S_\zeta H$.

### An explicit frame on the cubics

Let $F=\mathbb C^3$, with its standard bilinear form. Write a point of $H^*$ as a symmetric traceless tensor $z=(z_{ijk})$. Form the matrix $A$ and three vector-valued polynomials
$$
     A_{ij}=\sum_{k,h}z_{ikh}z_{jkh},\qquad
     v_i=\sum_{j,k} z_{ijk}A_{jk},\qquad w=Av,\qquad u=Aw .
$$
The three vectors are rotation equivariant of degrees $3,5,7$. We use the scalar invariants
$$
   f_2=\operatorname{tr} A,\quad f_4=\operatorname{tr}(A^2),\quad
   f_6=\det A,\quad f_{10}=w\cdot w,\quad f_{15}=\det(v,w,u).
$$
The subscripts are degrees. Take $z^0$ with independent coordinates
$$
       (z_{111},z_{112},z_{113},z_{122},z_{123},z_{222},z_{223})
                         =(1,1,0,1,1,0,0).
$$
The others are fixed by symmetry and $z_{i33}=-z_{i11}-z_{i22}$. At this point the vectors are $(-2,8,14),(20,10,152),(250,-144,1804)$ and the five invariants are $28,338,380,23604,-139816$. In particular the vectors form a basis. The derivatives of the first four invariants in the first four coordinates, with one row per coordinate, are
$$
     \begin{pmatrix}
     14&368&368&50992\\
     12&324&292&76952\\
     0&24&-140&16672\\
     18&420&808&49664
     \end{pmatrix}.
$$
Its determinant is $40267008$, so $f_2,f_4,f_6,f_{10}$ are algebraically independent. All entries can be obtained by differentiation of the displayed contractions or [integer interpolation](frame.py).

### Two consequences

Put $R=\operatorname{Sym} H$. Let $V$ be a summand of $F^{\otimes r}$ as a rotation module. Evaluation of the polynomial factor at $z^0$ maps
$$
      (R_x\otimes H_m^*\otimes V)^K\quad\text{onto}\quad H_m^*\otimes V
                     \qquad (x\ge 7(m+r)+14).                       \tag{2}
$$
Indeed $H_m^*$ is a summand of $F^{\otimes m}$. In $F^{\otimes (m+r)}$ the values of products of the three vector polynomials span by the basis property. Each product has degree at most $7(m+r)$. Homogenize each separately to degree $x$ by a monomial in $f_2,f_{15}$ nonzero at $z^0$, scaled there to one. Every integer at least 14 is a nonnegative combination of 2 and 15. Equivariant projection proves (2).

For every nonnegative even $y$,
$$
                 \dim R_y^K\ge (1+\lfloor y/20\rfloor)^3 .          \tag{3}
$$
Indeed vary the exponents of $f_4,f_6,f_{10}$ independently from zero to $\lfloor y/20\rfloor$ and fill with powers of $f_2$. The monomials are independent by the Jacobian calculation.

### Putting back the bounded tail of the label

Put $l_0=\eta_1$ or zero when $\eta$ is empty. Realize $\mathbb S_{(l_0,\eta)}H$ as the highest polynomials of the given column weight in the matrix algebra on seven copies of $H^*$. Call this space $V$. Multiplication by polynomials in $R$ on the first column adds just to the first part. Some $v_0\in V$ has nonzero evaluation on a frame with first point $z^0$. Indeed choose an adapted basis and use products of leading minors. The empty type uses one. Since $H$ is a summand of $F^{\otimes 3}$, we may take $r=3(l_0+|\eta|)\le6M$ in (2).

Choose $y=2\lfloor(l-l_0)/4\rfloor$, $x=l-l_0-y$. Then $y\ge l/3$ and $x\ge(l-M)/2\ge 7(m+r)+14$ in the stated range. Apply (2) to prescribe $2m+1$ values consisting of a basis of $H_m^*$ tensored with $v_0$. Multiply the first-column polynomial into the matrix algebra. The resulting $H_m^*$-valued polynomials are independent over its fraction field since their values at the chosen frame form a basis up to a nonzero common scalar. Multiply each independently by the invariants in (3) of degree $y$. The resulting tensors belong to
$$
                         (H_m^*\otimes\mathbb S_\zeta H)^K .
$$
Their independence proves (1). $\square$

## 2. Adding a bounded number of short columns

Suppose
$$
       D_{t,\mathbf h}(Y)=\bigwedge^t Y
                              \otimes\bigotimes_{i=1}^4\bigwedge^{h_i}Y,
                  \qquad 0\le h_i<k,\qquad s=t+\sum h_i
$$
with $k$ fixed. Every type in this module has width at most five. Its transpose $\zeta$ has first part at least $t$ and at most $s$, with remaining size at most $4k$. Each multiplicity is bounded independently of $t$ by successive vertical Pieri, since one adds only boundedly many boxes after the first column and the width stays bounded. More explicitly the number of choices at each step is at most $(k+1)^5$ by counting increments to column heights.

By exterior Cauchy on $\bigwedge^s(H\otimes Y)$ and the lemma, for $t\ge200(4k+1)$ and $0\le m\le c_0 t$ with $c_0=1/28$ we have an inclusion of row representations
$$
      \operatorname{Hom}_K(H_m,\bigwedge^s(H\otimes Y))
          \ \supseteq\ D_{t,\mathbf h}(Y)^{\oplus\lfloor c t^3(2m+1)\rfloor}.
                                                                    \tag{4}
$$
One can take $c=60^{-3}(k+1)^{-20}$ by the preceding bound on multiplicities. This includes all ties among the other column sizes. Types too long for $Y$ simply make no contribution.
