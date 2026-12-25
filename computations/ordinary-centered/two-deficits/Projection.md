# A projection test with additional letters

Companion to [Two missing rows](Proof.md). This note gives the projection step for Section 7. It relies on the [binary contraction argument](../cubic-projection/Proof.md#5-many-independent-quadratics) and the canonical surjectivity theorem at a separate, smaller parameter. Independent review is pending.

## 1. The projection test

Use $B,D,W,g,d,C,E$ as in [the main proof](Proof.md#1-statement). Denote the two binary letters by $x,y$, the other letters of $D$ by $z_i$, and their product by $Z$. Write
$$
              Q_B=\operatorname{Sym}^2(B\oplus W),
       \qquad Q_D=\operatorname{Sym}^d(D\oplus W),\qquad
              I:Q_B\to Q_D,\quad q\mapsto Zq .
$$
Use the modules $U,U_0,T_0$ and maps $J_0:U\to T_0$, $R:U\to U_0$ of [Section 6](Proof.md#6-recovering-a-letter-after-the-signed-average). The subscript on $T_0$ refers to the factor outside the independent quadratics. It includes the empty sites. Put $b=k+h$ odd.

Write $\Pi_V$ for projection to $\mathrm{SL}(V)$ invariance and the kernel of the operations replacing letters of $W$ by letters in $V$, at $W$ degree $E$. These replacements act on all ordinary factors including the empty sites, and leave auxiliary Schur factors unchanged. The projection can be detected by functionals invariant under $\mathrm{SL}(V)$ and the substitutions
$$
             N_V:\qquad v\longmapsto v+A(v),\qquad
             A\in\operatorname{Hom}(V,W),                           \tag{P1}
$$
again leaving the auxiliary tensor unchanged. Indeed the orthogonal complement of the joint kernel is the sum of images of the adjoint operations, which replace letters in $V$ by letters of $W$. A functional annihilates that sum precisely when invariant under (P1). Use functionals supported on total $W$ degree $E$, with (P1) invariance on the entire module. The two projections commute since the joint kernel and its complement are stable under the core group.

**Projection lemma.** Assume the signed test of Section 6, including after tensoring with any number of further maps $I$, and
$$
             b\ge (9d-6)(h+E)+3CE+3+3(d-1)(2C-1).                 \tag{P2}
$$
For $\xi\in Q_B^{\otimes k}\otimes U$ of $W$ degree $E$,
$$
 \Pi_D (I^{\otimes k}\otimes J_0)\xi=0
       \quad\Longrightarrow\quad
 \Pi_B (1^{\otimes k}\otimes R)\xi=0 .                              \tag{P3}
$$
We show that each detecting functional $f$ on $Q_B^{\otimes k}\otimes U_0$ pulled back by $1\otimes R$ is the restriction of a detecting functional on the target under $I^{\otimes k}\otimes J_0$. The signed test allows a kernel of the average whenever it is killed by recovery. Through Section 2 we omit the substitutions (P1). For $E=0$ that proof already suffices.

## 2. Lifting before the substitutions

We can use any number $k'$ of quadratic positions in place of $k$ here, with $k'+h$ odd, provided
$$
 k'-E\ge 2(h+E)+3+3(d-1)(3(h+E)+2C-1).                            \tag{P4}
$$
Take $\mathrm{SL}(B)$ invariant functionals supported in $W$ degree $E$. Separate each quadratic factor into its components of $W$ degrees zero, one and two. On the target match these to the components of the same $W$ degree, since $I$ leaves that degree unchanged. Regard the $j\le E$ positions of positive $W$ degree as additional factors of $U,U_0,T_0$, using $I$ on the input, identity on the recovered side. Take total $W$ degree $E$ on this enlarged part. Its binary degree is $2(h+j)$ on either binary space. Its degree on $D$ is $d(h+j)$ on the target. In particular, all these are polynomial representations in the indicated letters. The signed test is still valid with more binary quadratics adjoined. These restrictions are stable under the permutations involved.

Here are the details of the extension needed from the [earlier projection lemmas](../cubic-projection/Proof.md#4-a-projection-with-one-repeated-quadratic). First take $t$ identical binary quadratics and put all other positions in the enlarged factor. Denote the resulting degree parameter by $l$, so the three degrees on that part are $2l,2l,dl$. Denote the enlarged maps by $J',R'$. The total $t+l$ is odd. For $f(q,w)$ homogeneous of degree $t$ in a quadratic and linear in the recovered factor, $\mathrm{SL}(B)$ invariance gives character $\det^{t+l}$ under $\mathrm{GL}(B)$. Hence $f(xy,R'-)$ is supported at weight $(l,l)$ and is odd under the binary transposition. The signed test implies that on this odd subspace the kernel of the signed average of $J'$ is contained in $\ker R'$. Therefore there is a functional $\phi$ on the enlarged target, supported at $(l^d)$ and transforming by the sign of permutations, with
$$
                          \phi J'=f(xy,R'-).
$$
Define it first on the signed image, extend linearly, and precompose with the weight and sign projections. The other transposition eigenspace is killed. This factorization is why recovering only $R'$ in the signed test suffices.

If $t\ge(d-1)l$ and $t\ge d(d-1)$, apply the product construction to
$$
                     \det(M)^{t+l}\phi(M^{-1}w') .                 \tag{P5}
$$
Here the inverse acts in the enlarged target. The adjugate costs $dl$ determinant factors, so the expression is polynomial. The weight and sign conditions make it symmetric in the columns, of degree $t$ in each. By [OpenAI, Quadratic stabilization, Theorem 1](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex#L77-L98), (P5) extends as a degree-$t$ polynomial on the product of the $d$ columns. Choose an invariant lift by complete reducibility. Taking $M=1$ and then using the open binary orbit of $xy$ proves the required restriction identity.

For the passage to independent quadratics put $l_0=h+j$, $K=k'-j$. As in [the contraction proof](../cubic-projection/Proof.md#5-many-independent-quadratics), reduce a functional on $K$ quadratic arguments to polynomials in three linear combinations of them. In detail, linear functionals on a list of binary quadratics involve only three combinations, and their $K$th powers span in degree $K$. Average with the other factors over $\mathrm{SU}(B)$ and extract the multilinear coefficient after the construction. Pairing the binary tensor letters leaves at most $r\le2l_0+3$ individual quadratic occurrences outside products of scalar pairings. The reason is that the $2l_0$ other letters give $l_0$ paths of reduced length at most two and the remaining cycles give pairings and at most one triple trace. For traceless matrices the reduction uses
$$
 2ABC=\operatorname{tr}(AB)C-\operatorname{tr}(AC)B+
                   \operatorname{tr}(BC)A+\operatorname{tr}(ABC)1 .
$$
The square of the triple trace is proportional to the Gram determinant. By polarizing the scalar pairings and diagonalizing their three by three coefficient matrix, each term is a product of at most three discriminant powers times the remaining invariant.

Use a largest discriminant power as the repeated quadratic, of degree $t\ge(K-r)/3$. Separately lift the other two powers of degree at least $C$ by the [single-form construction and quartic](../cubic-projection/Proof.md#4-a-projection-with-one-repeated-quadratic). Put the smaller powers and the $r$ individual factors into the enlarged part, polarizing those positions. Thus $l\le l_0+r+2(C-2)\le3l_0+2C-1$. The removed degrees are even. Condition (P4) gives
$$
                 t\ge(d-1)(3l_0+2C-1)\ge\max((d-1)l,d(d-1)).
$$
This permits (P5). Multiply the lifts and substitute the linear combinations. The only change to the binary contraction proof was the use of the kernel inclusion for $R'$ in place of injectivity. This proves the assertion without (P1).

We will also use the following consequence of the same decomposition. Before imposing (P1), any invariant functional on the recovered side with $k$ quadratic positions, regarded as a polynomial, is a sum of terms divisible by
$$
                  \delta(q)^m,\qquad
                  m\ge (k-2h-3E-3)/6 ,                            \tag{P6}
$$
where $\delta$ is the binary discriminant and $q$ in each term is a linear combination of the quadratic arguments, projected onto pure binary degree. For this statement **do not** extract multilinear coefficients after the three-combination reduction. The initial sum was a polynomial identity on the original list. The largest discriminant power above has exponent at least $(k-j-2(h+j)-3)/6$, proving (P6).

## 3. Reserving powers while retaining the substitutions

Take $E>0$. We first keep enough of (P6) after projecting to invariance under $N_B$. All polynomial identities here have fixed total degree in the list of quadratic arguments and are linear in the additional tensor. We allow the separate degrees in the list to vary. For this step we use only $U_0$ on the recovered side. Its ordinary factor is a representation of the full group on $B\oplus W$. Let $L_{ij}$ be infinitesimal precomposition by the replacement of a binary letter $i$ by a letter $j$ of $W$ in the ordinary factors. This operator **lowers** the $W$ degree on functionals by one. Use unitary tensor inner products on all ordinary factors, with the auxiliary factor unchanged. The adjoint precomposes by the reverse replacement. The orthogonal projector $P_N$ onto the common kernel is a polynomial in
$$
                         \sum_{i,j} L_{ij}^* L_{ij} .
$$
Indeed one may interpolate on its finite spectrum. It preserves $W$ degree and commutes with the binary special unitary action and hence the binary special linear action.

For the particular discriminant in (P6), $P_N$ carries multiples of $\delta^m$ at $W$ degree $E$ into multiples of $\delta^{m-E}$ when $m\ge E$. To see this, commute each word of operators so that the lowering operations are on the right, degree-preserving ones in the middle and raising ones on the left. The block decomposition of the general linear Lie algebra gives this ordering by the commutator identity, also for precomposition with the reversed bracket. The opposite blocks commute within themselves. Each resulting term has equally many raising and lowering operations. Terms with more than $E$ lowerings vanish. Lowerings kill $\delta$ because it uses the pure binary component only. The two diagonal blocks preserve its principal ideal since the discriminant is a relative invariant. The operators on the auxiliary factor in this ordering are zero. Finally each raising can cost at most one power by the product rule. This proves the divisibility claim.

Start with a functional $f$ invariant under both required actions. Apply $P_N$ to the identity of (P6), obtaining $f$ again on the left. Put $N=CE/2$. Inequality (P2) implies
$$
               k-2h-3E-3\ge 6E+3CE .
$$
Thus $m-E\ge N$. Each projected term is of the form
$$
                         \delta(q)^N f_1 ,                         \tag{P7}
$$
where $f_1$ is invariant under $\mathrm{SL}(B)$ and $N_B$. Indeed both the term and the divisor have those invariances, and polynomial cancellation applies. The degree of $f_1$ in the list is $k'=k-CE$ with $W$ degree still $E$. This integer $k'$ satisfies (P4) and has the parity of $k$. Polarize $f_1$ by its separate degrees, apply Section 2 to $k'$ independent positions and specialize back. This gives an $\mathrm{SL}(D)$ invariant lift $F_1$ of degree $k'$ on the target list, linear in $T_0$, supported at $W$ degree $E$. Its restriction on the entire list and $J_0$ is $f_1$ with $R$ applied on the last factor. It need not yet be invariant under $N_D$.

## 4. Removing the added letters by a change of variables

Let $\mathcal D$ be an $\mathrm{SL}(D)$ invariant of degree $C$ on $\operatorname{Sym}^d D$ restricting on $Zq$ to $\delta(q)^{C/2}$. This is the same single-form lift used in Section 2. Use on the target the linear combination of arguments specified for $q$ in (P7), now keeping all the letters. Denote its pure component by $P\in\operatorname{Sym}^dD$ and its component with exactly one $W$ letter by $P_1\in \operatorname{Sym}^{d-1}D\otimes W$.

On the open set $\mathcal D(P)\ne0$ define $\Gamma:D\to W$ by
$$
       \ell(\Gamma v)=
       \frac{d\mathcal D_P\big(v\,(\operatorname{id}\otimes\ell)P_1\big)}
                     {C\,\mathcal D(P)},\qquad v\in D,\ \ell\in W^* .  \tag{P8}
$$
Here $d\mathcal D_P$ is the first differential. The character on the pure factor is $\det^C$ since the degree is $dC$ in the letters. Differentiating that character gives
$$
            d\mathcal D_P(v\,\partial_\eta P)=C\mathcal D(P)\eta(v)
                       \qquad(\eta\in D^*) .                        \tag{P9}
$$
Under a substitution (P1) for $D$, the pure component stays fixed and the change of $(\operatorname{id}\otimes\ell)P_1$ is $\partial_{\ell A}P$. Thus $\Gamma$ changes to $\Gamma+A$. The formula is equivariant for the linear groups.

Evaluate $F_1$ after applying the substitution $-\Gamma$ to all its ordinary arguments, including those in $T_0$. Leave its auxiliary factor unchanged. Multiply by $\mathcal D(P)^E$. The result is polynomial because only terms introducing at most $E$ new $W$ letters contribute to $F_1$. Each entry of $\Gamma$ has denominator $\mathcal D(P)$ and degree zero in the list. The product has total degree $k$ in the list and still has $W$ degree $E$, since an entry of $\Gamma$ supplies one $W$ letter. It is invariant under $N_D$ by the addition law above and under $\mathrm{SL}(D)$ by equivariance.

On the restricted list, $P=Zq$. The degree-one component is $Z$ times a binary linear form with coefficients in $W$. Since $q$ is nonsingular, its two partial derivatives span the binary linear forms. Hence every $(\operatorname{id}\otimes\ell)P_1$ is a derivative of $P$ by a functional supported on $B$. Formula (P9) says that $\Gamma$ vanishes on all $z_i$. Consequently the substitution $-\Gamma$ restricts to a binary substitution (P1) through $I$, $J_0$ and $R$. The equality for $F_1$ and the $N_B$ invariance of $f_1$ show that the product just constructed restricts to (P7) with $R$ applied. The identity extends from the open set by polynomiality. A zero term with identically zero discriminant may be discarded.

Sum these lifts and take the coefficient of degree one in each original argument. This extraction commutes with the substitutions and with both linear group actions, and the sum restricts to the original multilinear functional composed with $R$. This proves (P3). $\square$
