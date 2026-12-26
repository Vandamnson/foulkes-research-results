# Alternating forms and independent polarization

Use $U=\mathbb C^{2n}$, $D=\det U$, $B=\bigwedge^{2n-2}U=D\otimes\bigwedge^2 U^*$ and $F=\mathbb C^f$. All algebras are over $\mathbb C$. Choosing a volume, a point of $(F\otimes B)^*$ is an $f$-tuple $A=(A_i)$ of alternating bivectors. Regard them as skew matrices. Write $A(w)=\sum w_i A_i$ and $P(w)=\operatorname{Pf} A(w)$, using the top exterior power divided by $n!$. This scalar polynomial represents the point on a generating space $\operatorname{Sym}^n F\otimes D^{n-1}$. Indeed each factor in the algebra has a $D$ twist and the full Pfaffian on the untwisted generators transforms by $D^{-1}$.

## 1. The source

For completeness consider the skew matrix of the untwisted variables. Order the basis so the nested leading principal Pfaffians $\pi_i$ of size $2i$ are highest for the triangular group, reversing the flags when passing to the dual representation. The open set where all $\pi_i\ne0$ is a single triangular orbit. Successively clear the two leading positions by triangular congruence using the nonzero skew pivot, and scale the resulting two by two blocks on the diagonal. This proves the orbit assertion and also shows that a triangular eigenfunction is determined by its value at one point of the orbit.

Any polynomial highest vector in degree $N$ thus restricts on the block diagonal with blocks of parameters $x_1,\ldots,x_n$ to one monomial $\prod x_i^{m_i}$ up to scalar. Its powers are nonnegative, sum to $N$ and are decreasing in the chosen order by dominance, since each coordinate of a pair has the same diagonal weight. Conversely the product $\prod_i\pi_i^{m_i-m_{i+1}}$, with $m_{n+1}=0$, realizes this monomial. This proves the multiplicity-free decomposition. Dualizing and restoring the $D^N$ twist gives the highest weights $(N-m_n,N-m_n,\ldots,N-m_1,N-m_1)$ used in [the reduction](Proof.md#3-a-single-alternating-form-at-even-width).

In particular for $\omega_n=0$ and $z=|\omega|$ the subspace $H_\omega\subset\operatorname{Sym}^z B$ is spanned by the row translates of the product of the proper Pfaffians with exponents $\omega_i-\omega_{i+1}$. Different $\omega$ here have distinct restricted $\mathrm{SL}(U)$ types, since the last index is zero and the successive differences recover $\omega$.

## 2. Independence of the coefficients

For $f=2$, every binary form of degree $n$ is a product of linear forms and occurs as $P$ by taking block diagonal $A(w)$. For $n=2$ and $f\le4$, the Pfaffian is a nondegenerate quadratic form on a space of dimension six. Up to scalar the $P$ coefficients are the Gram entries for its pairing, which can take arbitrary nonsingular symmetric values by congruence. Thus in either range all coefficients are algebraically independent.

The same conclusion holds at $f=n=3$. Use a six by six skew matrix with zero diagonal blocks and off-diagonal blocks $M,-M^{\mathsf t}$, where $M$ is a three by three matrix of linear forms. Its Pfaffian is $\pm\det M$. At
$$
                M=\begin{pmatrix}0&-w_3&w_2\\w_3&0&-w_1\\-w_2&w_1&0\end{pmatrix}
$$
the cofactor matrix is $ww^{\mathsf t}$. Varying one entry by a linear form gives all cubic monomials among the derivatives. Thus the coefficient map has a surjective differential and dense image.

## 3. Independent harmonic factors

Suppose $f=2$ or $n=2,\ f\le4$. There is a natural multiplication map
$$
    \operatorname{Sym}^z F\otimes H_\omega\longrightarrow
                           \operatorname{Sym}^z(F\otimes B)                   \tag{A}
$$
sending $w^z\otimes v$ to $v(A(w))$ in evaluation notation. For any finite list of distinct $\omega$ as above, the direct sum of these spaces maps **injectively over the polynomial ring of $P$ coefficients**. This includes independence of all basis elements with coefficients in that ring. Additional independent cubic variables may be adjoined.

It suffices first to exhibit a tuple $A$ for which the restriction
$$
                    H_\omega\longrightarrow\operatorname{Sym}^z F^*,
                             \qquad v\mapsto v(A(w))                        \tag{B}
$$
is surjective.

**Binary pencils.** Take the block diagonal matrix with nonproportional nonzero linear forms $L_1,\ldots,L_n$ on its blocks. For each $i<n$ the products $\prod_{j\in J}L_j$ with $|J|=i$ span the binary forms of degree $i$. Already the $i+1$ products omitting one of the first $i+1$ forms are independent by evaluation at their respective zeros. Consequently products of these choices over the columns of $\omega$ span all forms of degree $z$. We check that every such product occurs in the linear span in (B), even when the subsets are not nested.

Write the skew matrix in off-diagonal blocks as in Section 2 with $M=\operatorname{diag}(L_1,\ldots,L_n)$. Under separate basis changes on the two halves, the initial Pfaffians in the highest product restrict, up to signs, to the corresponding initial minors of $R M S^{\mathsf t}$ for arbitrary invertible $R,S$. Take $S=R$ real with all relevant minors nonzero. Cauchy–Binet gives each minor as a sum of the above products with strictly positive coefficients. Replace $L_j$ by $t_j L_j$, achieved by scaling one half of the basis. Every monomial in the $t_j$ resulting from choices of subsets has coefficient a positive multiple of its associated product in the $L_j$, since the powers of the $t_j$ specify all powers of the $L_j$. Coefficient extraction belongs to the span of evaluations at nonzero scalars by ordinary interpolation. All these evaluations are translates in the same row representation, up to a nonzero scalar from the determinant twist. This proves surjectivity.

**Four positions.** For $n=2$, $H_\omega$ is generated by powers of the first Pfaffian. Its translates supply $z$-th powers of the linear functionals on the six-dimensional skew space corresponding to nonzero decomposable two-forms. These functionals are exactly the nonzero isotropic vectors for the dual quadratic pairing, by the rank criterion for a four by four alternating matrix. Choose the image of $F$ under $A$ to be a nondegenerate $f$-plane. Every nonzero functional there is the restriction of an isotropic functional, since on the nonzero orthogonal complement a vector of any prescribed square can be added over $\mathbb C$. Powers of all linear forms span the homogeneous polynomials. This proves (B) also for $f>2$.

Finally surjectivity is open and holds simultaneously for the finite list. On the row orbit under $\mathrm{SL}(U)$, evaluation of (A) is equivariant into functions on that orbit. For a fixed $\omega$ there is no kernel, since any nonzero submodule of the domain would contain a copy $v_0\otimes H_\omega$ for some $0\ne v_0\in\operatorname{Sym}^z F$ by irreducibility and Schur's lemma. Evaluation at $A$ rules this out by (B). Different $\omega$ give distinct types. The $P$ coefficients are constant on the orbit. Hence any relation over those coefficients vanishes coefficientwise at every tuple in the open set. Its coefficient values range over a dense set by Section 2. This proves the claimed independence. $\square$
