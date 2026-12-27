# A harmonic lift for a symmetric group of factors of degree one in the negative letters

This lemma is part of the [odd-width comparison](Proof.md). We work over $\mathbb C$, with the positive-letter convention. Site difference is $d$ and the core $H$ has dimension $d\ge2$. A bracket $[f]$ for a one-site monomial of positive degree minus negative degree $d$ is a free polynomial generator. Extend brackets linearly. All row operations and contractions act as sums over sites, hence as derivations on the polynomial algebra of brackets.

## 1. What is to be lifted

Take a positive letter $w$ separate from $H$, a further space $Z'$ of positive letters, and negative letters in $X$. Set $K=H\oplus\mathbb Cw$. For a positive multiple $m$ of $4d$ put
$$
              r=2\lceil(d+1)/2\rceil,\qquad p=2m-m/d .
$$
We construct a multilinear expression in $z_i\in Z'$ and $\xi_i\in X$, $1\le i\le m$, homogeneous of degree $m$ in $w$. Its input represents the product of the formal generators $Y_{wz_i,\xi_i}$, symmetric in the pairs $(z_i,\xi_i)$, with alternation in the $z_i$. The notation for the positive label means the symmetric product of the letters $w,z_i$. We may polarize $w$ into a symmetric group of $m$ letters.

**Lemma 1.** The output has $2m+2r$ sites and character $\det^{p+2r}$ on $H$. It is killed by all positive-negative contractions, and by raising from $w,Z'$ to $H$. It is equivariant in the smaller letters, in the sense of tensor operations on the labelled positions. For recovery kill any bracket containing $w$ or $Z'$ with no negative letter and any bracket having one letter from $w,Z'$ and one negative letter. Then the only surviving sites have either no smaller letters or exactly one $w$, one $Z'$ and one negative letter. Under
$$
              [g]\mapsto G(g),\quad
              [w f z_i\xi_i]\mapsto P(f) Y_{wz_i,\xi_i},
       \qquad g\in\operatorname{Sym}^d H,\ f\in\operatorname{Sym}^{d-1}H,
$$
with $G,P$ arbitrary functionals, the result is the original alternating product times a fixed nonzero polynomial in $G,P$. The same identity holds after polarizing $w$, then mapping all the smaller positive letters into one common space. The alternating product itself may become zero after such a map.

## 2. A polynomial on a pencil

Denote by $D,E$ two independent variable functionals on $\operatorname{Sym}^d K$, equivalently forms on $K$. On the special pairs
$$
                   D=G,\qquad E=w^* P                                         \tag{1}
$$
extend $G,P$ from $H$ by zero on positions containing $w$, and interpret $E$ as the functional zero except on one $w$, where $E(wf)=P(f)$. This fixes the polarization scalar. Here $w^*$ annihilates $H$ and is one on $w$.

**Claim.** There is a polynomial $L_m(D,E)$ of bidegree $(m,m)$, invariant under $SL_2$ on the pencil, of $H$ character $\det^p$, killed by raising $w$ to $H$, of $w$ degree $m$, and nonzero as a polynomial on (1).

First take $n=2d$. We seek a polynomial $L$ with the indicated letter properties with $n$ in place of $m$, initially without the pencil invariance.

For $d\ge3$ use the complementary binary words of [the invariant construction](../even-quarter/Core.md#2-a-supply-of-invariant-factors) with dimension $d$ and degree $d$, giving $2d$ determinants on $2d$ slots. Each determinant uses $d$ slots. We also need $2(d-1)$ determinants on $H$ with $n$ slots each of degree $d-1$, nonzero on identical arguments $P$. Use the same construction at degree $d-1$, including the two squared determinants at $d=3$. The word counts are sufficient since $2^{d-2}\ge d$ at $d\ge4$.

Use the first system on $n$ slots paired with $D$, the second on $n$ further slots paired with $E$. Enlarge each determinant of the first system to a determinant on $K$ by appending one of the $E$ slots, a different one each time. Both systems now have degree $d$ at every slot. Each enlarged determinant is invariant under raising $w$ to $H$. The whole product has $w$ degree $n$ and $H$ character $\det^{n+2(d-1)}=\det^{2n-n/d}$. Evaluate on (1). The $w$ in every enlarged determinant must be in the appended slot since $D$ kills all other choices. The value is the product of the two nonzero invariant polynomials. This proves the required nonvanishing.

For $d=2$, use the bidegree $(4,4)$ part of
$$
              \det\nolimits_K(D+E)^2\det\nolimits_H(D|_H)
$$
in symmetric matrix notation. This has the required letter properties. On (1) the first determinant is linear in $D$ and quadratic in $E$ since the $ww$ entry is zero. It is nonzero for $G$ the identity and $P$ the first coordinate. The displayed bidegree part therefore survives.

### Making the pencil invariant

The polynomial $L$ has real coefficients, and a real point of (1) gives a nonzero value. Take the normalized average
$$
              L_{2n}(D,E)=\int_{SU(2)}
                 L(aD+bE,-\overline b D+\overline a E)^2\,d\mu ,
                 \qquad |a|^2+|b|^2=1 .
$$
This is an average of a polynomial square, with no conjugation of its variables. It is polynomial and invariant under $SU(2)$, hence under $SL_2(\mathbb C)$ by complexification. It has bidegree $(2n,2n)$ by the diagonal torus and total degree. All letter conditions commute with the average, with characters doubled by squaring.

Why is it nonzero? At the chosen point $D$ contributes no $w$ and every $E$ contributes exactly one. Each surviving term before squaring must therefore use $n$ copies of $E$ and $n$ of $D$. Since $L$ has bidegree $(n,n)$, its scalar multiplier in that term has the form
$$
                          |a|^{2i}(-|b|^2)^{n-i} .
$$
It follows that the value before squaring is real on the whole integration domain. It is nonzero at the identity, so the average of its square is strictly positive. Take the $m/(2n)$ power of $L_{2n}$ for $L_m$. This proves the claim.

## 3. Implementing the contractions

In $L_m$ replace $D(f)$ by the ground bracket $[f]$ for $f\in\operatorname{Sym}^d K$. Polarize the $m$ occurrences of $E$ symmetrically into the functionals
$$
                       E_i(f)=[f z_i\xi_i] .
$$
Alternate in the $z_i$. This gives $2m$ sites. Each contraction from $Z'$ against $X$ replaces one $E_i$ by a scalar times $D$. The result is zero, since $L_m(D,E+tD)=L_m(D,E)$ and polarizing this identity gives zero with even a single $D$ in an $E$ position. The letter conditions on $H,w$ still hold. The result is also alternating in $\xi_i$ because the unalternated expression is symmetric in the pairs.

### The core contractions with a nontrivial coefficient space

We need the contractions $B_{iv}$ from every letter of $K$ against every negative letter. Use $r$ ordered extra sites. Choose a nonzero ground polynomial $D_B$ of character $\det^r$ on $H$ using the [ground lemma](../unequal-rows/Ground.md), and let $V$ be its entire $GL(K)$ span on these sites. The original vector $D_B$ has no $w$ and is killed by raising $w$ to $H$. Keeping the whole span is important here.

Let $Q_{iv}=\sum_{\rho=1}^r u_{i\rho}\xi_{v\rho}$ for a basis $u_i$ of $K$. For each $j$ the products $Q^\alpha F$, $|\alpha|=j$, with $F$ in a basis of $V$, are independent. Indeed at general fixed core array of rank $d+1$ the $Q$ can vary freely, since $r\ge d+1$. Their span is carried to the preceding span by each $B_{iv}$. This follows by commuting through the $Q$ using
$$
 [B_{iv},Q_{kt}]
   =r\delta_{ik}\delta_{vt}
     +\delta_{ik}\sum_\rho\xi_{t\rho}\partial_{\xi_{v\rho}}
     +\delta_{vt}\sum_\rho u_{k\rho}\partial_{u_{i\rho}},
$$
since the core row operations preserve $V$. Equip these spaces with the factorial inner product on ordered columns, linear in the first entry. In that span define $J_\alpha(F)$ linearly by
$$
       \langle J_\alpha(F),Q^\beta F'\rangle
                         =\delta_{\alpha\beta}\langle F,F'\rangle
             \qquad(F'\in V,\ |\beta|=|\alpha|).
$$
As $B_{iv}$ is adjoint to multiplication by $Q_{iv}$, this gives $J_0(F)=F$ and $B_iJ_\alpha(F)=J_{\alpha-\mathbf e_i}(F)$ for a combined index $i$, with negative indices zero.

For the vector $U$ already constructed form the bracket polynomial
$$
                      \sum_\alpha (-1)^{|\alpha|}J_\alpha(D_B) B^\alpha U .     \tag{2}
$$
All $B$ contractions cancel. The $Z'$ contractions still kill this expression by commutation and the absence of $Z'$ from the $J$ factors. The operation in (2) is equivariant in $F,U$ with $F=D_B$ under $GL(K)$ and the negative group. Indeed under unitary changes the $Q^\alpha$ have action matrix $M$ in each degree, so the dual factors after accounting for $F$ have matrix $(\overline M^{-1})^{\mathsf T}$ and the adjoint operators have matrix $\overline M$. The sum pairs them invariantly. Complexification gives the assertion. In particular raising $w$ to $H$ still kills (2), and $D_B$ adds $\det^r$ on $H$ without adding to the $w$ degree.

## 4. Raising and recovery

Apply the [dummy-column shear](../staged-lift/Proof.md#5-imposing-the-remaining-equations) for raising $Z'$ to $H$, leaving $w$ unchanged. Use $r$ additional sites and a ground polynomial $D_A$ of character $\det^r$ on $H$. The $Z'$ positions form one alternating column, so a simple pole suffices. The shear commutes with raising $w$ to $H$. The full contraction kernel is preserved under the positive letter substitutions. The result has all equations and characters asserted in Lemma 1.

Kill brackets as in the statement. Every nonconstant dummy correction has a $Z'$ letter at a site with no negative degree. Every positive-order term from (2) has a differentiated $E_i$ with $z_i$ still present but no negative letter. Both disappear. In the remaining term the ground brackets must be free of $w$, and each $E_i$ must contain at least one $w$ since otherwise it has just one smaller positive letter. There are exactly $m$ copies of $w$ in total. Thus each $E_i$ has exactly one, and the specialization in the statement yields the scalar
$$
                      D_A(G)D_B(G)L_m(G,w^*P)
$$
times the specified product with alternation. This scalar is nonzero in the polynomial ring by Section 2. Polarization and the final letter identifications respect all operations, including recovery. $\square$
