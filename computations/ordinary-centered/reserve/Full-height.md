# A full-height comparison at gap two

Local proof draft. Keep $s\ge1$, $a=2s$, $b=2s+2$ and
\[
             \lambda=((b+3)^s,(b-3)^s).
\]
This has equal deviation partitions $(3^s)$, and $c=3s$. It lies outside (30) of [Three.md](Three.md).

**Theorem F.** The ordinary inequality holds on this family for every $s$. The source is one if $s$ is even and zero if $s$ is odd. For even $s$ we prove
\[
           [s_{((s+2)^6,\,2^{2s-1})}]\, h_{2s+2}[e_5]>0 .      \tag{33}
\]
All multiplicities here are over characteristic zero.

Complement in the rectangle of width $b+3$ with respectively $a$ and $b$ rows. The site weights become three and five and both permutation characters are sign. Indeed the determinant exponent $b+3$ is odd. The complement in the source is $(6^s)$, and in the target it is $((b+3)^2,6^s)$. Transposing exchanges the outer exterior powers with symmetric powers and the inner odd symmetric powers with exterior powers. Thus the source is $[s_{(s^6)}]h_{2s}[e_3]$ and the target is the coefficient in (33).

## Exact source

Let $V=\mathbb C^6$ with basis $e_i$ and split $V$ into the first and last three coordinates. Write $p=e_1\wedge e_2\wedge e_3$ and $q=e_4\wedge e_5\wedge e_6$. The orbit of $\omega=p+q$ in $\bigwedge^3 V$ is dense. Its tangent space contains both pure summands by scaling each block. The off-diagonal blocks of the Lie algebra replace one factor in $p$ or $q$ by a vector in the other block. This gives all eighteen mixed basis elements, proving the claim by the full-rank differential.

A polynomial map $\bigwedge^3 V\to(\det V)^s$ equivariant under $\mathrm{GL}(V)$ has degree $2s$ by scalar matrices. These maps count the required multiplicity by polarization. Such a map is determined by its value at $\omega$, so the dimension is at most one. Interchanging the two three-dimensional blocks fixes $\omega$ and has determinant minus one, forcing zero for odd $s$.

To construct the map for even $s$, use the natural identification $\bigwedge^5 V\simeq V^*\otimes\det V$ sending $z$ to the function $v\mapsto v\wedge z$. Define
\[
        K_w:V^*\longrightarrow V^*\otimes\det V,\qquad
                 \alpha\longmapsto(\iota_\alpha w)\wedge w .
\]
Then $\operatorname{tr}(K_w^2)$ takes values in $(\det V)^2$, using the tensor extension for the second application. At $w=\omega$ the first three dual basis vectors have eigenvalue $p\wedge q$ and the last three have its negative, as follows directly by exterior multiplication. Thus the trace is $6(p\wedge q)^2$. Its $s/2$ power supplies the desired map. This proves the assertion about the source.

## A polynomial from a contracted exterior power

Let $k\ge1$, $m\ge1$, and put
\[
                n=2km+1,\qquad e=2k+2 .
\]
Assume $n-e\ge m$. We prove
\[
     [s_{(m^e,1^{n-e})}]\, h_{2m-1}[e_{2k+1}] \ \ge1 .           \tag{35}
\]

Let $V$ have dimension $n$ and $\pi:V\to E$ be a quotient of dimension $e$. Write $L=\det E$. For $w\in\bigwedge^{2k+1}V$ the element $(\bigwedge^{e-1}\pi)(w)$ defines a covector on $E$ with values in $L$. Pull back to get
\[
   \phi_w(v)=\pi(v)\wedge\big(\bigwedge^{e-1}\pi\big)(w),
                   \qquad \phi_w\in V^*\otimes L.
\]
Define $B_w=\iota_{\phi_w}w\in\bigwedge^{2k} V\otimes L$, a quadratic function of $w$. The $m$-fold exterior product has degree $2m$ in $w$ and lies in
\[
      \bigwedge^{n-1} V\otimes L^m
                 \simeq V^*\otimes\det V\otimes L^m .
\]
Whenever $\phi_w\ne0$, contraction twice by the same covector gives zero, so $B_w$ belongs to the exterior power of $\ker\phi_w$ up to the line factor. Hence under this last identification $B_w^{\wedge m}$ is proportional to $\phi_w$. We claim that the ratio
\[
               B_w^{\wedge m}=\phi_w\otimes R(w)                  \tag{36}
\]
is polynomial, with $R(w)\in\det V\otimes L^{m-1}$. Choose bases adapted to the quotient and trivialize the lines. The $e$ coordinates $\phi_i$ on the quotient are independent linear forms in $w$. Write $H_i$ for the coordinates of the left side. The identities $\phi_i H_j=\phi_j H_i$ hold on a dense open set, hence everywhere. For two distinct quotient indices the forms are coprime, so $\phi_i$ divides $H_i$, and the resulting quotients agree. Off the quotient the coordinates $H_i$ vanish identically. This proves (36) in the polynomial ring. Uniqueness makes the ratio equivariant under all automorphisms preserving $\ker\pi$, with precisely the two line factors above.

It remains to exclude zero. Split $V$ as the sum of a lift of $E$ and $W=\ker\pi$. Fix a basis $e_1,\ldots,e_{2k+2}$ in the lift, set $p=e_1\wedge\cdots\wedge e_{2k+1}$ and $z=e_{2k+2}$. Partition the basis other than $z$ into $m$ groups of size $2k$ each with at least one basis vector of $W$ per group. This is possible because $\dim W\ge m$. Let $B$ be the sum of their ordered exterior products. Set
\[
                             w=p+z\wedge B .
\]
Its projection is $p$, so $\phi_w$ is the coordinate covector of $z$ up to sign and the line factor. Thus $B_w=\pm B$ up to that factor and $B^{\wedge m}$ is $m!$ times a nonzero volume element in the hyperplane. Here the even degree $2k$ ensures that the terms commute.

Finally consider the polynomial $R$ of degree $2m-1$. For clarity, in the ordered basis with the quotient first, a lower triangular matrix $g$ acting on $w$ gives
\[
            R(gw)=(\det g)\det(g_E)^{m-1}R(w).
\]
Here $g_E$ is the first diagonal block. Equivalently the corresponding linear functional on $\operatorname{Sym}^{2m-1}(\bigwedge^{2k+1}V)$ is a lowest vector in its dual of weight $-(m^e,1^{n-e})$. The original representation therefore contains the highest label in (35). This fixes the choice of quotient and the direction of the triangular action.

## The target at gap two

For even $s\ge2$ take $k=2$ and $m=(s+2)/2$, so $n=2s+5$, $e=6$, $n-e=2s-1\ge m$. The square of $R$ is nonzero. It has polynomial degree $2s+2$ and doubles the label in (35) to $((s+2)^6,2^{2s-1})$. This proves (33), finishing the comparison. In particular there is no small positive even exception.

Taking $k=1$ instead gives a related, smaller construction at $n=s+3$ with $e=4$ and the same $m$. Here the size condition is $s-1\ge(s+2)/2$, valid for even $s\ge4$. In this case the coefficients of $B_w^{\wedge m}$ are the maximal Pfaffians up to a common factorial and signs. The square gives the label $((s+2)^4,2^{s-1})$ in $h_{2s+2}[e_3]$. The direct proof used the fourth exterior power after contraction, so it does not require this smaller construction.

This result compares one family of shapes. For general inputs with larger source multiplicities the single vector of (35) would not by itself suffice.

