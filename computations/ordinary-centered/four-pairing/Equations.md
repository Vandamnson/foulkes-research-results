# Solving the equations with pairing denominators

Use [the signed model at $p=a$](Proof.md#2-one-omitted-row). Write $D=\det U$, $\dim U=4$. The pure commuting spaces are $F\otimes U$ and $\operatorname{Sym}^3 F\otimes\bigwedge^3 U$ for $F=\mathbb C^2$. The target pure exterior spaces in sizes $0,2,4$ are
$$
           \mathbb C,\qquad \operatorname{Sym}^2 F\otimes\bigwedge^2 U,\qquad
                                 \operatorname{Sym}^4 F\otimes D .
$$
All core degrees in this note are before the twist of [the counting argument](Proof.md#4-the-core-and-the-prescribed-degrees).

**Lemma.** For fixed $s,y,e,g$ of the source let $R$ be its free residual space including the $e,g$ pure old exterior factors. In the leading projection of the target solutions one can embed $R$ with row twist $D^\chi$, intertwining the row and later groups. The images of a basis are independent over the full pure commuting field. Their common site count and core degree are
$$
              b_0=s+e+g+2\chi+1,\qquad
              m_0=y+2e+4g+4\chi+H-E,\qquad
              \chi=O(1+H+E) .
$$
The projected space admits equivariant lifts in fixed degrees, including for the core action. The particular embedding may use a fixed binary basis.

## 1. Coordinates on a dense open set

Fix $X,Y$ as core letters. Use dual-point coordinates on generators, with monomial coordinates given by evaluations on the indicated core monomials. On the pure commuting sites write
$$
          a_X,a_Y\in U^*,\qquad
          b_{X^3},b_{X^2Y},b_{XY^2},b_{Y^3}\in\bigwedge^3 U^*=D^*\otimes U.
$$
We use the same symbols for the vectors with a dual volume factor. The pairings $p_{i,t}=a_i(b_t)$ are polynomial coordinates with row determinant character in the polynomial ring. Choose a volume for scalar calculations. All zero conditions below are intrinsic under volume change.

Put $b_1=b_{X^3}, b_2=b_{Y^3}$. Require
$$
   p_{X,X^3}p_{Y,Y^3}\ne0,\qquad
   \det(a_i(b_j))_{i=X,Y;\ j=1,2}\ne0,\qquad
   \det\begin{pmatrix}
       a_X(b_{X^3})&a_X(b_{X^2Y})\\
       a_X(b_{XY^2})&a_X(b_{Y^3})
   \end{pmatrix}\ne0.                                                     \tag{5}
$$
These open conditions hold together by independence of the pairings. By changes of basis within the first two vectors obtain $d_X,d_Y$ in their span with $a_i(d_j)=\delta_{ij}$. Define
$$
     L=\operatorname{span}(d_X,d_Y),\qquad K=\ker a_X\cap\ker a_Y,\qquad
             U=L\oplus K,\qquad \pi_K=1-d_X a_X-d_Y a_Y.
$$
The $d_i$ are ordinary vectors since the dual volume factors cancel. All denominators use only pairings. For later use, rescaling the two commuting sectors independently by $s_1,s_3$ multiplies $d_i$ by $s_1^{-1}$ and leaves $\pi_K$ unchanged.

Reserve all twelve exterior entries at size two on $X^2,Y^2$ and the three top entries on $X^4,Y^4,X^3Y$. Denote their product by $\Theta$. Work modulo the ideal of the reserved entries until multiplying by $\Theta$. Use the mixed size-two copy on $XY$ and the size-four copy on $XY^3$ for the old pure exterior factors. Every preliminary operator below kills all pure site generators.

## 2. The five systems

Use the [ordered substitution procedure](../linear-sites/Slice.md#3-solving-the-equations). We give the zero conditions and the inverses on the translation parameters, since arbitrary coordinate minors could change the ratio between determinant powers and site count. Each $V$ or $W$ in a site denotes one letter of the indicated later alphabet. The procedures are identical on all later indices. Forms on the remaining initial positions are dual-point coordinates.

**Additions $D_V$.** On $VU^2$ use the two cubic copies $X^3,Y^3$. A change adding $v\in U$ to a later letter translates this pair of two-forms by the two contractions into the corresponding volume-dual vectors. Identify the two-forms with bivectors times a dual volume, so these shifts are $v\wedge b_1,v\wedge b_2$ up to a fixed common convention. Use a left inverse to set the recovered four components to zero. Explicitly take covectors $\ell_j$ in the span of the $a_i$ dual to the $b_j$ by the first matrix in (5), with volume factors understood. From a pair $R_1,R_2$ define $w_j=-\iota_{\ell_j}R_j$. On the translations these are $v-\ell_j(v)b_j$, so
$$
                              w_1+\ell_1(w_2)b_1=v .
$$
This left inverse uses only pairing denominators. On these entries $B_V$ gives reserved squares. Thus its changes are zero in the quotient and the addition normalization is preserved by the other preliminary steps.

**Later core contractions $B_V$.** On $VU^3$ use $X^4,Y^4$. Set their contractions against $a_X,a_Y$ respectively to zero, using the volume-dual identification. The parameters act by a diagonal matrix with entries $4p_{X,X^3},4p_{Y,Y^3}$ up to signs.

**Deficit replacements $A_W$.** On $WU^3$ use $X^2,Y^2$. Set the contractions of both volume-dual coordinates against $a_X$ to zero. The replacement of $W$ by either core letter gives precisely the last matrix in (5). Contractions $C_{W,U}$ on these entries give reserved squares.

**Initial contractions $C_{W,U}$.** On $WU^2$ let $R_X,R_Y$ be the two copies of two-forms. Choose signs of the parameter $c\in U^*$ so that the simultaneous translations are $c\wedge a_X,c\wedge a_Y$. Set
$$
              R_X(d_X,d_Y)=R_Y(d_X,d_Y)=0,\qquad R_Y(d_Y,K)=0 .             \tag{6}
$$
The first two translations are $-c(d_Y),c(d_X)$, and the last is $-c|_K$. Thus all four parameters are determined, with no choice of basis on $K$.

**Mixed contractions $C_{W,V}$.** On $WVU^3$ take $X^3$ and set its volume-dual contraction against $a_X$ to zero. The pivot is $p_{X,X^3}$ up to sign.

The quotient and all zero conditions are stable under row changes and the two later groups. The pure coefficients in those zero conditions are themselves killed by all preliminary operations. In particular no unpaired volume determinant was used to clear an inverse. Use current coordinates for each operation. After the additions the only possible nonzero bracket in the remaining systems is between the later core contractions and deficit replacements and lies in the mixed contractions. Both contraction families involving $W$ are present under the initial row additions. Earlier zero conditions stay zero. Thus the unique ordered normalization applies also with odd parameters. As in the cited construction, pulling back normalized coordinates gives simultaneous preliminary solutions modulo the reserved ideal.

## 3. One missing two-form entry

At each nonpure type with target core degree $q\ge1$, the old degree is $q-1$ on a single core variable. We need one full copy, with its original parity and row and later actions. Except for $WU^2$ choose any whole unselected core copy. At $VU^2,VU^3,WU^3,WVU^3$ the target dimensions of the core factors are $4,5,3,4$, and we used entries in just $2,2,2,1$ copies. Use the same choices at repeated later indices.

At $WU^2$ the first two conditions of (6) eliminate the same component from both two-forms. On the normalized locus $R_X$ is free subject to only $R_X(d_X,d_Y)=0$. We supply the sixth component from the type $WU^4$, whose four core copies have no zero conditions in Section 2. Use one for the old $WU^4$ as above and a different one with dual-point value $T\in D^*$ for the correction, on the same $W$ index. For the old $WU^2$ use the two-form
$$
                       R_X+\frac{T}{p_{X,X^3}}\,a_X\wedge a_Y.               \tag{7}
$$
This is equivariant on $U$ and the later letters. Both $T$ and $p_{X,X^3}$ are dual volume values at a point, and $(a_X\wedge a_Y)(d_X,d_Y)=1$. Thus the six entries are freely assignable. Both terms have the same exterior parity since the sizes two and four are even and $p=a$ is odd. The rational correction uses one top residual site and two pure size-one sites divided by two paired sites. Its net site count is one, its initial degree is $4+2-4=2$, and its core degree is $3+2-4=1$.

Consequently these coordinates, the other embedded nonpure copies and the two old exterior copies give an injection of the old free algebra over the pure commuting field on the normalized locus. Indeed the dual linear maps onto the old coordinates there are surjective separately in both parities, and the lifts of a basis are independent linear generators. Pull back by Section 2, then clear a common denominator homogeneous in the eight pairing variables, of degree $d_0$. It can be a product of powers of the factors in (5), chosen uniformly for $R$. The powers are $O(1+H+E)$. In fact each fixed-size pivot calculation uses a bounded number of inversions on the two small matrices, contractions against fixed vectors, and applications of $\pi_K$. The number of stages is fixed, with the same denominators at repeated later indices. At arbitrary sites the additions substitute once per later row letter and the remaining expansions reduce the number of noncore letters at each step. The per-letter argument of [the normalization proof](../linear-sites/Slice.md#4-cost-and-homogeneity) therefore applies. Each resulting term has the same scalar degrees, since the zero conditions are preserved by scalar changes in the site and alphabet degrees, and (7) has the prescribed degrees.

## 4. The last product

Multiply by $\Theta$, killing errors in the reserved ideal. Apply the product of the eight odd initial contractions $B_U$. As in [the leading module construction](../two-sided-window/Lift.md#1-the-last-contractions), anticommutation and preservation of the preliminary systems under commutation give genuine solutions. Use total pure exterior order, including the empty exterior generator. Project the outputs of the last product on preliminary solutions of order at least $15+e+g$ to order exactly $7+e+g$. Only terms removing eight pure exterior entries contribute, so commuting polynomials pass through this step. The projected space is torsion-free over the commuting ring. It has equivariant lifts by complete reducibility in fixed degrees, since the order cutoff uses all pure exterior generators and the last product transforms by a character.

On the reserved list the last product has rank eight in the following sense. For covectors $c_X,c_Y\in U^*$ the two square blocks test $c_X\wedge a_X,c_Y\wedge a_Y$ up to nonzero factors. Thus the kernel there consists of $c_X,c_Y$ proportional to $a_X,a_Y$ respectively. The two pure fourth powers test $c_X(b_1),c_Y(b_2)$, again up to nonzero factors. By (5) they force the remaining two scalars to vanish.

Extract the coefficient of the list complementary to a nonzero eight-column minor of this matrix among the reserved entries. Any term with an extra pure exterior entry before the last product has too high an order. Hitting an embedded pure exterior factor instead of a reserved entry would leave too many reserved factors. Hence the coefficient on the normalized locus recovers the embedded inputs times the minor and the common clearing factor. This proves independence over the full pure commuting field, including the corrected two-form (7).

The twelve squares and three top entries in $\Theta$ contribute row character $D^{2\cdot3+3}=D^9$ and fifteen sites. The final contractions contribute $D^{-2}$ and preserve site count. Clearing contributes $D^{d_0}$ and $2d_0$ sites. Thus
$$
                       \chi=7+d_0,\qquad 15+2d_0=2\chi+1.
$$
Core degree is total initial degree plus $H-E$ in this model. This proves the lemma. $\square$
