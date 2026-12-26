# Adding one variable gives an open set of moments

Companion to [the ordinary comparison](Proof.md). Work over $\mathbb C$ with the usual invariant Hermitian structures. This argument uses unnormalized moments. It permits repeated eigenvalues, including an old eigenvalue equal to the new one.

## 1. Statement

Let $E$ and $L_j$ be nonzero finite dimensional spaces, and put
$$
 V=\bigoplus_j \operatorname{Sym}^{q_j}E\otimes L_j,\qquad
 V^+=\bigoplus_j \operatorname{Sym}^{q_j+1}(E\oplus\mathbb C y)\otimes L_j ,
 \qquad q_j\ge3,\qquad\sum_j\dim L_j\ge2 .
$$
For $v\in V$, define the Hermitian matrices $M,N_j$ by
$$
             \operatorname{tr}(CM)+\sum_j\operatorname{tr}(D_jN_j)
                       =\langle v,(C,D_1,\ldots)v\rangle .           \tag{P1}
$$
On the right we use the infinitesimal action, so $\operatorname{tr} M=\sum q_j\operatorname{tr}N_j$ and $\sum\operatorname{tr}N_j=\|v\|^2$. Write $\mu$ for the analogous map on $V^+$.

**Padding lemma.** Suppose $M$ and every $N_j$ are positive definite. The image of $\mu$ contains a relatively open neighborhood of
$$
                      (M\oplus\|v\|^2,N_1,N_2,\ldots)                 \tag{P2}
$$
in the real hyperplane $\operatorname{tr}M^+=\sum_j(q_j+1)\operatorname{tr} N_j^+$. In fact some preimage of (P2) is a submersion point.

Here and below each summand is padded by multiplying by $y$, normalized to preserve its norm. The multiplication intertwines the old unitary actions, with exactly one $y$ and zero off-diagonal expectation between $E$ and $y$. Thus the padded vector $u$ has moment (P2). The assertion about a neighborhood takes additional work.

## 2. A criterion at a vector with symmetries

Consider the product of the unitary groups on $E\oplus\mathbb C y$ and on the $L_j$, modulo its circle acting trivially. This circle consists of common core scalars $z$ and row scalars $z^{-(q_j+1)}$. Use $\mathfrak p$ for its infinitesimal Hermitian directions, so $\mathfrak p^*$ identifies with the hyperplane above. Let $K$ be the connected compact stabilizer of $u$ in this effective group and $\mathfrak h=\{H\in\mathfrak p: Hu=0\}$. Thus $\mathfrak h=i\operatorname{Lie}K$. The transverse space is
$$
                 L=(\operatorname{span}_{\mathbb C}\mathfrak p u)^\perp .
$$
It is a complex unitary $K$-space. For $0\ne H\in\mathfrak h$ write $n(H)$ for the number of roots of $K$ strictly negative on $H$, with respect to a maximal torus containing its direction. Equivalently $2n(H)$ is the real dimension of the conjugacy orbit of $H$ in $K$. It suffices to show
$$
                       \dim_{\mathbb C} L_{H<0}>n(H) .             \tag{P3}
$$

Indeed there exists $w\in L$ with a nonzero negative component for every such $H$. Conjugate to a fixed maximal torus. There are finitely many joint sign patterns on weights and roots. For a representative of each, the nonnegative subspace has real codimension greater than $2n(H)$ and is preserved by the centralizer of $H$. Its translates have union of measure zero, by the dimension of the associated vector bundle over the conjugacy orbit. The same subspace works throughout that pattern. Avoid the finite union.

We can choose $w_0$ in the complexified $K$-orbit of $w$ with zero $\mathfrak h$-moment and injective map $H\mapsto H w_0$ on $\mathfrak h$. Here is the minimum argument. The norm of $\exp(H)w$ tends to infinity with $\|H\|$ in $\mathfrak h$. Otherwise normalize an unbounded sequence and pass to a limiting unit direction. Its strictly positive projection on $w$ is nonzero by using the negative of this direction, and remains bounded away from zero on eigenvalues above some fixed positive threshold for normalized directions nearby. This gives exponential growth. By polar decomposition $K^{\mathbb C}=K\exp(\mathfrak h)$ the norm attains a minimum on the orbit and the sets of group elements giving bounded norms are compact. Differentiate the squared norm at a minimum to get zero moment. A nonzero Hermitian stabilizing direction at the minimum would give an unbounded one-parameter group in such a compact set after right translation, impossible. For $\mathfrak h=0$ the criterion is vacuous and the original moment map is already submersive at $u$.

Take an invariant splitting $\mathfrak p=\mathfrak h\oplus D$ and vary
$$
                         u+t w'+t^2 A u,\qquad w'\in L,\quad A\in D .
$$
Subtract $\mu(u)$ from its moment and divide by $t^2$. The result extends smoothly over zero by the definition of $L$. At zero its $\mathfrak h$ component is the moment of $w'$ there, and on $B\in D$ its value is
$$
                  \langle w',B w'\rangle+2\Re\langle Bu,Au\rangle .
$$
The derivative of the first component at $w_0$ is onto, by injectivity of $H\mapsto H w_0$ and the real inner product. The second component is invertible in $A$ by its positive definite Gram matrix. Choose $A$ to make both components zero. The implicit function theorem gives zeros with surjective derivative for small nonzero $t$. Undoing the scale proves the criterion.

## 3. The available directions

Write the padded vector in row coordinates as $y\phi_i$, absorbing the isometry constants in $\phi_i$, and use $q_i$ for the old degree of that row. Positive row moments give independent forms within each block. Positive old core moment says that no nonzero old direction annihilates all forms by directional differentiation.

The connected stabilizer preserves the line of $y$. Indeed it preserves the finite set of common linear factors of the nonzero forms $y\phi_i$, up to scalar. Use the scalar freedom to normalize its action on $y$ to the identity. Its action on $E$ is then faithful by independence of the forms within each block. Fix a maximal torus and orthonormal weight bases. Write $c_i$ for the eigenvalues of $H$ on the old variables $x_i$, and $-w_j$ for its row eigenvalues. Thus every monomial of $\phi_j$ has old weight $w_j$ on $H$. The same equations hold as characters of the full torus. Use
$$
              m=\min_i c_i,\qquad M_*=\max_i c_i,\qquad W=\max_j w_j .
$$
At least one $c_i$ is nonzero. The roots are distinct torus characters and their spaces are one-dimensional. Each root occurs as the difference of two old variable characters, by faithfulness. Statements about distinct roots below always use the full torus, even when their values on $H$ coincide.

Count in the layers by exponent of $y$. In layer zero we must discard only the span of $x_i\phi$ for all $i$, where $\phi$ denotes the tuple. These are the directions replacing $y$ by an old variable. In layer two we discard only the span of $y^2\partial_i\phi$. All higher layers are available. This follows by applying every infinitesimal matrix to $u$, since block-preserving changes stay in layer one. Orthogonal complements or quotients give the same weight counts. In particular discarding layer-two directions costs at most $\dim E$ dimensions.

For each negative root $\alpha$ choose an old matrix entry $x_i\partial_j$ of that torus weight. The vector $x_i\partial_j\phi$ is nonzero by the core hypothesis. If $x_l$ has weight $m$, the layer-zero vector
$$
                           x_l x_i\partial_j\phi                    \tag{P4}
$$
has weight $m+\alpha(H)$ on $H$, strictly below the weights of every discarded layer-zero vector. These vectors are independent for distinct roots by their torus characters.

* If $m<0$ all of (P4) contribute. In addition, $x_l$ times the tuple supported on just one row with its original form has weight $m$. There are at least two independent such vectors. To see directly that one survives, restrict to the torus character of $x_l$. If $x_l\phi$ with separate row coefficients equals $x\phi$ for a linear form $x$, then cancellation on each nonzero row forces the coefficients all equal. Hence there is at least one further dimension.
* If $m=0$ all of (P4) still contribute. Some $w_j>0$ since every core variable occurs and $M_*>0$. The pure $y^{q_j+1}$ in that row gives a further negative direction.

It remains to handle $m>0$.

## 4. Positive weights on all old variables

All $w_j$ are positive. In any row $j$, an old monomial of degree $\le q_j-1$ and weight strictly below $w_j$ contributes a negative direction before the layer-two deduction. Complete the monomial by the requisite power of $y$. In particular the constants, linear forms and quadrics can all be tested this way because $q_j\ge3$. Choose a row $b$ of weight $W$. Some monomial in the tuple contains a variable of weight $M_*$, so $W\ge M_*+2m$. All $\dim E$ linear directions in row $b$ are negative. Set them aside to pay for the entire layer-two deduction. Also set aside one constant in this row for the strict inequality.

For negative roots $\alpha$ with $-\alpha(H)>m$ use (P4). Among the rest, if any nonzero matrix entry of the root operator on $E$ goes from $x_j$ to $x_i$ with $c_i+c_j<W$, use the corresponding quadratic $x_i x_j$ in row $b$. These quadrics are distinct across the chosen roots. The sign on $H$ orders the two indices uniquely, and their torus characters then determine the root.

Every remaining root operator on $E$ is supported entirely on the subspace
$$
                R=\operatorname{span}\{x_i:c_i\ge (W-m)/2\},
$$
since $0<c_j-c_i\le m$ and $c_i+c_j\ge W$ on each of its entries. Put $K_R$ equal to the identity component of the subgroup of $K$ acting trivially on $R^\perp$ in $E$. It is normalized by the torus. Each remaining root operator belongs to its complexified Lie algebra, as does the adjoint of that operator. In fact the real skew-Hermitian combinations of these two operators vanish on $R^\perp$.

We show that these remaining operators are detected on a part of $R$ that can be paired with row variables. Any old monomial of the tuple with at least two letters in $R$ has weight at least
$$
                  2(W-m)/2+(q_j-2)m\ge W .
$$
Equality forces both chosen letters to have value $(W-m)/2$. Therefore all $R$ letters appearing in the terms of $R$-degree at least two have that value. Take their intrinsic support, namely the span in $R$ obtained by contracting all but one $R$ position in those components against arbitrary covectors on the other positions, including rows. It is invariant under $K_R$ and the torus. On it $H$ acts by one scalar, so every remaining root operator vanishes there. Write $R_0$ for its orthogonal complement in $R$.

In the terms linear in $R$, taking a coefficient of a monomial in $R^\perp$ in one block gives a $K_R$-intertwiner
$$
                         R_0^*\longrightarrow L_j .
$$
Together these maps are injective by the core hypothesis, since the higher terms have zero derivative along $R_0^*$. They respect torus weights up to the shift from the chosen monomial. In particular a nonzero map on a dual variable of value $-c_i$ takes it to a row of value $-w$ with $w\ge c_i+2m$.

For precision, decompose $R_0$ under the compact connected group generated by $K_R$ and the torus. Its irreducibles stay irreducible on $K_R$, since the quotient is abelian and the center acts by scalars. Take one copy for each distinct $K_R$-type. On the dual of each selected copy some coefficient map is injective by irreducibility. Images from distinct types are orthogonal, since they are inequivalent unitary types. Choose orthonormal weight bases on the copies and the corresponding dual images, normalizing the intertwiners by scalars. This pairs $n$ distinct core basis positions with $n$ distinct row positions, with the above inequality for each. Changes inside torus weight spaces do not affect the counts of constants, linears and quadrics already used.

Every remaining root operator is detected on the selected copies. Otherwise it vanishes on all equivalent copies as well and thus on $E$, a contradiction. For an entry from $x_j$ to $x_i$ on these copies, use the linear monomial $x_i$ in the row paired with $x_j$. It is negative because $c_i<c_j$. Distinct roots again give distinct slots by the torus characters. At most $n-1$ of these slots are in the previously reserved row $b$, since a paired variable cannot map to itself. If that row is paired, each of the other $n-1$ paired rows has an unused negative linear slot given by its own paired variable. Substitute these slots for any overlap. If row $b$ is unpaired there is no overlap. This is a dimension count and only negativity on $H$ is needed in the substitutions.

Thus the negative dimension before the layer-two deduction pays for every negative root, that deduction and one further direction. This proves (P3), hence the padding lemma. $\square$

## 5. Passage to highest weights

We recall the relation with multiplicities to specify both the convention and the amount of integrality used. For the representation $V$ or $V^+$ the moment of a unit vector gives a list of spectra with the row traces summing to one. A rational list is attained if and only if some common positive multiple of it is a list of highest weights in the corresponding symmetric power, of degree equal to that multiple. This is the usual moment map and highest weight correspondence, as in [Bürgisser, Franks, Garg, Oliveira, Walter and Wigderson, Sections 2.2–2.3](https://arxiv.org/abs/1804.04739). Here is the argument for the representations used here.

Given a highest vector in symmetric degree $l$, take the inner product against a pure $l$th power, as a holomorphic function of its input. This function is nonzero and transforms under lower triangular changes by the diagonal character of the highest vector, by adjunction. Maximize its absolute value on the unit sphere. Differentiate the logarithm of the modulus divided by the $l$th power of the norm along real diagonal changes and real and imaginary lower elementary changes. This gives the prescribed diagonal entries divided by $l$ and zero off-diagonal entries in (P1).

Conversely diagonalize all moments in decreasing order and multiply the rational weights by $l$ to clear denominators. Tensor the $l$th power of the point with the product of unit dual extremal vectors of weights opposite to these integral highest weights. This has zero infinitesimal expectation, so by norm minimization and invariant separation some positive-degree invariant polynomial is nonzero there. Indeed the norm cannot drop under Hermitian exponentials by convexity, and the complex group orbit closure thus avoids zero. Evaluating a homogeneous invariant of degree $m$ on the corresponding pure powers gives an invariant functional on the tensor product of the symmetric power of degree $ml$ and the dual Cartan factors at $m$ times the labels. It is nonzero by evaluation, which proves occurrence. In particular this reasoning needs no assertion of saturation at the first integral multiple.

## 6. Two binary monomials

For example start with the orthonormal pair $x^q,z^q$ at $q\ge3$. The padded pair has core moment $\operatorname{diag}(q,q,2)$ and row moment the identity. It still has a continuous stabilizer. Here one can exhibit a second preimage directly. Put $s=q+1$, $a=\lfloor s/2\rfloor$, $b=s-a$. Use normalized monomials in the following two forms.
$$
   \sqrt{\frac{q-a}s}\,x^s+\sqrt{\frac{q-b}s}\,z^s+
                 \sqrt{\frac2s}\,y^s,\qquad x^a z^b .
$$
Their moments agree with those of the padded pair by diagonal weights and disjoint supports. In the first row the mixed monomials with one changed position force every off-diagonal core entry to vanish in an infinitesimal stabilizer. The single monomial in the second row has $a,b\ge2$, so mixing it into the first cannot cancel any of those directions. Comparing the three pure powers now forces a scalar core, and the independent rows determine the compensating scalar row action. Hence the effective derivative is onto. The [rank checks](moments.py) verify the moments and infinitesimal ranks directly on the first 500 degrees.
