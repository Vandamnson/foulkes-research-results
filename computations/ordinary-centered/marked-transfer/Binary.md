# Two receivers in the Foulkes transfer

Research draft of 20 December 2026. We show that the binary part of an extracted factor can be discarded on the canonical kernel, even on each successive order of vanishing on split forms. Two receivers suffice in the induction. We give the exact ordinary multiplicity difference for two boxes below the second row. The general comparison remains open.

## 1. What the extracted factor remembers

Let $V=B\oplus Z$ be a complex vector space with $\dim B=2$, and let $\pi:V\to B$ be projection. Write $W_i=S^i V^\vee$, with $S^i$ denoting a symmetric power. Put
$$
 X_{a,b}=S^a W_b,\qquad W_a^+=W_a/S^a B^\vee .
$$
We regard $X_{a,b}$ as polynomials $P$ of degree $a$ on degree-$b$ forms. Split forms are products of $b$ linear factors in $V$. For $b\ge2$ consider extraction
$$
       (\Delta P)(u,G)=P(uG),\qquad u\in V,\quad G\in S^{b-1}V.        \tag{1}
$$
It takes one letter from each of the $a$ symmetric slots and collects the letters in a receiver $u$. Write $\Delta_+$ for its projection to $W_a^+\otimes X_{a,b-1}$. Thus we keep only the terms using at least one letter outside the binary plane in the receiver.

Write $K^r_{a,b}$ for the polynomials whose derivatives of orders $0,\ldots,r-1$ vanish at every split form, in arbitrary directions. Set $K_{a,b}=K^1_{a,b}$ and $J^r_{a,b}=K^r_{a,b}/K^{r+1}_{a,b}$. The canonical Foulkes map evaluates $P$ on a product of $b$ vectors, so its kernel is $K_{a,b}$. Extraction respects every $K^r$, since differentiating in $G$ inserts directions multiplied by $u$.

**Theorem 1.** Let $2\le a\le b$. For every $r\ge1$ the map
$$
       \Delta_+:J^r_{a,b}\ \longrightarrow\
                         W_a^+\otimes J^r_{a,b-1}                     \tag{2}
$$
is injective. Consequently it is injective on $K_{a,b}$ with target $W_a^+\otimes K_{a,b-1}$. On the entire polynomial space,
$$
     P(uG)=P(\pi(u)G)\ \text{for all }u,G
       \quad\Longleftrightarrow\quad P=P\circ S^b\pi ,              \tag{3}
$$
where on the right we include $S^b B$ in $S^b V$.

Indeed the filtration ends in zero after order $a$. For (3) subtract $P\circ S^b\pi$. On split forms the left identity applies to each factor, so the difference is in $K_{a,b}$ and is killed by $\Delta_+$. The converse follows by substitution. Thus the assertion for a two-dimensional receiver plane is exact. The question of discarding a single direction while retaining a larger subspace is [a different problem](../strip-relations/Strips.md#111-detecting-a-missing-letter).

For a partition $\lambda$ let $t(\lambda)=\sum_{i\ge3}\lambda_i$. We will also prove
$$
      \mathbf S_\lambda V^\vee\ \text{in } K^r_{a,b}
             \quad\Longrightarrow\quad t(\lambda)\ge b-a+3r.         \tag{4}
$$
At the square a first-order equation thus needs at least three boxes below the first two rows, and an equation vanishing also to first order needs at least six. Section 6 applies (2) to the ordinary comparison, including arbitrary combinations of the highest vectors used in the earlier exchange test.

## 2. The first three transverse weights

Give coordinates on $S^{b-j}B\otimes S^j Z$ transverse weight $j$ and add the weights in products. We recall the starting estimate for the first derivative argument. The calculation here goes directly through a bilinear form on binary polynomials.

**Lemma 2.** Every transverse weight occurring in $K_{a,b}$ is at least three when $2\le a\le b$. The same holds in coordinates adapted to any binary plane.

**Proof.** Use $U_i=S^i B$. A binary form $f=\prod_i l_i$ with distinct factors has the property that $Q_i=f/l_i$ form a basis of $U_{b-1}$, by evaluating at the individual roots. In $\prod_i(l_i+z_i)$ with $z_i\in Z$ we can therefore prescribe the first transverse coefficient arbitrarily. This proves the assertion in weights zero and one.

For weight two restrict to a single transverse direction $z$ and write a form as $f+zg+z^2 h+\cdots$. A relation has the form
$$
                     A_f(h)+D_f(g,g)=0                              \tag{5}
$$
on split forms. Here $A_f$ is linear and $D_f$ symmetric bilinear, of degrees $a-1$ and $a-2$ in $f$ respectively. Expanding the split factors $l_i+\eta_i z$ gives
$$
  D_f(Q_i,Q_i)=0,\qquad
  2D_f(Q_i,Q_j)=-A_f\big(f/(l_i l_j)\big)\quad(i\ne j).
$$
In particular $2D_f(Q_i,l_i R)=-A_f(R)$ for every $R\in U_{b-2}$ since the $f/(l_i l_j)$ for $j\ne i$ form a basis there.

Choose binary coordinates $x,y$ so $f=\prod(x-t_i y)$ up to scale, and normalize $f$ to be monic. For $S\in U_{b-2}$ expand $yS=\sum c_i Q_i$. Then $\sum c_i=0$ by leading coefficients, and $xS=\sum t_i c_i Q_i$. Multiplying the last identity for $D_f$ by $c_i$ and summing gives
$$
                    D_f(yS,xR)=D_f(xS,yR).
$$
In monomial bases this makes the entries constant along each antidiagonal. Hence $D_f(g,h')=H_f(gh')$ for a unique functional on $U_{2b-2}$. By density this holds for all $f$ and $H_f$ is polynomial of degree $a-2$ in $f$.

On the affine chart use the Wronskian $\mathcal W(f,g)=fg'-f'g$ of binary degree-$b$ forms. Its values with $f$ fixed span the squares of the $Q_i$ for squarefree $f$. Indeed using $g=yQ_i$ gives these squares up to sign, independent by evaluation, and the kernel in $g$ is the line of $f$. Thus
$$
                    H_f(\mathcal W(f,g))=0\qquad\text{for all }f,g. \tag{6}
$$

We use [Aprodu, Farkas, Papadima, Raicu and Weyman, Theorem 1.5](https://arxiv.org/pdf/1810.11635#page=4). For this theorem take the vector space $U_b^\vee$ of dimension $b+1$ and the subspace $\mathcal W^*(U_{2b-2}^\vee)$ of its exterior square. The Wronskian is onto since every monomial of degree $0$ through $2b-2$ is obtained up to scale from two distinct powers of degrees at most $b$. The subspace therefore has dimension $2b-1$, and its annihilator contains no nonzero decomposable bivector since $(g/f)'=0$ implies proportionality. The cited theorem gives injectivity of the Koszul map on this subspace tensored with $S^{b-2}U_b^\vee$. Evaluated at $f$ and paired with $g$, that map is exactly (6), up to sign. A nonzero solution of smaller degree could be multiplied up to degree $b-2$. Hence $H=0$ and then $A=0$.

For several transverse letters the preceding restriction to all single directions kills the entire term linear in the second transverse coefficient, by polarization of the square of the direction. The remaining quadratic in the first transverse coefficients vanishes because they can all be prescribed at once. This proves Lemma 2.

## 3. Detecting the first derivative

We give the argument from Sections 4 and 5 of the earlier project note on canonical injectivity from projection to a binary plane, with a weaker hypothesis. Only the derivative on split forms needs to be independent of the transverse part of a spectator. This proves (2) at $r=1$.

Take $P\in K_{a,b}$ whose image in $W_a^+\otimes J^1_{a,b-1}$ vanishes. For vectors $u_1,\ldots,u_b$ let $L=\prod_i u_i$ and $x_i=\pi(u_i)$. For a subset $T$ of size $t$ set
$$
     D_T=dP_L\left(w^t\prod_{k\notin T}u_k\right),\qquad w\in V.      \tag{7}
$$
For each spectator $k\notin T$ this is a first derivative in $G$ of (1) at a split form, so it depends on $u_k$ only through $x_k$. Here $G$ is the product omitting $u_k$ and the direction is the argument of (7) divided by the displayed factor $u_k$. Thus (7) has degree $a$ there and degree $a-1$ in each omitted factor $u_i$ with $i\in T$.

For $t=0,1$ we have zero by homogeneity and differentiation along the split locus. For $t=2$ the two omitted vectors generically span a plane projecting isomorphically onto $B$. Replace all spectators by the lifts of their projections into this plane. The base point is now binary in that plane and the direction in (7) uses at most two letters outside it. Lemma 2 in these coordinates gives zero. Density removes the genericity condition.

Suppose some $D_T$ is nonzero and choose the smallest such $t$, now at least three. For $i\in T$,
$$
                  (u_i\cdot\partial_w)D_T=t D_{T\setminus\{i\}}=0. \tag{8}
$$
Thus $D_T$ vanishes if two omitted vectors coincide. Indeed first put $u_j=u_i+\epsilon w$ for distinct omitted indices. For $\epsilon\ne0$ the argument $w$ is in the span of the omitted vectors. Translation invariance from (8) and positive degree in $w$ give zero, and we can specialize $\epsilon$ to zero.

**Repeated projection.** For $i\in T$ and $k\notin T$, we claim the binary bracket $[x_i,x_k]$ divides $D_T$. Relabel to take $i=1$ and $2,3\in T$. With $x_2,x_3$ independent choose $u_0=c_2u_2+c_3u_3$ projecting to $x_1$. Put
$$
              u_1=u_0+h,\qquad u_k=u_0+\alpha h,\qquad h\in Z.
$$
With other arguments fixed denote the value of (7) by $A(h)$. Spectator independence makes it independent of $\alpha$. Express $u_k=\alpha u_1+(1-\alpha)u_0$ in the direction of the derivative only. At the same base point $L$ this gives
$$
  A(h)=\alpha A(\alpha h)+(1-\alpha)
       \sum_{i=2,3} c_i D_{(T\setminus\{i\})\cup\{k\}} .               \tag{9}
$$
The first term exchanges the roles of 1 and $k$. In the sum the omitted factors 1 and $k$ coincide at $\alpha=1$. Differentiating there gives $(1+h\cdot\partial_h)A=0$, so $A=0$ in every degree. Homogeneity gives vanishing for proportional projections and the bracket is irreducible. This proves the claim.

For fixed $i\in T$ divide out the $b-t$ pairwise coprime brackets with the spectators. The quotient is still killed by $u_i\cdot\partial_w$, and its degree in $u_i$ is $a-1-b+t<t$, whereas its degree in $w$ is $t$. This forces zero. Indeed with factorial norms the adjoint of $E=u_i\cdot\partial_w$ is $E^*=w\cdot\partial_{u_i}$ and
$$
             \|EF\|^2-\|E^*F\|^2=(\deg_w-\deg_{u_i})\|F\|^2.
$$
This contradiction proves that all (7) vanish. Taking the full set and using that powers span shows $P\in K^2_{a,b}$.

## 4. Two receivers detect every higher derivative

We now prove (2) by induction on $r$. The case $a=1$ has no linear equations since powers span. For $r\ge2$ assume the conclusion in order $r-1$ for all pairs in range. Take $P\in K^r_{a,b}$ with zero image under (2).

Fix a split $G$ of degree $b-1$ and arbitrary $H_1,\ldots,H_{r-1}$ of that degree. Consider
$$
   A(u,w)=d^r P_{uG}(w^b,uH_1,\ldots,uH_{r-1}).                     \tag{10}
$$
It has bidegree $(a-1,b)$ in $u,w$. Write $u=x+z$, $w=y+v$ with $x,y\in B$ and $z,v\in Z$. Then
$$
   (x\cdot\partial_y+z\cdot\partial_v)A
           =b\, d^r P_{uG}(u w^{b-1},uH_1,\ldots,uH_{r-1})           \tag{11}
$$
is independent of $z$ by the hypothesis at order $r$. It is important here that $G$ need only be split and that all the $H_i$ are free.

**A degree bound.** Write $A_j$ for the homogeneous part in $z$ of degree $j$, and put $D=z\cdot\partial_v$, $E=x\cdot\partial_y$. Equation (11) gives
$$
                 D A_j=-E A_{j+1},\qquad D^{a-j}A_j=0
                                  \quad(0\le j<a),                  \tag{12}
$$
where $A_a=0$. The operators commute. Every part of $A_j$ of degree $m\ge a$ in $v$ vanishes. In fact $D^k$ is injective on bidegrees $(j,m)$ in $(z,v)$ for $k\le m-j$. In a finite $\mathfrak{sl}_2$ string at degree difference $m-j\ge0$ there are at least $m-j$ further steps in the direction of $D$. This follows also from $D^*D^i F=i(q-i+1)D^{i-1}F$ for a starting vector killed by $D^*$ at difference $q$, and decomposition into strings. The distinct $v$-degrees remain distinct after the same number of steps, so (12) applies separately.

**The largest degree.** Suppose $P\notin K^{r+1}_{a,b}$. For some $G,H_i$, (10) must be nonzero. Otherwise each directional derivative $P_R=dP(R)$, $R\in S^bV$, belongs to $K^{r-1}_{a-1,b}$ and its entire extraction vanishes in order $r-1$, by polarization of $w^b$. Indeed the order $r-1$ derivative of $P_R(uG)$ in $G$ is (10) with $w^b$ replaced by $R$. Induction at $(a-1,b)$ would give $P_R\in K^r_{a-1,b}$ for all $R$, a contradiction.

Choose the largest degree $m$ in $v$ occurring in (10) over all the choices. By (12), $k=b-m\ge1$. Write $A^{[m]}$ for this component. At degree $m$ in $v$, the second term on the left of (11) would have to come from degree $m+1$. Thus
$$
                (x\cdot\partial_y) A^{[m]} \text{ is independent of }z.
                                                                         \tag{13}
$$

**The second receiver.** Put $G=u'G'$ and $H_i=u'H'_i$ in (10), with $G'$ split of degree $b-2$, $H'_i$ arbitrary and $u'=x'+z'$ in the same decomposition. For $b=2$ take $G'=1$. The resulting expression is symmetric in $u,u'$. In degree $m$ in $v$, every component of positive degree in both $z,z'$ is killed by
$$
                      x\cdot\partial_y,\qquad x'\cdot\partial_y .
$$
For generic $x,x'$ these span both binary derivatives. The component has positive degree $k$ in $y$, so it vanishes. This is the only place where two receivers are needed.

To spell out the two uses of induction, take $R$ in $S^kB\cdot S^m Z$ and expand
$$
                    P_R(uG)=\sum_\nu u^\nu Q_\nu(G) .              \tag{14}
$$
All $Q_\nu$ belong to $K^{r-1}_{a-1,b-1}$. Polarization of the result with two receivers says that for each $u^\nu$ using $z$ the projected extraction of $Q_\nu$ vanishes on $J^{r-1}$. Induction at $(a-1,b-1)$ gives $Q_\nu\in K^r_{a-1,b-1}$ for all these coefficients. Thus $P_R$ itself has zero projected extraction in order $r-1$. Induction at $(a-1,b)$ gives $P_R\in K^r_{a-1,b}$. As $R$ ranges over the span of $y^k v^m$ in (13), this contradicts the definition of $m$.

For $a=2$ the first application at $a-1=1$ just uses that there are no linear equations. This completes the proof of Theorem 1.

## 5. Cost of vanishing on split forms

Fix $d=b-a\ge0$. Iterating (2) gives an injection
$$
 J^r_{a,b}\ \longrightarrow\
              S^d(W_a^+)\otimes J^r_{a,a}.                          \tag{15}
$$
The same holds for $K_{a,b}$ and $K_{a,a}$. Indeed the new factors enter through their product and are symmetric before projection. The maps respect the block diagonal group $\mathrm{GL}(B)\times\mathrm{GL}(Z)$. Each projected factor contributes at least one transverse letter. For $r=1$, Lemma 2 at the square therefore gives (4) on $J^1_{a,b}$.

For the higher orders write
$$
         N_b=\bigoplus_{j=2}^b S^{b-j}B\otimes S^j Z .
$$
At a generic split form the tangent directions from varying one factor, together with $N_b$, span $S^b V$. Indeed modulo $N_b$ one can first vary the binary product arbitrarily. The products of the projected factors omitting one span $S^{b-1}B$ as in Lemma 2. Varying the outside components then gives the entire component with one transverse letter.

The $r$th derivative of $P\in K^r_{a,b}$ kills any such tangent direction in any argument, by differentiating a vanishing derivative of order $r-1$. Thus we have an injection
$$
        J^r_{a,b}\ \longrightarrow\
              S^{r-1}(N_b^\vee)\otimes J^1_{a-r+1,b} .              \tag{16}
$$
Take $r-1$ derivatives along $N_b$. If all the resulting polynomials vanish through first order, the preceding span shows that the $r$th derivative vanishes at generic split forms and hence everywhere on the split locus. The case $r\ge a$ is vacuous since powers span and the derivatives of order $a-1$ would be linear equations.

The first factor of (16) costs at least $2(r-1)$ transverse letters. The second costs at least $b-(a-r+1)+3$ by (15) for that smaller order. Adding gives $d+3r$ on $J^r_{a,b}$ and hence on $K^r_{a,b}$ by the finite filtration. This proves (4), since a highest vector uses exactly $t(\lambda)$ transverse letters in the standard coordinates.

For example the entire part of the canonical kernel with $t(\lambda)\le d+5$ is detected by its first derivatives on split forms. Below $d+3$ the canonical map itself is injective, recovering the earlier comparison. For an additional bound let $p=ab-\lambda_1$. Applying [the tangent estimates](../tangent-transfer/Tangent.md#1-a-bound-for-the-canonical-kernel) to the smaller pair in (16) gives
$$
             p\ge 2b-a+3r+1,\qquad 2p+t(\lambda)\ge6b-4a+10r.       \tag{17}
$$
Indeed each derivative direction costs at least two letters outside the first letter and at least two outside the first two. The estimates apply to every weight of the smaller kernel since a highest weight maximizes each initial partial sum. This use of the earlier bounds is separate from the proof of (2) and (4).

## 6. The ordinary comparison and the square kernel

Write $Y_j=S^j W_a$ and $K=K_{a,a}\subset X_{a,a}=Y_a$. The ordinary question is whether each irreducible multiplicity in $X_{a,b}$ is at most its multiplicity in $Y_b$. As in the [one-exchange paper](../gradient-lift/Gradient.md#4-using-only-the-part-missed-by-the-square), use the map
$$
 P\longmapsto P(u_1\cdots u_d G),\qquad G\in S^a V ,
$$
to identify $K_{a,b}$ with a subspace $L_d$ of $Y_d\otimes K$. For $d\ge1$ it is the kernel of the letter exchange restricted to $Y_d\otimes K$. Here the earlier letter space is $V^\vee$. Equation (15) says that keeping just the components with an outside letter in every receiver is injective on $L_d$.

**A whole family of square coefficients.** In a basis of $V^\vee$ beginning with the two binary letters $x_1,x_2$, set
$$
 U=\{F\in K:(x_i\partial_{x_j})F=0\ \text{for all }i\le2<j\}.
$$
Each operator acts on all tensor positions. This space contains all highest vectors and their entire orbits under the two diagonal blocks, since those blocks normalize the space of the displayed raises. The following vanishing is simultaneous over the different types and copies.
$$
                    L_d\cap(Y_d\otimes U)=0\qquad(d\ge1).            \tag{18}
$$
For $d=1$ the intersection is stable under the upper triangular group. A nonzero intersection has a vector of lexicographically largest weight there, killed by all raises. The cross-block raises already kill the second factor. Thus the first factor uses only binary letters, contradicting (2) on the full kernel. For larger $d$ fix the other $d-1$ receivers. The remaining polynomial is the extraction from a member of $K_{a,a+1}$, so the first case applies to every coefficient. In particular (18) recovers the eight-dimensional string of type $(14,7,2,2)$ at order five without a rank calculation. It also covers arbitrary sums of such strings.

**A rank bound.** Every nonzero extraction in $W_a\otimes K_{a,b-1}$ from $K_{a,b}$ has matrix rank at least five. For this conclusion we also use [the tangent-space injection](../tangent-transfer/Tangent.md#2-one-multiplication). If rank at most four occurs, the closed invariant projective locus contains a highest line. Indeed take a diagonal limit to a weight line and maximize the weight lexicographically, using a unipotent limit if a raise is nonzero. The receiver support is then a space of monomials closed under replacing any letter by an earlier one.

If a monomial uses at least three letters outside $x_1$, closure gives the four binary monomials $x_1^{a-i}x_2^i$, $0\le i\le3$. Rank at most four forces binary support, contrary to Theorem 1. Otherwise every monomial uses at most two letters outside $x_1$. Two occurrences both after $x_2$ would already force the six degree-two monomials on the first three letters times $x_1^{a-2}$. All remaining possibilities lie in $x_1^{a-2}(x_1 V^\vee+x_2 V^\vee)$, excluded by the tangent-space injection. This proves the bound.

By the [projection argument of Corollary 4](../gradient-lift/Gradient.md#4-using-only-the-part-missed-by-the-square), every nonzero member of $L_d$ has rank at least $j+4$ across
$$
              Y_j\otimes (Y_{d-j}\otimes K),\qquad 1\le j\le d.      \tag{19}
$$
In that argument use minimum rank five on the degree-one contractions and project the coefficient span by three directions to retain minimum rank two. In particular any choice of $d+3$ square coefficients or fewer gives injectivity of the exchange at gap $d$.

**Retaining the partition.** Write $k^r_{a,b}(\lambda)$ for the multiplicity in $J^r_{a,b}$. For $b\ge a$ we have
$$
 k^r_{a,b}(\lambda)
   \le\sum_{\substack{\lambda/\mu\ \text{horizontal of size }a\\
                       t(\mu)<t(\lambda)}} k^r_{a,b-1}(\mu).        \tag{20}
$$
This also holds for the full kernel. Decompose the unprojected extraction into summands with second type $\mu$. Pieri gives a single possible copy of $\lambda$ per copy of $\mu$ for a horizontal strip. On a highest vector the second factor uses at least $t(\mu)$ transverse letters by strict increase down tableau columns. Thus if $t(\mu)=t(\lambda)$ the entire receiver is binary and this contribution is killed by projection. Formula (2) still detects the full highest space, giving (20). The same argument applies to $K^r$. In particular (20) counts only strips containing a box below row two, even away from the smallest transverse weight.

For clarity let $I_b$ denote the kernel of the reverse canonical map $Y_b\to X_{a,b}$. The two canonical maps have the same rank on each type by adjunction. Cancelling their images shows that the ordinary comparison is equivalent to $[K_{a,b}]_\lambda\le[I_b]_\lambda$. For example it would suffice for $[I_b]_\lambda$ to dominate the sum in (20) for the full kernel. We have no proof of such dominance. The projection in (15) is equivariant for the two blocks, so comparing its weight dimensions alone would not establish the required Schur inequalities.

## 7. Sharpness of the degree threshold

Here is a family in three letters at $a=b+1$, for every $b\ge2$. Return to the notation of Lemma 2. There is a nonzero polynomial map $f\mapsto H_f\in U_{2b-2}^\vee$ of degree $b-1$ satisfying (6). To see this take the exterior product of the $b$ columns of $g\mapsto\mathcal W(f,g)$ other than a fixed basis column. Its coordinates are homogeneous of degree $b$ and divisible by the corresponding coordinate of $f$. Indeed when that coordinate is zero the remaining columns have a linear dependence with coefficients given by $f$. After division the result is nonzero by rank $b$ for nonzero $f$ and the kernel line computation. Wedge with any $b-2$ fixed additional columns making the product generically nonzero and pair with a final argument using a volume form. This gives $H_f$.

In the expansion $f+zg+z^2 h+\cdots$ put
$$
                     P=H_f(g^2-2fh).                              \tag{21}
$$
The degree is $b+1$. On split forms the expression inside $H_f$ is a sum $\sum_i\eta_i^2 Q_i^2$, which gives zero by (6). The polynomial is nonzero because squares span $U_{2b-2}$. In fact it has order exactly one along split forms. If $H_f(fh)$ vanished for all $h$, then for a generic split $f$ the independent squares $Q_i^2$ together with $f U_{b-2}$ span $U_{2b-2}$ by evaluation at the roots. This would force $H=0$. Thus the derivative in $h$ at a generic binary form is nonzero.

The entire extraction of (21) uses only binary receiver letters. Every term with a transverse receiver letter would have residual weight at most one in $K_{b+1,b-1}$, excluded by the first paragraph of Lemma 2, which needs no inequality of degrees. For residual degree one every form is already split. Thus (2) at order one fails as soon as the bound is relaxed to $a=b+1$. Raising $P$ to the $r$th power gives order exactly $r$ and binary receiver support at degree $r(b+1)$. These are examples for the transfer theorem outside its hypotheses. They do not contradict ordinary Foulkes.

## 8. The exact ordinary difference with two boxes below row two

Return to $2\le a<b$, put $d=b-a$, and let $\delta_\lambda=[Y_b]_\lambda-[X_{a,b}]_\lambda$. Write $[n]=(1-q^n)/(1-q)$ and use $G(n,k)$ for the Gaussian binomial formed from the corresponding factorials. Define
$$
    D_{a,b}(q)=q^a G(a+b-2,a-1)
             \frac{[d][a-1][b-1]}{[a][b]}.                        \tag{22}
$$

**Theorem 3.** If $t(\lambda)\le1$ or the diagram below row two is $(1,1)$, then $\delta_\lambda=0$. For $\lambda=(ab-2-j,j,2)$ a partition,
$$
 \begin{aligned}
         \delta_\lambda &= [q^j]\, (1-q)D_{a,b}(q),\\
         D_{a,a+1}(q) &=q^a G(2a-1,a-2).
 \end{aligned}                                                     \tag{23}
$$
All the differences in (23) are nonnegative. Moreover the equations accounting for the difference in transverse weight two are generated from degree $a+1$ by multiplication by binary coordinates.

**Characters.** Use $1,q$ for the binary letters and retain the transverse character. Through transverse weight one both canonical maps have zero kernel by the first paragraph of Lemma 2. At weight two the forward kernel is zero and the reverse kernel gives precisely the difference of characters, by equality of ranks of adjoints on each type. In the reverse kernel only the symmetric transverse type occurs. Indeed an alternating type could use only the first transverse coefficients and these vary freely.

At this first possible weight the terms from a partition with two boxes below row two factor into the binary character of its first two rows times the character of the remaining two boxes. This follows by filling the top two rows completely with binary letters. The binary character of $(ab-2-j,j)$ is $q^j[ab-1-2j]$, giving the difference of consecutive coefficients in (23).

To compute the symmetric transverse part in $S^n(S^m V^\vee)$, use either one slot with transverse weight two or two slots of weight one. The answer is
$$
 Z(n,m)=G(n+m-1,n-1)[m-1]+G(n+m-2,n-2)G(m+1,2).
$$
Here $S^i(S^j B^\vee)$ has character $G(i+j,i)$ by counting multisets. Divide $Z(b,a)-Z(a,b)$ by $G(a+b-2,a-1)$. The result is
$$
 \begin{aligned}
 &[a+b-1]\left(\frac{[a-1]}{[a]}-\frac{[b-1]}{[b]}\right)
    +\frac{[b-1][a+1]-[a-1][b+1]}{[2]}\\
 &\qquad =q^{a-1}[d]\left(1-\frac{[a+b-1]}{[a][b]}\right).
 \end{aligned}
$$
Since $[a][b]-[a+b-1]=q[a-1][b-1]$, this proves (22). Cancelling factorials gives the adjacent expression. The coefficient sign in (23) follows from the actual reverse kernel.

**Generation of the equations.** We give a second description explaining the adjacent formula. Use binary degree $a$ in (21). Fix one transverse variable. The proof of Lemma 2 before the vanishing step shows that every equation of transverse weight two has the form (21) for a functional $H_f$ of degree $b-2$ satisfying (6). Indeed the cross coefficients at distinct roots force $A_f(h)=-2H_f(fh)$ on a spanning set of $h$. Conversely every such functional works. For several transverse directions polarize the one-variable equations. This accounts for all of them because the alternating type vanishes.

On the projective space of lines in $U_a$ let $\mathcal Q$ be the quotient by the tautological line. The Wronskian has constant rank $a$ for nonzero $f$, so we have an exact sequence
$$
   0\longrightarrow\mathcal Q(-1)
      \longrightarrow U_{2a-2}\otimes\mathcal O
      \longrightarrow\mathcal C\longrightarrow0 .
$$
The space of functionals is $H^0(\mathcal C^\vee(b-2))$. Working equivariantly for $\mathrm{SL}(B)$ removes constant determinant lines. Since $\mathcal C$ has rank $a-1$ and determinant $\mathcal O(a-1)$, this space equals
$$
          H^0\left((\bigwedge^{a-2}\mathcal C)(d-1)\right),            \tag{24}
$$
where the twist follows the exterior power. For $a=2$ this just means scalar polynomials of degree $d-1$.

The twisted exterior power of the quotient has a resolution whose term at position $i$, $0\le i\le a-2$, is
$$
        \bigwedge^{a-2-i} U_{2a-2}\otimes
                 (S^i\mathcal Q)(d-1-i).
$$
Locally splitting the sequence gives the ordinary homogeneous Koszul complexes, which verifies exactness. Each term has no positive cohomology for $d\ge1$. Indeed for $i>0$ use
$$
  0\to S^{i-1}U_a\otimes\mathcal O(d-2-i)
    \to S^i U_a\otimes\mathcal O(d-1-i)
    \to (S^i\mathcal Q)(d-1-i)\to0.
$$
The smallest line bundle twist is at least $1-a$ on $\mathbb P^a$, so the assertion follows from [projective space cohomology](https://stacks.math.columbia.edu/tag/01XS). Thus taking global sections of the resolution is exact. At $d=1$ only the term at position zero contributes, giving the full exterior power $\bigwedge^{a-2}U_{2a-2}$. For all $d$ the same term tensored with degree $d-1$ polynomials in $f$ maps onto (24). This proves generation. Fiberwise the map out of the exterior power wedges the selected columns with a volume element of the image of the Wronskian, then pairs with the final argument. Dividing by the omitted coordinate in Section 7 is precisely the determinant of the tautological quotient in this description.

One may also recover the vanishing in Lemma 2 from this resolution alone. For equations of degree at most the binary degree, the twist replacing $d-1$ is negative. In the resolution the term in position zero has no sections. For $1\le i\le a-2$ the term in position $i$ has zero $i$th cohomology even for arbitrary twists, since the two adjacent line bundle cohomology groups are in degrees $i$ and $i+1$, both strictly between zero and $a$. Successive connecting maps give zero sections in (24). Here $a$ denotes the binary degree, as throughout this section.

For example the adjacent dimensions for one transverse variable begin $1,5,21,84,330$ at $a=2,\ldots,6$. These count the full transverse weight, including all binary weights. The [character checks](difference.py) compare the exterior resolution, the Gaussian product and direct Schur calculations. See the [reproduction guide](README.md) and [internal review](REVIEW.md) for their scope.
