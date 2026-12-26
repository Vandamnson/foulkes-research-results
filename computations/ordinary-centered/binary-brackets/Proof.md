# A harmonic lift at odd adjacent widths

Research draft of 26 December 2026, developed with OpenAI Codex. Work over $\mathbb C$ for characteristic-zero multiplicities. Independent mathematical review and formal verification are pending.

## 1. Ordinary multiplicities

Take $b=a+1$, $a\ge2$, and $\lambda\vdash ab$. Pad with zeros when necessary. Write
$$
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],
 \qquad g=\sum_{i<a}(b-\lambda_i)_+ .
$$
The last row is omitted from $g$.

**Theorem 1.** At odd $b$ one has
$$
 \boxed{\qquad b\ge5g+10\quad\Longrightarrow\quad S\le T .\qquad}
$$
Together with the [even-width argument](../column-derivatives/Proof.md#1-a-bound-independent-of-overlap), this gives $5g+10$ at either parity. The even estimate remains $3g+10$.

We may take $\ell(\lambda)\le a$ by Pieri. For odd $b$ put $c=b+1$, $e=\lambda_a$. Among the first $a-1$ rows record the strictly positive deficits from $c$ as $\sigma$ and the strictly positive excesses as $\theta$, both in decreasing order. Use zero for missing parts. Put
$$
 h=|\sigma|,\quad v=|\theta|,\quad \ell=\ell(\sigma).
 \qquad h=\ell+g,\quad v=h+2-e .
$$
The one-letter limit $A$ of the source is defined in Section 2.

**Theorem 2.** For odd $b$,
$$
                     b\ge v+\sigma_1+1\quad\Longrightarrow\quad S=A .
$$
In particular $b\ge4g+6$ suffices. In the proof of Theorem 1 at $g\ge1$, $e\le1$, we construct $A$ independent target vectors. The input to this construction is the whole limiting space, even when the target is below its own limit. The [examples](Family.md) include a family with $S=1$ and an unbounded lower bound on $T$.

The method works directly with the ordinary multiplicities. A bracket in the limiting space lifts to a harmonic polynomial on at most three sites. Pairing some of the deficit letters then reduces the number of additional sites needed for the highest weight conditions. The unrestricted conjecture remains open in this work.

## 2. The matrix model and the one-letter limit

We recall the [mixed model](../rectangle-window/Comparison.md#2-matrix-and-polynomial-models) and [derivations](../rectangle-window/Comparison.md#9-normalization-with-a-degree-bound). Take a core $H$ of dimension $D$, additional positive letters $Z$ and negative letters $X$ of dimensions $\ell,\ell(\theta)$. A bracket $[p]$ is linear in the one-site polynomial $p$. The brackets of monomials of positive degree minus negative degree $D$ freely generate a polynomial algebra. The site degree counts the brackets. This uses that $c$ is even, so the site permutations are symmetric. Set
$$
 \begin{array}{c|c|c|c}
 D & \text{site degree} &\text{positive type}&\text{negative type}\\ \hline
 1 & a & (c-e,\sigma)&\theta\\
 2 & b & (c,c-e,\sigma)&\theta .
 \end{array}
$$
These two spaces of harmonic highest vectors have dimensions $S,T$ respectively. Indeed the positive types are the deficits after padding to the indicated number of sites, with zero parts dropped. The negative type records the excesses. The two lengths together fit by construction.

Choose bases $(u_i)$, $(z_j)$, $(\xi_l)$ for $H,Z,X$ respectively. Harmonicity means annihilation by all the derivations acting in one bracket by
$$
 B_{il}=\partial_{u_i}\partial_{\xi_l},\qquad
 C_{jl}=\partial_{z_j}\partial_{\xi_l}.
$$
For the highest conditions from $Z$ to $H$ we also need $A_{ij}=u_i\partial_{z_j}$. These act on the actual brackets. One can include an auxiliary $\operatorname{Sym}^e H$ and extract the core line $\det^c$ on the combined space. This auxiliary factor is external to the derivations. Indeed the required core type is $\det^c\otimes(\operatorname{Sym}^e H)^*$ and the joint kernel is core-stable. Thus this extraction imposes precisely the indicated core type. Highest conditions within $Z,X$ still apply.

For degree $(s,t)$ in $(Z,X)$ the core degree of the bracket is $D+t-s$. Call a bracket with $t=0$ a ground bracket. Write $u$ for the sole core letter at $D=1$. The limit $A$ is the dimension of the joint highest space of types $\sigma,\theta$ in the polynomial algebra on
$$
 [u^{1+t-s} Z^\eta X^\nu],\qquad
 s=|\eta|,\quad t=|\nu|,\quad
 \begin{cases}
   s=2 & t=1,\\
   0\le s\le t+1 & t\ge2 .
 \end{cases}                                                        \tag{1}
$$
This is the [binary limit calculation](../binary-stability/Comparison.md#2-two-spaces-independent-of-the-width). In particular $S\le A$ at every width. For this direction set $[u]=1$, $[z_j]=[u^2\xi_l]=[u z_j\xi_l]=0$ in a source vector. Where $[u]\ne0$, the three families $A,B,C$ translate these last three sets to zero in order, using diagonal coefficients $[u],2[u],[u]$. Homogeneity then recovers the vector from the restriction.

A **list** is a multiset of the pairs $(s_i,t_i)$ in a product of (1). Fix a contributing list of length $k$, write $n$ for the number with $t_i=1$, and put
$$
 x=k-\ell,\qquad y=g-n,\qquad R=\sum_i(t_i-2)_+ .
$$
The highest spaces for different lists are separate. At least $\ell$ brackets have $s_i>0$, by Pieri. Hence $x\ge0$, and $g\ge\sum_i(s_i-1)_+\ge n$ gives $y\ge0$. Also
$$
 v=2k-n+R,\qquad 2x+R+y=2g+2-e-\ell .                             \tag{2}
$$
In particular $\ell\le2g+2-e$, $v\le3g+4-2e$ and $\sigma_1\le g+1$ whenever $A>0$.

We may represent the joint highest space for one list by products of initial alternating tensors in the $Z$ positions of column lengths $\sigma'_j$, and independently in the $X$ positions of lengths $\theta'_j$. Project these tensors to the symmetric positions of each bracket and then multiply the brackets. This spans by the tensor construction of Schur modules and complete reducibility. Choose a basis from the nonzero products so obtained. In each alternating column, two positions of the same bracket would give zero. We only need to lift the chosen basis, so its labeled positions may be retained during construction.

## 3. Two or three sites for a nonlinear bracket

This step works for both values of $D$. Fix $t\ge2$, let $d=2$ at even $t$ and $d=3$ at odd $t$. Write $U\in H$, $z\in Z$, $\xi\in X$ for arbitrary linear combinations of the letters. The construction is polarized in $z,\xi$ to take separate letters at the labeled positions.

Use $d$ copies of the positive letters, denoted by subscripts $j$. Form
$$
 \left(\sum_{j=1}^d w_j U_j\right)^{dD+t-s}
 \left(\sum_{j=1}^d w_j z_j\right)^s,\qquad
 w=(1,-1)\ \text{or}\ (2,-1,-1)                                  \tag{3}
$$
respectively. In each slot replace a homogeneous positive polynomial $p$ of degree $D+l$ by $[p\,\xi^l]/l!$ when $l\ge0$, and by zero otherwise. Multiply the brackets. The result is homogeneous of degree $dD+t-s$ in the direction $U$ and has site degree $d$.

**Harmonicity.** The replacement intertwines a positive partial derivative with the corresponding contraction against a negative coordinate, up to the coefficient of that coordinate in $\xi$. Indeed differentiating $\xi^l/l!$ gives the required factorial at $l-1$. At $l=0$ both operations give zero after replacement. A simultaneous derivative on all $d$ slots kills (3) because $\sum_j w_j=0$. This proves the assertion even for derivatives in the $Z$ letters.

**Leading term.** Set all ground brackets containing $Z$ equal to zero. Count factors of positive $X$ degree. At count one the result, up to a nonzero scalar, is
$$
                   [U^D]^{d-1}[U^{D+t-s}z^s\xi^t].                 \tag{4}
$$
All $Z$ letters and all negative degree must then be in the same slot. Removing the common nonzero multinomial and factorial factors, the coefficient is
$$
 \sum_j w_j^{D+t}\prod_{i\ne j}w_i^D
             =\left(\prod_i w_i^D\right)\sum_j w_j^t.
$$
The final sum is $2$ or $2^t-2$. We divide by the full scalar for each type. Every other surviving term has at least two factors of positive $X$ degree. The case $t=1$ requires a different construction since the sum would be zero.

## 4. The source and its limit

For $D=1$ first work on the subspace $[z]=0$ for every $z\in Z$. Use (3) for $t\ge2$ and keep $[z z'\xi]$ for $t=1$. The latter is harmonic there, since a contraction leaves a ground letter in $Z$. The total site degree of these factors is at most $\sum t_i=v$.

To impose the remaining highest conditions replace each $z$ inside brackets by
$$
                              z-\frac{[z]}{[u]}u .
$$
The coefficients are ground expressions. The substitution sends $[z]$ to zero, is invariant under adding multiples of $u$ to $z$, and preserves harmonicity. For the last assertion, the coefficients are killed by contractions, and a fixed shear conjugates a contraction to a linear combination of contractions. Equivalently, the only possibly nonzero commutators among the three families are $[B,A]$ of type $C$ and their reversals.

Each alternating column of $Z$ positions has at most a simple pole at $[u]=0$, since the polar part of the substitution has rank one. Thus $[u]^{\sigma_1}$ clears all denominators. Pad by more $[u]$ to reach $a$ sites if $a\ge v+\sigma_1$. The core degree is then $a+v-h=c-e$.

To see independence set $[u]=1$ and the ground $[z]$ to zero. At the least count $k$ of factors of positive $X$ degree in a proposed relation, (4) recovers exactly the corresponding basis products (1). Each input with $k$ brackets gives its original product in count $k$ and has no terms of smaller count. A relation is therefore impossible. We have $S=A$, proving Theorem 2 by (2), also when $A=0$.

## 5. Ground coordinates in the target

Now $D=2$. Write
$$
 Q_{ij}=[u_i u_j],\quad G(z)_i=[u_i z],\quad W(z,z')=[zz'],
 \quad \Delta=\det Q .
$$
Also use $Q(U,V)=[UV]$ and $Q(U)=Q(U,U)$. First work on the subspace $G=0$. Both contraction families preserve its equations. On the open set $\Delta\ne0$, substituting
$$
 z^\circ=z-\sum_i (Q^{-1}G(z))_i u_i,\qquad
 W^\circ(z,z')=W(z,z')-G(z)^{\mathsf T}Q^{-1}G(z')                  \tag{5}
$$
sends $G$ to zero and $W$ to $W^\circ$. As in Section 4, pulling back a harmonic polynomial from this subspace gives a rational harmonic expression annihilated by all the $A_{ij}$. The substitution respects the core group and both smaller groups.

Use (3) unchanged for $t\ge2$. For $t=1,s=2$ the two-site polynomial on $G=0$ is
$$
                   F(z,z')=Q(U)[U z z'\xi]-\tfrac13[zz'][U^3\xi]. \tag{6}
$$
A core contraction cancels between the two terms, and a $Z$ contraction leaves a mixed ground coordinate. At $G=W=0$ it gives exactly the leading expression (4) with $d=2$.

In some of the $Z$ positions we will need a second operation depending linearly on $r\in H$. In (3) simply replace that position by $r$. In (6) at most one of the two positions will receive this operation. In its first position use
$$
             F^*(r,z')=F(r,z')-Q(U,r)[U^2 z'\xi] ,                 \tag{7}
$$
where $F(r,z')$ means literal substitution in (6). On $G=0$ the second term of (6) then vanishes. A $Z$ contraction on the remaining two terms gives $Q(U)Q(U,r)-Q(U,r)Q(U)=0$ up to the common letter coefficient. A core contraction gives mixed ground coordinates. Thus (7) too is harmonic there. The difference between (7) and literal replacement has a factor $Q(U,r)$. This factor will be essential.

## 6. One determinant for two singleton columns

Assume $g\ge1$ and the limiting highest space is nonzero. Put $m=\max(1,\sigma_2)$. The columns beyond the first $m$ columns of $\sigma$ each have just one position. Each of the $\ell$ brackets meeting the first column has at most one such position if it has $t=1$. Of the other $x=k-\ell$ brackets, each with $t=1$ and two such positions requires us to set one of them aside. This leaves at least $\sigma_1-m-x$ available positions. Make disjoint pairs among them, using as many as possible. With $P$ pairs we have
$$
       2P\ge \sigma_1-m-x-1,\qquad
       2p=2(\sigma_1-P)\le\sigma_1+m+x+1\le g+3+x.                 \tag{8}
$$
The last step counts boxes outside the first column. In particular no bracket (6) has two positions in the pairing.

On $G=0$, for each pair of positions carrying $z,z'$ take the sum of the original expression and the following term
$$
          W(z,z')\sum_{i,j}(Q^{-1})_{ij}
                    \bigl(\text{replace the two positions by }
                           u_i,u_j\text{ using Section 5}\bigr).     \tag{9}
$$
Use all pairs by multilinearity, expanding over subsets of pairs. The original directions $U$ in the individual brackets are left free. Different pairs can touch the same nonlinear bracket, in which case the indicated literal replacements are simultaneous. All terms are harmonic on $G=0$. The ground coefficient in (9) has site degree zero. The contraction with $Q^{-1}$ makes the operation equivariant under the core group. The operation is multilinear and equivariant in the deficit letters, so the original highest tensors still give highest vectors for $Z$. The same holds for $X$.

**Pole calculation.** Pull back by (5). Every unpaired column costs at most one power of $\Delta$. Indeed write $Q_{11}=a_0$, $Q_{12}=b_0$. At the generic point of $\Delta=0$ we have $a_0\ne0$ and
$$
                  Q^{-1}=\begin{pmatrix}a_0^{-1}&0\\0&0\end{pmatrix}
                   +\frac{1}{a_0\Delta}
                         \binom{-b_0}{a_0}\begin{pmatrix}-b_0&a_0\end{pmatrix}.
$$
Thus the entire singular summand has rank one. In any alternating column, two copies of this summand vanish. All positions in a column of height greater than one are unpaired.

For a pair, first take literal replacements in (9). In the two positions the combined tensor is
$$
             z^\circ\otimes (z')^\circ+
             W^\circ(z,z')\sum_{i,j}(Q^{-1})_{ij}u_i\otimes u_j.   \tag{10}
$$
It has at most a simple pole. To see the cancellation multiply by $\Delta^2$ and reduce modulo $\Delta$. With $J=\operatorname{adj} Q$ the candidate double pole has core coefficient matrix
$$
          JG(z)G(z')^{\mathsf T}J-
                       (G(z)^{\mathsf T}JG(z'))J .
$$
This vanishes because $J$ is symmetric of rank at most one there. For any correction from (7) at least one factor $Q(U,u_i)$ contracts against $Q^{-1}$, removing that inverse from (9). Only the simple pole of $W^\circ$ remains for this pair. This argument uses the full formula (7) before setting mixed ground coordinates to zero.

The estimates multiply. Indeed after expanding the corrections from (7), the remaining literal replacements act on disjoint tensor positions through (10), and the other columns still enter by alternating multilinearity. The product has pole order at most $\sigma_1-P=p$. The only possible denominator is a power of the irreducible $Q_{11}Q_{22}-Q_{12}^2$ in a polynomial ring. Thus multiplying by $\Delta^p$ gives a polynomial. It adds $2p$ sites and transforms by $\det^{2p}$ on the core.

**What remains on restriction.** At $G=W=0$ with $Q$ invertible, (5) acts trivially and every correction (9) vanishes. Up to the factor $\Delta^p$, in count $k$ of $X$-positive brackets we have exactly the product of (4) for the original list. Only higher counts can accompany it.

## 7. Placing the core degrees

For the proof of Theorem 1 we may take $e=0,1$ by the [four-slot comparison](../four-slot-transfer/Four.md#1-statements). Use [one deficit](../one-deficit/Comparison.md#1-moving-boxes-out-of-the-last-row) at $g=0$. We assume $g\ge1$ and $A>0$.

Write $d_i=2$ for $t_i=1$ or even, $d_i=3$ for odd $t_i\ge3$, and $D_0=\sum_i d_i$. Before the power of $\Delta$ the site count is $D_0$. Regard each bracket construction as a binary form in its own direction $U_i$, by which we mean a polynomial in the two scalar coefficients of $U_i$. Its degree is
$$
                 N_i=2d_i+t_i-s_i .
$$
Indeed this is the degree in (3), (6) and (7). Include one more form of degree one for the auxiliary letter if $e=1$. The sum of all degrees is $2D_0+v-h+e=2D_0+2$.

We need to divide the degrees into two groups whose sums are even and at most $C=c-2p$. Write $2l$ for the absolute difference of their sums. Since the larger sum is $D_0+1+l$, what we need is
$$
                             D_0+2p+l\le b .                       \tag{11}
$$
A group can be empty. Within either group we can pad to $C$ with copies of $Q(U)$ of degree two. The total padding is $C-D_0-1=b-2p-D_0$ sites.

Here is a partition of the degrees sufficient for (11). Keep even degrees as individual blocks. Pair odd degrees to form even blocks, reserving one pair of degrees $3,3$ from the linear brackets to be placed last if $n\ge2$. Before this last pair, each block is at most $10+2R+2x$. In fact for $R_i=(t_i-2)_+$ and $x_i=\mathbf1_{s_i=0}$ each odd degree is at most $5+2R_i+2x_i$, and each even degree is at most $6+2R_i+2x_i$. For odd $t_i\ge3$ and odd degree one has $s_i$ even, so either $s_i=0$ or $s_i\ge2$. This gives the odd estimate in the only tight case. Also $\sum_i x_i\le x$ by the first column. The auxiliary degree one obeys the same estimate with no extra charge.

Place each block in the group with the smaller sum. The difference never exceeds the largest block so far. A final block of size six changes an absolute difference $d$ to $|d-6|$. We obtain
$$
 l\le 5+R+x,\qquad l\le 3+R+x\quad\text{if }n\ge2.
$$
Since $d_i\le t_i+\mathbf1_{t_i=1}$, (2) and (8) give
$$
 \begin{aligned}
 D_0&\le v+n=4g+4-2e-2x-R-2y,\\
 D_0+2p&\le 5g+7-2e-x-R-2y .
 \end{aligned}
$$
This proves (11) if $b\ge5g+10$ and at least one of $n\ge2$, $y\ge1$, $e=1$ holds.

In the remaining case $g=n=1$, $e=0$. There is one bracket $(s,t)=(2,1)$, and $\ell-1$ brackets with $s=1$. Every further bracket has $s=0$. The other $t$ values sum to $\ell+2$ and are at least two, so $\ell\le4$. After subtracting two per other bracket, the remaining units give exactly the five lists in the table. Here $2p\le4$ since $\sigma_1=2$. The degrees shown include the linear bracket.

| $\ell$ | Other $(s,t)$ | Two group sums | $D_0$ | $D_0+4+l$ |
|---|---|---|---|---|
| 1 | $(0,3)$ | $3+9,\ 0$ | 5 | 15 |
| 2 | $(1,4)$ | $3+7,\ 0$ | 4 | 13 |
| 2 | $(0,2),(1,2)$ | $3+5,\ 6$ | 6 | 11 |
| 3 | $(1,2),(1,3)$ | $3+5,\ 8$ | 7 | 11 |
| 4 | $(1,2)^3$ | $3+5,\ 5+5$ | 8 | 13 |

Thus $b\ge15$ suffices in this case as well.

## 8. A binary contraction that detects the source

Give all directions in the first group the same value, and likewise for the second group. Include the padding of Section 7. For a term $f(U)g(V)$ of bidegree $(C,C)$ in the two directions, write $f_j,g_j$ for the ordinary coefficients indexed by the second coordinate exponent. Take the contraction
$$
                         \sum_{j=0}^C
                      \frac{(-1)^j f_j g_{C-j}}{\binom Cj}.        \tag{12}
$$
Extend by linearity to the entire expression. This pairs the two symmetric tensors through the alternating form in each position. It supplies core character $\det^C$, hence together with $\Delta^p$ gives $\det^c$. More explicitly, changing the core letters by a matrix changes each of the two directions by the induced substitution, since every contraction in (9) is intrinsic. The alternating pairing supplies one determinant per position. The contraction commutes with the smaller groups and with the joint kernel conditions. We now have actual target vectors on $b$ sites.

For all lists at once make the following evaluation. Set $G=W=0$ and $Q(U)=u^2-w^2$ for direction coordinates $(u,w)$. For every bracket of (1) denote the corresponding source generator by $Y_{\eta,\nu}$. Evaluate the target coordinates with that small monomial by
$$
               [U^{m_i} Z^\eta X^\nu]\longmapsto
                  Q(U)^{\lfloor m_i/2\rfloor}
                         u^{m_i\bmod2}\,Y_{\eta,\nu},
                  \qquad m_i=2+t_i-s_i.                            \tag{13}
$$
This prescribes consistent values by comparing coefficients of $u,w$. Set any other bracket of positive $X$ degree to zero. Evaluate the auxiliary letter at the first coordinate. These assignments are only used to test independence. They leave at most one source variable per bracket, and every surviving positive-$X$ bracket contributes exactly one.

In count $k$, using (4) and (6) and including the padding, each group therefore yields, apart from the input monomial, a form
$$
                    (u^2-w^2)^{(C-r)/2}u^r
$$
where $r$ counts odd degrees in the group. Call these counts $r_1,r_2$. Both are even. They satisfy $r_1+r_2\le k+e\le D_0+1\le C$. In (12) only even $j$ occur and all nonzero terms have sign $(-1)^{C/2}$. There is at least one, since the first form has every even exponent through $C-r_1$, and the second has every even exponent through $C-r_2$. Their supports match under $j\mapsto C-j$ as $r_1+r_2\le C$.

The leading result is thus a nonzero scalar times the original basis product. The scalar is independent of the summand within the alternating tensors of that product. The factor $\Delta^p$ is also nonzero here. The terms of higher count cannot change this conclusion. A nontrivial relation would give one among the basis products of its least count after (13). This proves independence and establishes
$$
                              S\le A\le T .
$$
This finishes Theorem 1. $\square$
