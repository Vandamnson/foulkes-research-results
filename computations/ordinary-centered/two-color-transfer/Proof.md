# Injectivity with two new slots near the bottom rows

Research draft of 30 December 2026, developed with OpenAI Codex. Independent mathematical review and formal verification are pending. Work over $\mathbb C$.

Let $a\ge2$, $b=a+2$. Consider the transfer
$$
  \mathcal M=\operatorname{Av}_b\prod_{j=1}^a E_{uj}E_{vj},
  \qquad E_{ij}=X_i\cdot\partial_{X_j},
  \qquad
  \operatorname{Sym}^a(\operatorname{Sym}^{b}V)
      \longrightarrow\operatorname{Sym}^{b}(\operatorname{Sym}^a V).
$$
The slots $u,v$ start empty. The product takes one letter from every old slot to each new slot and then we average over the $b$ slots. For a partition $\lambda$ of $ab$ of length at most $a$, append zeros to reach $a$ parts.

**Theorem (proposed).** For every fixed $r\ge1$ there exists a constant $B_r$ such that if $a>r$ and $\lambda_{a-r}\ge B_r$, then $\mathcal M$ is injective on the $\lambda$-isotypic component. In particular one may take $B_1=218$.

The [polynomial row threshold argument](../fixed-rank-polynomials/Proof.md), abbreviated RT, proves injectivity at gaps $g=b-a\ge3$. At gap two it gives the ordinary multiplicity comparison by a separate argument. Together the two drafts give a polynomial in $g$ sufficient for injectivity at **all** gaps at least two, for each fixed $r$. There is no bound uniform in $r$ here. The unrestricted ordinary conjecture remains open.

The main obstruction in transferring to two slots occurs when the last donor and receiver have equal degrees. We use equalities of this kind to force two disjoint infinitesimal shears to annihilate a derivative of a kernel vector. The resulting classification leaves the determinant character and a short list of possible types. Two additional tests eliminate the latter by a mixed coefficient and the former by an exact scalar ratio.

### Setup and proof structure

Use the [signed coefficient rule, equation (15)](../fixed-centers/Proof.md) throughout. The following is a reminder of both the statement and the signs. A rank-$r$ bracket on the old labels, denoted by $[I]$ on an ordered $r$-set $I$, acts as a determinant differential on the first $a-r$ letter coordinates of the remaining slots in increasing order. Give it the sign of listing $I$ first and its complement second. A bracket polynomial is a linear combination of products of these determinants, of order equal to the number of factors and with fixed separate label degrees. We use the same notation for the formal polynomial in $r$-dimensional columns and specify its differential action by $(\partial)$ when needed. A product is viable for $F$ when its differential is nonzero on $F$.

On the output take a bracket polynomial $P$ of rank $r+2$ and order $K$, so its signed complementary differentials have the same number of rows. For a chosen receiver set $R=\{u,v\}$ in one order, let $M_{uv}$ be the corresponding transfer without averaging. Evaluate $P$ at $z_1,z_2$ on the receivers and at
$$
                     v_j+t_{1j}z_1+t_{2j}z_2,\qquad t_{ij}^2=0
$$
on the other labels, with $v_j\in U=\mathbb C^r$, the old space. Use the color rows first. A mark is a factor $t_{ij}$. We call a receiver in a list a full hit. If the old mark sets are $\mathcal A=(A_1,A_2)$, their coefficient $P_{R,\mathcal A}$ is an old bracket polynomial of order $K$. Write $e_j$ for the separate degrees of $P$ and $m_j$ for the number of marks at $j$. Then
$$
 P(\partial) M_{uv}(F)
 =\epsilon(R)^K(-1)^{2K-e_u-e_v}
    \sum_{\mathcal A}
      \left(\prod_{j\notin R\cup A_1}E_{uj}\prod_{j\notin R\cup A_2}E_{vj}\right)
                           P_{R,\mathcal A}(\partial)F,                      \tag{1}
$$
where $\epsilon(R)$ lists the ordered receivers before their ordered complement. The old slot degree just before donations is $D+e_j-m_j$, with $D=b-K$. A donation from a strictly higher degree to a lower one is injective by factorial adjunction. For $F$ in the kernel the sum of (1) over unordered pairs is zero.

Sections 1–5 give an old bracket relation of bounded order on boundedly many labels. It is fixed at each rank and parity, independent of $F$ and of all sufficiently large $a$. The construction in these sections does not require the induction of RT. Section 6 supplies the changes to that induction, which give the statement for general fixed $r$. Section 7 gives a separate explicit conclusion for $r=1$ using Sections 1–5 and elementary tests. At the end we use the [initial-minor argument](../fixed-centers/Proof.md) to pass from a bound on viable products to injectivity. For a nonzero highest vector some product of order $\lambda_{a-r}$ is viable and any viable product of smaller order can be extended to that order, as recalled in [Repeated omissions, Section 2](../omission-chains/Proof.md).

## 1. A polynomial test for the unrestricted first step

Put $E=U\oplus\langle z_1,z_2\rangle$ and let $\xi,\eta$ be the two color covectors, zero on $U$. An old input of degree $e$ gives, on extracting its marks, a symmetric tensor in which $z_1,z_2$ occur at most once each. We will call these tensors clean. A full hit gives a pure power of a color. Scalar factors from polarization are nonzero for allowed patterns.

### 1.1. Recovering the two covectors up to order

Set $n=r+2$, $N=\binom{n+1}2$. Choose $N-2$ quadratic probes $A_j\in\operatorname{Sym}^2 E$. Define
$$
                W(B,C)=\det(A_1,\ldots,A_{N-2},B,C)
$$
in the quadratic space, with any fixed volume. At a spanning list of clean probes this is a nonzero scalar times
$$
              \xi^2(B)\eta^2(C)-\eta^2(B)\xi^2(C).
$$
Take auxiliary vectors $f_1,f_2$. The symmetric form
$$
       S(x,y)= W(x f_1,y f_2)-W(x f_2,y f_1)
$$
at these probes is a scalar times $\xi(x)\eta(y)+\eta(x)\xi(y)$. The scalar is nonzero for generic $f_i$.

### 1.2. The test and a second-order cancellation

Write $u,v$ for designated receivers, $t,y$ for repeated pairs of private singleton variables, $w$ for the common private label. Suppress covector arguments by writing
$$
 a=S(u,v),\quad b=S(t,y),\quad U=S(u,u),\quad V=S(v,v),\quad T=S(t,t),\quad Y=S(y,y).
$$
Define
$$
 \begin{aligned}
 P&=\left(S(u,t)S(v,y)-S(u,y)S(v,t)+ab\right)/2,\\
 D_{ij}&=\det S[(u,v,i),(u,v,j)],\\
 F_0&=aP^2-UVbP/4-aUVTY/16,\\
 F&=F_0+abD_{ty}/4+aYD_{tt}/8,\qquad
 Q=S(w,w)F/2.
 \end{aligned}
$$
Polarize $t,y$ to distinct singleton labels per occurrence.

At a rank-two $S=\alpha\otimes\beta+\beta\otimes\alpha$ set
$$
 A=\alpha(u)\beta(v),\quad B=\beta(u)\alpha(v),\quad
 c=\alpha(y)\beta(t),\quad d=\beta(y)\alpha(t).
$$
Then $a=A+B$, $b=c+d$, $UV=4AB$, $TY=4cd$ and $P=Ac+Bd$. Hence $F=F_0=A^3c^2+B^3d^2$, and after polarization the test is
$$
       \alpha(u)^3\beta(v)^3
       \beta(t_1)\beta(t_2)\alpha(y_1)\alpha(y_2)\alpha(w)\beta(w)
                 \ +\ (\alpha\leftrightarrow\beta).                       \tag{2}
$$
We use $a,b,U,V,F,Q$ only locally in this calculation.

Now take the derivative in $a$ treating the other symmetric entries as independent, then evaluate at rank two. The coefficient of $AB=\alpha(u)\beta(u)\alpha(v)\beta(v)$ in the derivatives of $F_0,abD_{ty}/4,aYD_{tt}/8$ is respectively
$$
          cd+b^2/2,\qquad -b^2/2,\qquad -cd.
$$
Indeed $\partial_a F_0=P^2+abP-UVb^2/8-UVTY/16$, and
$$
 \partial_a D_{ij}=-2a S(i,j)+S(u,i)S(v,j)+S(u,j)S(v,i).
$$
At rank two this last expression equals $-aS(i,j)$ plus terms proportional to $\alpha(u)\alpha(v)$ or $\beta(u)\beta(v)$. Only $-aS(i,j)$ contributes to $AB$ upon multiplication by $a$. Thus the total indicated coefficient is zero.

### 1.3. Excluding wrong receivers

At generic clean data the probe determinant $W$ is a decomposable wedge of two quadratic forms $R_1,R_2$ spanning $\xi^2,\eta^2$. Along arbitrary variations it remains decomposable, by taking an analytic annihilator frame for the independent probes. The radicals of the two clean forms both contain the old space. Consequently $S'$, with all probe and auxiliary entries allowed to vary, restricts to zero on the product of two old vectors. Each summand of $S$ there is a product of two scalar factors vanishing at the base point. Take $h_1,h_2$ to be $z_1,z_2$ and set
$$
  L=S(-,h)\, S(h,h)^{-1}\, S(h,-).
$$
The Schur complement identity yields $S-L=O(\epsilon^2)$ at the clean data. In fact the difference vanishes on the complementary pair and both its terms have zero first variation on the old space times itself.

The symmetric form $L$ has rank two near the clean point. It factors there as $\alpha\otimes\beta+\beta\otimes\alpha$ with locally analytic factors, initially proportional to $\xi,\eta$ in one order. Indeed on the two complementary directions this is a binary quadratic with distinct roots, and the other entries follow by the displayed rank-two factorization.

If $l>0$ designated receivers are missing, there are at most $l$ full hits in the probes. After polarization each such probe contributes one derivative in a pure power direction. A mixed first or second derivative can be recovered from directional derivatives by polarization. For a missing designated receiver the clean cubic input needs at least two perturbations in $Q(L)$ because of its three identical covectors. Thus one full hit elsewhere cannot create a missing receiver and two cannot create two. For $Q(S)-Q(L)$ through second order we need only one insertion of $S-L$ at the clean base point. With two missing receivers it must meet each, since otherwise one of the clean cubic inputs is tested entirely on the two-dimensional color covector space and vanishes. Thus it is inserted exactly at $a=S(u,v)$. Each of the remaining two covectors at each missing receiver must be a different color. The coefficient is exactly the mixed term of $\partial_a F$ just proved zero. This gives the required vanishing through second order. The argument applies before polarization and then to the polarized probes and auxiliaries by varying each clean input within its clean subspace.

For the correct pair choose $u=z_1,v=z_2$. Equation (2) forces $t_1,t_2$ to supply color two, $y_1,y_2$ color one and $w$ both, using all their degrees. All statements on probe derivatives hold identically in $f_1,f_2$, so later polarization of the auxiliary arguments does not change them.

There are six $W$ factors. Each transforms by $\det^{n+1}$, the determinant character of the quadratic space. Polarize the six copies of each quadratic probe separately into six slots and then use a vector square in each slot. Polarize the sixth powers of each of $f_1,f_2$ into three quadratic slots. The correct clean value is still nonzero after polarization since the coefficient of $\xi(f_1)^3\eta(f_1)^3\xi(f_2)^3\eta(f_2)^3$ in $(\xi(f_1)\eta(f_2)-\eta(f_1)\xi(f_2))^6$ is $-20$. The vector invariant theorem now gives an output bracket. Its order $K$, internal label count $m$ (excluding $u,v,t_1,t_2,y_1,y_2,w$) and internal donor count $h$ per color are
$$
 K=6(n+1),\qquad m=6(N-2)+6,\qquad h=m-K+6.                         \tag{3}
$$
At $r=1$ these are $K=24,m=30,h=12$. Use, for each probe list in rank one, the four basis tensors $x^2,xz_1,xz_2,z_1z_2$ where $x$ spans $U$. Each of the six quadratic auxiliary slots supplies $z_1z_2$. This gives exactly six old degrees two and twelve old degrees one among the internal labels.

In all ranks one internal mark pattern has a nonzero old coefficient $B$. Indeed one can take a spanning list of clean basis tensors in the probes and use the indicated auxiliary tensors. Each clean tensor is a linear combination of allowed mark inputs on vector powers. The nonzero evaluation therefore persists in at least one mark pattern.

## 2. Disjoint shears

Apply (1) to the test of Section 1. Sum after the internal donations, before the transfers from any other slots, calling the result $G_0$. For each receiver the internal count is
$$
                              h=m-K+6 .
$$
Indeed each color occurs three times on its receiver and three times on the five private labels. These private labels are free to vary among the $a-m$ external old labels. $G_0$ is independent of their choice because all their occurrences supply prescribed colors. Each external label has degree $D=b-K$ and $G_0$ is symmetric there, since every determinant differential uses all external slots and $K$ is even.

### 2.1. At equal degrees

Write $Z$ for the external old labels, $l=|Z|-5$, so $h+l=D-1$. Use $E_{u,A}=\prod_{j\in A}E_{uj}$. For all decompositions into a common set $A$ of size $l$, disjoint pairs $B_u,B_v$ and one unused position, (1) gives
$$
                   E_{u,A\cup B_u} E_{v,A\cup B_v} G_0=0 .
$$
We recall the commutator argument of [Fixed gaps, Section 8.2](../fixed-centers/Proof.md). For fixed $B'$ of size $l+2$ and two different $i,j$ outside it, form $A_0$ from $l$ positions of $B'$ and the remaining position outside $B'\cup\{i,j\}$. Then
$$
                    X=E_{u,A_0}E_{v,B'}G_0
$$
has equal degrees $D$ on $u,i,j$ and $E_{ui}X=E_{uj}X=0$. Factorial adjunction gives $E_{iu}X=0$, so $E_{ij}X=0$ by commutation. Move this last shear through the transfers and cancel $E_{u,A_0}$. The $l$ common donors of degree $D-1$ bring $u$ to $D-1$, and the private donor of degree $D$ brings it to $D$, so all those steps are strict.

This gives $E_{v,B'}E_{ij}G_0=0$. For disjoint pairs $(i,j),(k,l')$ take $B_0=Z\setminus\{i,j,k,l'\}$ and use $B'=B_0$ with either $k$ or $l'$ added. Apply the same equality and commutator argument at $v$ and cancel the $|B_0|=l+1$ strict donations to obtain
$$
                        E_{ij}E_{kl'}G_0=0.                                \tag{4}
$$

### 2.2. A fixed old coefficient

For each internal donor pair $(j,\rho)$ of the chosen pattern of $B$ give it a fresh old $r$-set $I_{j\rho}$, all disjoint outside the internal slots, and take the cofactor vector at $j$ of the old differential $[I_{j\rho}]$. Its dot product with $\partial_j$ gives that differential and its dot product with any other internal derivative is zero by repetition of a column. Substitute a general linear combination of these cofactor vectors at each receiver in (4) and extract the product of their parameters. This selects exactly the designated internal donations, hence exactly the chosen marks, as in RT Section 8. For the exterior shears in (4) use indices outside the fresh sets. Each cofactor then includes both endpoints of each shear in one alternating derivative list, so commutes with the shear.

Consequently the fixed nonzero old bracket polynomial
$$
                     \beta=B\prod_{j,\rho}[I_{j\rho}]
$$
satisfies $E_{ij}E_{kl'}\beta(\partial)F=0$ for all disjoint pairs off its support. We have used (4) first away from the internal and fresh labels. Symmetry extends the conclusion to all labels outside the actual support. The order is $K+2h$, still even. On the free labels $\beta(\partial)F$ is symmetric of degree $b-K-2h$. When $b$ is odd the classification below gives $\beta(\partial)F=0$ already. When $b$ is even we will enlarge this relation using two further projections.

At $r=1$, (3) gives $K=24$, $m=30$, $h=12$. The order of $\beta$ is $48$. Its profile consists of six twos and $36$ ones. Even with four fresh shear positions $a\ge58$ suffices. Rank-one bracket polynomials of given profile are scalar multiples of a single monomial.

## 3. Symmetric equal-weight vectors killed by disjoint shears

We use independent local notation in this section. Let $m\ge4$, $V=\mathbb C^m$, and let $H$ lie in a finite-dimensional rational representation of $\mathrm{GL}_m$. Assume $H$ has weight $(D,\ldots,D)$ and is invariant under permutation matrices. Suppose
$$
              E_{ij}E_{kl}H=0\qquad (i,j,k,l\text{ all distinct}).
$$
Here $E_{ij}$ are the elementary Lie algebra matrices. Then $H=0$ for odd $D$. For even $D$, twist by $\det^{-D}$. The only possible irreducible components of the twisted vector are trivial or of highest weight
$$
                 (p,0,\ldots,0,-p),\qquad p\ge2.
$$
In the harmonic quotient model of bidegree $(p,p)$ on $V\oplus V^\vee$, each such component is a scalar multiple of $\sum_i(x_i y_i)^p$ modulo $\sum_i x_i y_i$. Conversely each listed vector satisfies the conditions. In a polynomial representation $p\le D$.

The same proof holds if the original permutation character is $\operatorname{sgn}^k$, with parity tested on $D+k$.

### 3.1. Reduction to a single positive or negative part

Twist first to zero weight. For every pair $i,j$, the vector $E_{ij}H$ is fixed under the whole general linear group on the remaining labels by disjoint vanishing and zero weights there. For odd permutation character after twisting, a transposition of those remaining labels negates this vector, so it is zero. The original twisted vector would therefore be fixed by the whole general linear group and negated by a transposition, so zero.

For even character work in a single irreducible representation of highest weight $\lambda$ containing a nonzero component, still called $H$. Suppose $\lambda$ is nonzero. Let $A$ be the initial indices of its positive parts, $B$ the remaining indices and $p=\sum_{i\in A}\lambda_i$. The largest total weight on $A$ is $p$.

Some product of $p$ cross-block operators $E_{ij}$, $i\in A$, $j\in B$, applied to $H$ is nonzero. Indeed the orbit of $H$ spans the irreducible representation and has nonzero projection onto the top $A$-weight space at some point of the dense open lower-block-times-upper-unipotent cell. The lower block triangular factor cannot increase $A$-weight. The upper cross-block subgroup consists of exponentials of the commuting $E_{ij}$ in question. The terms of $A$-weight $p$ in its expansion have exactly $p$ factors.

A nonzero such product is supported on a star. A pair of disjoint edges would commute to the right and kill $H$. A bipartite family with every pair of edges intersecting has a common vertex. Thus the resulting weight has a coordinate $p$ or $-p$. All coordinates lie between $\lambda_m$ and $\lambda_1$ by highest-weight theory. As the total of the positive parts is $p$ and the negative parts sum to $-p$, one of those two sides must consist of a single part.

We may assume a single positive part. Otherwise use the contragredient automorphism $g\mapsto(g^{-1})^{\mathsf t}$ of the group, which interchanges the roles via $E_{ij}\mapsto-E_{ji}$ while preserving all hypotheses. Write the highest weight as
$$
                     (p,-\mu_{m-1},\ldots,-\mu_1)
$$
for a partition $\mu$ of $p$ padded with zeros.

### 3.2. The quadratic Casimir forces a single row

Set
$$
        T_\alpha=\prod_{j=2}^m E_{1j}^{\alpha_j} H,\qquad
                         |\alpha|=p.
$$
At least one such vector is nonzero by the preceding argument applied to $A=\{1\}$. The top first-coordinate space has ordinary $\mathrm{GL}_{m-1}$ type $S_\mu(V')^\vee$ for $V'=\langle e_2,\dots,e_m\rangle$, because lowering from the highest vector while retaining this coordinate only uses the lower roots on $V'$. If $\mu$ is not a row, every nonzero $T_\alpha$ has support in at least two source indices since $\mu_1<p$.

If $k,l>1$ are distinct and some $\alpha_j>0$ with $j\notin\{k,l\}$, then
$$
                 E_{kl}T_\alpha=-\alpha_k T_{\alpha-e_k+e_l}.
$$
Indeed the term with $E_{kl}$ moved all the way to the right vanishes by the disjoint pair $E_{1j}, E_{kl}$, and the commutator is $[E_{kl},E_{1j}]=-\delta_{jk}E_{1l}$. A coefficient zero means the entire term is zero.

Suppose $p\ge3$ and $\mu$ is not a row. We obtain a nonzero $T_\alpha$ with at least three source indices. If a nonzero one has precisely two, choose repeated $k$ and an unused $l>1$. Its $k$ weight $-\alpha_k$ is strictly less than its $l$ weight zero, so $E_{kl}$ is injective there by the elementary $\mathfrak{sl}_2$ string. The preceding identity gives the desired three indices.

For this vector and **every** pair $k,l>1$, $k\ne l$, some outside index persists in the formula and its reverse. Hence
$$
             E_{lk}E_{kl} T_\alpha=\alpha_k(\alpha_l+1)T_\alpha.
$$
As $E_{kk}T_\alpha=-\alpha_k T_\alpha$, the quadratic Casimir $\sum_{k,l>1}E_{lk}E_{kl}$ acts by $p^2+(m-2)p$. In dimension $n=m-1$ its scalar on the dual Schur module of highest partition $\mu$ is
$$
                        \sum_{i=1}^n \mu_i(\mu_i+n+1-2i).
$$
This follows by acting on a highest vector and commuting each positive root past its negative, with the same expression on the dual by reversing and negating the highest weight. It is strictly smaller than $p^2+(n-1)p$ for a nonrow, since $\sum\mu_i^2<p^2$ and $n+1-2i\le n-1$. Contradiction.

If $p=2$ the remaining nonrow is $\mu=(1,1)$. Then $E_{1j}E_{1k}H$ with $j\ne k$ is fixed by the transposition of $j,k$ by symmetry and commutativity. Its possible weight line in $\bigwedge^2(V')^\vee$ is negated by that transposition. This also contradicts the required nonzero product. We have proved the highest-weight assertion.

### 3.3. Identifying the vector

Realize this irreducible representation as the bidegree $(p,p)$ part of
$$
                    \operatorname{Sym}(V\oplus V^\vee)
                           \big/\left(\sum_i x_i y_i\right),
$$
where $x_i$ are basis variables of $V$ and $y_i$ the dual variables. For example $x_1^p y_m^p$ is a nonzero highest vector. The quotient dimension
$\binom{p+m-1}{m-1}^2-\binom{p+m-2}{m-1}^2$ equals the Weyl dimension of the indicated irreducible, proving the realization.

Zero-weight vectors are polynomials $P(z_1,\ldots,z_m)$ of degree $p$ on $\sum z_i=0$, with $z_i=x_i y_i$. They have precisely this relation since arbitrary points there occur by taking the $x_i=1$. The action gives
$$
                E_{ij}P=x_i y_j(\partial_j-\partial_i)P.
$$
Thus disjoint double vanishing is equivalent to
$$
               (\partial_j-\partial_i)(\partial_l-\partial_k)P=0
$$
on the hyperplane for distinct indices, since the quotient is a domain. Use coordinates $z_1,\ldots,z_{m-1}$ with $z_m=-\sum_{i<m} z_i$. Taking one index $m$ shows that all mixed second derivatives in these $m-1$ coordinates agree, say with a polynomial $h$. For any two distinct indices $i,j<m$ take a third $k<m$ to see $\partial_i h=\partial_j h$ by equality of third derivatives. Hence $h$ depends only on $\sum_{i<m} z_i$.

Subtract a scalar multiple of $z_m^p$ to make all mixed derivatives zero. For $p\ge2$ the remaining vector is a sum of pure $p$th powers. Symmetrization gives a multiple of the power sum on all $m$ indices. This power sum is nonzero for even $p\ge2$ by evaluating at $(1,-1,0,\ldots)$, and for odd $p\ge3$ by evaluating at $(1,1,-2,0,\ldots)$. For $p=1$ the symmetric vector is zero on the hyperplane. Conversely the disjoint derivatives of each power sum vanish, proving the classification.

## 4. A reduction in even width

Suppose $b$ is even. We will use a rank-$(r+2)$ bracket $Q$ of even order $k$ on exactly $k$ labels and its coefficient $C$ when all these labels supply both marks. Call this a passive block if $C\ne0$ as a formal old polynomial. We first construct a single block giving the disjoint-shear condition of Section 2.2 for $C(\partial)F$ off these labels. It is enough that $C$ be a bracket multiple of $\beta$ since the extra differentials use both endpoints of each remaining shear in every determinant.

Here is a construction in all ranks. Take $t\ge r+2$ greater than the number of labels of $\beta$ and equal to a prime minus one. On $t$ labels use a rank-$(r+2)$ block of even order $t$ of degrees $r+2$ with nonzero all-marked coefficient. Such a block exists by evaluating copies of $z_1z_2x_1\cdots x_r$ in [the determinant construction, Section 3.1](../linear-penultimate/Proof.md), with $x_1,\ldots,x_r$ a basis of $U$.

Let $w$ be the even order of $\beta$ and take its labels among these $t$ positions. Fix a bracket expansion of $\beta$. Prepend two new labels to each determinant in each monomial, using the same pair in two successive determinants and fresh pairs for different pairs of determinants. Use $w$ new labels in total and multiply this expression by the first block. In the all-marked coefficient the new labels each occur twice and must supply both colors. Thus the old labels in the appended determinants supply only old letters. Each new pair gives the nonzero coefficient of a squared rank-two determinant and the first block uses both marks on each of its own labels. This gives $C$ as required, of order $k=t+w$.

More generally we need the shear condition only on products. Allow a collection of disjoint blocks $Q_i$ of the same even order $k$ on $k$ labels each. Their nonzero all-marked coefficients are $C_i$. Write $C_A=\prod_{i\in A} C_i$. Require that after deleting **any two** blocks the remaining $C_A$ is a bracket multiple of $\beta$ up to relabeling. This property then holds also after fewer deletions. At every rank one may use three disjoint copies of the preceding block.

In rank one take $k=4$, five blocks with old exponent list $(2,2,0,0)$ and ten with $(1,1,1,1)$. Each has nonzero all-marked coefficient by the same construction with prime five, prescribing the indicated old row in addition to the two color rows. Deleting any two blocks leaves at least six twos and at least $50-8=42$ positive positions. Thus even after the deletions the old rank-one monomial contains $\beta$, since the $36$ remaining required units may come from any other positive positions.

### 4.1. Exact rectangular factor

For an even $D$ and $m=D-2$, use $M_D^\Sigma$ for the unnormalized sum over unordered receiver pairs in $D$ slots, old degree $D$. Consider a passive output block $Q'$ of even order $k$ on exactly $k$ labels $A$. Put $p=D-k\ge2$ and let $O$ be the complementary $p$ labels. Coefficients may be differential operators in spectator labels, as long as the block is a sum of products differentiating each label of $O$ once in every determinant. In particular the differential transforms by $\det^{-k}$ under $\mathrm{GL}(O)$.

When the old input $H$ has character $\det^D$ on its $m$ free labels, one has the exact identity
$$
 Q'(\partial)M_D^\Sigma(H)
    =\frac Dp\,Q'(\partial) \sum_{\{\rho,\sigma\}\subset O} M_{\rho,\sigma}(H).
$$
Here $Q'$ may also involve spectator derivatives commuting with the free transfer. To prove the identity realize the entire transfer first in the free slot representation, using an embedding of $\det^D$ into $\mathrm{GL}_D$ with the two additional slots empty. The component is $S_{(D^{D-2})}$, even if arbitrary letter-space coefficients are allowed. Its complementary twist is the binary rectangular representation $S_{(D,D)}$. A receiver pair $i,j$ corresponds to
$$
                  \prod_{l\ne i,j} E_{li}E_{lj}\,[i,j]^D
$$
in this model, since dualization exchanges each root with minus its transpose and all sign factors cancel. The expression is ordered independently because $D$ is even.

A binary $\mathrm{GL}(O)$-type $\nu$ has size $2p$ and at most two rows. After undoing the complement twist and applying $Q'$ its smallest weight coordinate in the highest weight is $D-\nu_1-k$. A polynomial output is possible only if $\nu_1\le p$, forcing $\nu=(p,p)$. In this sector the binary letters on $O$ are invariant under $\mathrm{SL}_2$, and so are the complementary letters on $A$. By symmetry on each group the surviving projections of both sums are multiples of the unique symmetric binary multilinear invariant on $k$ quadratics times that on $p$ quadratics. This uniqueness follows for example by diagonalization of binary quadratics and normalization at $xy$.

Write $J_q$ for this invariant with $J_q((xy)^{\otimes q})=1$. Pair with $J_k\otimes J_p$. The transfer in the binary model inserts $uv$ at every nonreceiver and $u^2,v^2$ at the receivers in this pairing, up to the same nonzero scalar for every pair. Indeed transpose the roots on the factorial inner product, or polarize the binary determinant power one slot at a time. The remaining pairing with $[u,v]^D$ is a common nonzero scalar. A mixed pair gives zero by the diagonal weights in each group. A pair inside a group of size $q$ gives the scalar
$$
              J_q(x^2,y^2,(xy)^{\otimes(q-2)})=-2/(q-1)
$$
by differentiating the invariant in $x\partial_y$ at $(y^2,xy,\dots,xy)$. Thus the ratio on the only surviving component is $(k+p)/p$, proving the formula. The same computation without a block proves injectivity of $M_D^\Sigma$ on the determinant sector.

### 4.2. Removing untouched blocks

Fix a nonempty collection indexed by $A$, let $p=b-k|A|$, and take $p$ even and at least ten. Suppose all old derivatives $H_A=C_A(\partial)F$ and $H_{A\setminus\{i\}}$ have the disjoint-shear property on the corresponding free labels. Denote by $O$ the $p$ exterior output labels.

A block cannot contain exactly one receiver, since the other color would have to occur $k$ times in fewer than $k$ old positions. With neither receiver in a block, the coefficient is exactly $C_i$ and all its positions make no further donations. The sign in (1) for its removal is $+1$ since $k$ is even and the two receiver degrees there are zero. Its $k$ positions become spectators. In every other differential they appear in a single alternating list, with no transfer to the remaining receivers. Moving that spectator list to the end of each determinant by reordering the global labels introduces no sign in the product, again by even order. Thus the joint output identity is
$$
              0=M_p^\Sigma(H_A)+\sum_{i\in A}T_i ,
$$
where $T_i$ is the sum in which both receivers lie in $Q_i$. Equivalently take $M_{p+k}^\Sigma(H_{A\setminus\{i\}})$, retain just the receiver pairs within the $k$ labels of $Q_i$, then apply $Q_i(\partial)$. This follows also by applying (1) to all untouched blocks first and differentiating afterwards with the remaining block. Additional letters and spectator coefficients are arbitrary throughout.

## 5. Eliminating all nontrivial single defects

Take $A$ to consist of all blocks except one. Write $H=H_A$. The hypotheses of Section 4.2 hold since we remove at most two blocks. By Section 3, a symmetric vector $H$ annihilated by all disjoint double shears decomposes into a determinant component and single defects of orders $2\le t\le p$. The latter have slot highest weight
$$
                  (p+t,p^{p-4},p-t)
$$
on $p-2$ labels. After removing the determinant twist their symmetric vector in each copy is a scalar multiple of
$$
                   \sum_j x_j^t y_j^t
               \pmod{\sum_j x_j y_j},
$$
with $x$ positive slot variables and $y$ negative. The same statements hold for each $H_{A\setminus\{i\}}$ with $p$ replaced by $p+k$.

### 5.1. A quotient in which every accidental term is pure

Fix $t\ge2$ with a nonzero constituent of $H$, and project onto the corresponding slot type on $O$, extending its highest weight by two final zeros. This is legitimate before averaging because the polynomials independent of the final two labels are precisely the simultaneous zero weight in those labels. By Schur functor restriction each copy with that zero weight has the same highest weight on the old labels, dropping only trailing zeros. Project further onto a multiplicity coordinate where the chosen component is nonzero.

Remove $\det^p$ and use the rational model with one positive variable $x_j$ per label and three negative variables $z_j$ per label, modulo the three entries of
$$
                           \sum_{j\in O} x_j z_j =0 .
$$
Put $[uv]$ for the first two rows of the negative columns $z_u,z_v$ and $[uvi]$ for the three-row determinant. A source with designated empty positions $u,v$ is represented by
$$
              \sum_{i\ne u,v} x_i^t [uv]^{p-t}[uvi]^t .
$$
Indeed the map on the old quotient replaces $y_i$ with $[uvi]$ and multiplies by $[uv]^{p-t}$. This respects the trace relation. It sends the highest monomial $x_1^t y_{p-2}^t$ to a nonzero highest vector for all $p$ labels ordered with $u,v$ last. Nonvanishing follows by putting $z_1=0$, $x_1=1$ and using three distinct basis vectors at the determinant positions. Thus it identifies the required representation and fixes the relative normalization by slot permutations. The even determinant twist introduces no permutation signs.

The root for a donation $j\to u$ now acts by
$$
               x_u\partial_{x_j}-z_j\cdot \partial_{z_u}.
$$
In this model call a polynomial **pure** if it is congruent modulo the three relations to a sum of multiples of $x_i^t$ with coefficients depending only on the $z$ variables.

All $T_i$ project to pure polynomials. To see this use the same model before applying $Q_i$, on $p+k$ slots with determinant twist $p+k$ and arbitrary defect order $h$, including $h=0$. The positive variables in any one summand begin at only one old label. The only other labels where they can occur after transfer are the two receivers, which are outside $O$. Thus on $O$ every such term has all its positive indices equal, or no positive indices.

Each determinant in $Q_i(\partial)$ differentiates all labels of $O$ in one alternating list. Under $\mathrm{GL}(O)$ this operation shifts by $\det^{-k}$ in total. Consequently after removing the two determinant twists the composite to our chosen projection is a $\mathrm{GL}(O)$ intertwiner. In taking restrictions all indices outside $O$ are mere coefficient indices. By complete reducibility the linear map on the quotient model can be extended to the ambient space and lifted to ordinary tensor powers before taking the final quotient. The mixed tensor invariant theorem for $\mathrm{GL}(O)$ expresses it as a linear combination of permutations and pairings of positive with negative indices. This also follows by moving dual indices across the intertwiner, then applying Schur–Weyl duality to the resulting endomorphism of an ordinary tensor power. Any positive output index not inherited from an input positive index is paired with a negative output index. In the final polynomial that inserts one entry of $\sum x_j z_j$, hence vanishes. All surviving positives are therefore inherited from the same one index. This proves purity, without any assumption comparing $t$ and $h$.

It suffices to show the main transfer of each defect of order $t\ge2$ is not pure. We will evaluate on $\sum x_j z_j=0$ and vary $x$ in the span of two vectors with disjoint supports satisfying this relation separately. Purity would make all mixed coefficients in the two parameters zero.

### 5.2. Transfer bookkeeping

Use the coefficient of $s^t$ in
$$
                     B_i(z_u,z_v)^p,\qquad
             B_i(z,z')=[z,z']+s[z,z',z_i]
$$
for $[uv]^{p-t}[uvi]^t$, omitting the common factor $\binom pt^{-1}$. The negative transfers differentiate only the two displayed arguments of $B_i$, since $i$ is an old label distinct from $u,v$. In each specialization below $B_i(z,z')$ is an ordinary binary determinant on two projected vectors, written $w,w'$, up to an indicated scalar. Regard the $w_j$ also as linear forms in dummy variables. Use $\mathcal T_p(F,G)$ for the pairing
$$
        (p!)^{-2}\, F(\partial_U)G(\partial_V)[U,V]^p
$$
of binary forms of degree $p$. Linear forms are identified with direction vectors by their two coefficients.

Write $P=\prod_{j\notin\{i,u,v\}}w_j$. When two positive derivatives are used the term, before extraction in $s$, is
$$
  t(t-1)x_i^{t-2} x_u x_v\,
        \frac{(p!)^2}{(3!)^2}
              \mathcal T_p(w_u^3P,w_v^3P).
$$
When just the positive derivative into $u$ is used it is
$$
 -t x_i^{t-1} x_u\,
        \frac{(p!)^2}{3!\,2!}
             \mathcal T_p(w_u^3P,w_v^2w_iP).
$$
There is also its partner with $u,v$ interchanged. With no positive derivative only a pure term occurs. These formulas follow by the product rule, since only the two transfers out of $i$ can act on $x_i^t$. The negative derivatives in each receiving variable leave degree three if the positive derivative is used there and two otherwise. Evaluation at its assigned vector accounts for the remaining factorial. The total number of negative signs has the parity of the number of positive derivatives.

### 5.3. All orders at least three

Let $p=2n$. Put $n$ columns in a first group with
$$
 z_j=a_j e_1+b_j e_3,\qquad
 z_1=e_3,\quad z_2=e_1,\quad z_3=e_1+e_3,\quad z_j=e_1\ (4\le j\le n).
$$
Use $e_2$ on the other $n$ columns. Set $(x_1,x_2,x_3)=A(1,1,-1)$ and $(x_4,x_5)=B(1,-1)$, all others zero. The trace conditions hold. Consider $A^{t-2}B^2$.

If $i$ is in the first group, the projected directions in this group are multiples $d_j e_1$ with
$$
                   d_j=a_j+s(b_i a_j-a_i b_j),
$$
and the second group stays at $e_2$. With two positive derivatives and $i,u,v$ in the first group, the pairing gives a common nonzero constant times
$$
                     \prod_{\substack{j\le n\\j\ne i}} d_j^2\ d_u d_v.
$$
Indeed both binary forms have bidegree $(n,n)$ in the axis directions, with pairing nonzero. The constant includes $t(t-1)$ and the factorials. With just one positive derivative into $u$ in that group the corresponding product is
$$
                     \prod_{\substack{j\le n\\j\ne i}} d_j^2\ d_i d_u
$$
up to a constant depending only on the group of $v$. In these two formulas the $x$ weights are still to be included.

For $i=1,2,3$ the selected coefficient requires both positive derivatives and receiver pair $\{4,5\}$. Up to a common nonzero factor (including the minus sign from their two weights), their contributions are the coefficient of $s^t$ in
$$
            (1+s)^p,\qquad s^2(1-s)^2,\qquad
                  (-1)^{t-2}s^2(1+s)^{p-2},
$$
respectively. The sum is strictly positive. For odd $t$ use $\binom pt>\binom{p-2}{t-2}$, with room for the extra $-2$ when $t=3$. Even $t$ gives only nonnegative terms and at least one positive term.

For $t>4$ no other $i$ contributes. For $t=3$ and $i\in\{4,5\}$ the two-positive terms require one receiver in $\{1,2,3\}$ and one in $\{4,5\}\setminus\{i\}$. Summation over the former gives zero by $d_1+d_2-d_3=0$. With one positive derivative it must go to a receiver $u\in\{1,2,3\}$. The number of choices of the remaining receiver in either group is independent of $u$, so the same cancellation applies. For $t=4$ and $i\in\{4,5\}$ the two positive derivatives must both go to $\{1,2,3\}$. Summing over distinct unordered pairs gives
$$
       \sum_{u<v\le3} (x_u/A)(x_v/A)d_u d_v
               =-\tfrac12(d_1^2+d_2^2+d_3^2)=-(1-s+s^2).
$$
After accounting for the same common minus sign as above, the contribution at each $i$ is $[s^4]s^2(1-s)^2(1-s+s^2)=4>0$. Thus in all cases the mixed coefficient is nonzero.

### 5.4. Order two

Choose one label $0$ with $z_0=e_3$, $x_0=0$. All other $z_j$ are binary vectors, denoted also by their corresponding linear forms $w_j$. On two disjoint triples $S,T$ use $(X,Y,X+Y)$, with $x$-weights $A(1,1,-1)$ and $B(1,1,-1)$ respectively. Use $n-4$ further $X$ and $n-3$ further $Y$ columns, with weight zero. There are $p-1$ binary columns. Put $F_*=\prod_{j\ne0}w_j$. Write $\epsilon_j$ for the signs in the two triples. Seek the coefficient of $AB$.

If $i=0$, the binary determinant is scaled by $(1+s)$ and coefficient extraction in $s$ gives $\binom p2$. If $i\ne0$, the binary projection leaves all binary columns unchanged and sends $z_0$ to $-s w_i$. In every term at issue $z_0$ occurs twice, so extraction just replaces $z_0$ by $w_i$.

With two positive derivatives and receivers $u\in S,\ v\in T$ the pairing is therefore, independently of $i\ne u,v$ apart from the stated scalar at $0$,
$$
               A_{uv}=\mathcal T_p
                      (F_* w_u^2/w_v,\ F_* w_v^2/w_u).
$$
Summing in $i$ gives the factor $\binom p2+p-3$. All quotients in these formulas are cancellations of indicated linear factors.

For one positive derivative into $u\in S$, necessarily $i\in T$. With other receiver $v\ne0$ the pairing is
$$
              \mathcal T_p(F_*w_u^2/w_v,\ F_*w_v w_i/w_u).
$$
For fixed $u,v$ summing with $\epsilon_i$ over $i\in T$ other than $v$ gives $-\epsilon_v A_{uv}$ if $v\in T$, and zero otherwise, since $\sum_{i\in T}\epsilon_i w_i=0$. With $v=0$ the pairing is exactly $A_{ui}$, canceling all these contributions upon summation. The same argument applies to a positive derivative into $T$.

Finally the remaining signed sum of $A_{uv}$ is nonzero. In two dummy pairs $U,V$ one has
$$
     \sum_{j\in S}\epsilon_j\frac{w_j(U)^2}{w_j(V)}
             =\frac{[U,V]^2}{\prod_{j\in S} w_j(V)}
$$
by bringing the three terms to a common denominator. The other triple has the same identity. Hence the polynomial to which the transvectant functional is applied in the signed sum is
$$
           [U,V]^4 G(U)G(V),\qquad
            G=X^{n-3}Y^{n-2}(X+Y).
$$
By factorial adjunction the four determinant factors may be removed at the cost of a nonzero scalar, since $\det(\partial)[U,V]^j=j(j+1)[U,V]^{j-1}$. The self-pairing $\mathcal T_{p-4}(G,G)$ is nonzero. The middle monomial pairs with itself, and the other monomial has no complementary partner. This proves nonpurity for order two as well.

### 5.5. Conclusion

The mixed coefficients contradict purity of the sum of accidental terms in every projected defect component. Thus $H_A$ has determinant character on all its free labels, with the zero vector permitted, for every choice of one deleted block.

Now take the full collection $J$ of $m$ blocks, putting $p=b-mk$. For each $i\in J$ the joint sum over all pairs avoiding every block except possibly $Q_i$ equals
$$
   Q_i(\partial) M_{p+k}^{\Sigma}(H_{J\setminus\{i\}})
            =\frac{p+k}{p}\,M_p^{\Sigma}(H_J)
$$
by the rectangular calculation in Section 4.1. The determinant character persists on restricting to the remaining exterior old labels and applying the last differential with twist $\det^{-k}$. The $m$ partial sums cover every nonzero term exactly once except the fully exterior terms which are counted $m$ times. Therefore (1) gives
$$
    0=\left(m\frac{p+k}{p}-(m-1)\right)M_p^{\Sigma}(H_J)
      =\frac bp M_p^{\Sigma}(H_J).
$$
Injectivity on the determinant sector gives $C_J(\partial)F=0$. This is the desired bounded nonzero relation.

It is enough that $b-mk\ge10$ and that Section 2 has enough labels. At rank one, $m=15$, $k=4$ and $b\ge70$ suffice. Thus at either parity, for $b\ge70$ the profile
$$
                    (2^{10},1^{40})                                      \tag{5}
$$
cannot be viable. In the even case this is the product of the fifteen coefficients. In the odd case it already contains the forbidden profile of Section 2.2.

## 6. Applying the relation at fixed rank

We specify the modifications to RT Sections 1–11. We use only fixed ranks here. Thus the fixed-dimensional proof at the end of RT Section 3 gives the required enlargement of the auxiliary tests. The estimates as $g$ grows are unnecessary. The rank of the old space in an individual step is denoted by $d\ge1$, allowing the quotient by a nonempty core. The new colors are always $z_1,z_2$.

### 6.1. Initial reduction for disjoint omissions

In RT Section 1 let $I$ be the permutation-stable ideal of column polynomials generated by the old bracket relations for $F$. At the unrestricted initial space $\mathscr X$ of lists, the generic tensor spans are full. Sections 1–5 supply a single nonzero bracket polynomial in $I$, of bounded support and degrees and fixed independently of $a,F$ in each parity for large $a$. It cuts a fixed smaller stable closed set. Indeed identify its tensor arguments into the lists of their respective degrees with arbitrary linear substitutions. Some such evaluation is nonzero on full lists, by polarization. Take that evaluation as $v$ in RT Section 9. The same argument there, using just this relation and all its substitutions as the first family of equations, gives
$$
                   P(Y')^{\# q'}\Delta^{\# q'}\subset I
$$
for a fixed $q'$ and the proper stable subset $Y'$ on which all substitutions of $v$ vanish. Here $\#$ means disjoint labels, $\Delta$ a single old bracket and $P(Y')$ the ideal of tests vanishing on the list spans. In particular the radical and symmetrization steps of RT apply with boundedly many prescribed labels.

At every subsequent full-span component the homogeneous ideal $J$ in the dual of one old column in RT Section 2 is nonzero. Otherwise the generic lists would be full in every degree and their test ideal zero, forcing the entire space $\mathscr X$ by recovery. We give the changes for these proper components first.

### 6.2. Recovering lines when $J\ne0$

Retain the component comparisons, spectral recovery and splitting tests of RT Section 5. Use $D_*$ for the fixed cutoff on old generator degrees in this discussion. At a clean tuple the enlarged ideal is generated by $J$ and the two color squares. Any two selected splitting lines can be swapped to the two physical lines, preserving the enlarged spaces. In the chart of each selected covector $\ell_i$ there are $d+1$ directions. For $j\ne i$ the cubic equations
$$
                     \partial_{\ell_i}^2\partial_{\ell_j}S=0
$$
detect $d$ directions. Indeed after the swap take $S=z_i z_j v$ with $v$ in the old space. Varying $\ell_j$ contributes zero. Use $d$ generic linear combinations. There remains the direction of motion toward $\ell_j$.

Let $L$ be the common space of directions preserving the enlarged ideal under differentiation as in RT Section 5. It lies in the old space by the two squares and has dimension less than $d$ by differentiating a nonzero generator of $J$ of smallest degree. For each $\ell_i$ solve for a primal direction $h_i$ by the splitting test there. The solutions are a translate of $L$, and at a physical line the corresponding color axis after normalization is a solution. Each selected covector annihilates $L$ by the square test.

Choose $\eta_i$ annihilating $L+\langle h_i\rangle$ and outside the plane of the two selected covectors. The annihilator has dimension at least two and its intersection with that plane has dimension one. Use a generic vector in the solution space on a rational chart. Complete the cubic system for $i$ by one equation
$$
                    \partial_{\ell_i}^2\partial_{\eta_i}S=0.
$$
For $S=z_i z_j v$ after the swap, take $v$ in the common kernel of the selected pair with $\eta_i(v)\ne0$. This detects the missing direction. The change of $\eta_i$ contributes zero to the derivative because the repeated contraction already vanishes. Thus generic choices give an invertible system. Use the same interpolation, one Newton step, frame and denominator clearings as RT Sections 5.1–5.2.

A perturbation by a pure physical color power has zero first-order effect on the recovered lines. Indeed at most one selected covector is nonzero on that color. When $\ell_i$ is nonzero on it, the line is physical and $\eta_i$ kills that color by construction. Thus all the equations have zero first variation at the original pair under such perturbations of the inputs. On the physical pair, arbitrary perturbations squarefree in the two colors also leave the equations stationary to first order.

Use the principal output in RT Section 6 with **quadratic** designated receivers and three private slots, one missing each color and one marked by both. The $V_j$ positions, completed old bracket and scalar projection are unchanged. In the cost argument of that section a missing receiver needs one moving line or one old exception because its quadratic is squarefree on the selected line. Either costs one unit, since a full hit in a probe has weight one half and a first derivative in that direction is zero. A full hit in a $V_j$ needs at least one moving line for the two distinct contractions, likewise of cost one. Hence with $l>0$ missing receivers, $e$ full hits in $V$ and an old test of cost $m$, nonvanishing at old cost at most $m$ would require
$$
                      m+l/2\ge m-e+e+l ,
$$
which is impossible. At the designated receivers the only surviving tuple is the physical one in order by the same argument as RT, since the physical lines are stationary through first order for all old probe perturbations. Thus the prescription and higher-cost error conclusions of RT Section 6 hold unchanged.

Each color occurs four times on the receivers and private slots together. In RT Section 8 write $D=b-K$ for total order $K$. The internal donor formula is now $h=|S_0|-(K-K'_H)+4$ in its notation. The common donations end at $D-1$ per receiver, the one private donation at $D$. All are strict, including when the centers are common donors. The untouched auxiliary factors, ideal product arguments and cofactor extraction apply verbatim, using the same upper bounds for reserves. This finishes the disjoint case by the descending induction of RT.

### 6.3. Nonempty cores and repetitions

With a nonempty core $C$ of $c<r$ labels use RT Section 10 in old rank $d=r-c$, with the same simultaneous induction on spectator weight and cost. The initial unrestricted stage here still needs a principal output. In this stage use the cubic receivers of RT, two private slots per color and one marked by both. The first $d$ cubic equations per line of Section 6.2 still apply. Complete them instead by one quadratic equation
$$
                          \partial_{\ell_i}^2 Q=0
$$
using a generic combination of quadratic probes with nonzero $z_i z_j$ coefficient after the swap. It detects the remaining direction. At a pure hit the initial first-order response is confined to the plane of the selected lines by the cubic equations. At the physical pair the response to every physical-squarefree perturbation is still zero to first order.

Again give a full hit on a probe weight one half. On a clean $V_j$, a first-order change of the lines within this plane produces no exceptional old input. Indeed a repeated selected contraction vanishes and the remaining terms only rescale the original clean contraction. A change of transversal alone does not move the old input, since the quotient identification is fixed on the initial kernel. Hence making a clean $V_j$ exceptional costs at least one. A missing designated receiver needs two moving factors in its cubic or its own old exception, of cost at least one. A full hit on $V_j$ still requires some moving factor, of cost at least one half. At most $l-e$ full hits can occur in the probes. The necessary inequality for a wrong receiver pattern would be
$$
                    m+(l-e)/2\ge m-e+e/2+l ,
$$
again impossible for $l>0$. The proof at the designated set is unchanged.

The procedures forcing the core and resolving the spectators in RT Sections 10.3–10.4 depend only on the mark counts, intact blocks and costs above. For the cubic receiver schedule reserve one center for the end. Its omission degree is at least two by the prepended rows, enlarging the number of auxiliary blocks if needed. The common donors except that center reach $D-2$ on each receiver. Two private donors per receiver then reach $D$, and the reserved center reaches $D+1$. All steps are strict. Thus the simultaneous induction works here too, using Section 6.2 at every subsequent proper stage.

Finally for $c=r$ replace the rank-$g$ staircase of RT Section 11 by
$$
                     [u,v][u,t_1][u,t_2][v,y_1][v,y_2]
$$
and use $[A,B]^2$ on separate pairs for its passive blocks. Prepend the common core as there. In the recurrence in that section use $M=2$, $B=5$ for the passive and active orders, respectively. The full-center and center-mark arguments are unchanged. Once the centers are old and unmarked, the two degree-three labels must be receivers because only two distinct colors remain in the projected bracket. The four private marks are forced and the passive coefficients are nonzero. For $h$ spectator donors per color there are $D-1-h$ other common donors including the centers. Reserve one center and apply the strict schedule just proved. The same spectator cofactors give the repetition bound.

Consequently viable orders are bounded by a constant at every fixed rank by the final counting argument of RT. The excluded small $a$ have bounded total order by $k(a-r)\le ab$. The initial-minor argument now proves the fixed-rank assertion.

## 7. An explicit penultimate-row bound

Here $r=1$. We give a direct argument independent of Section 6. Take a nonzero highest vector $F$ of type $\lambda$ in the kernel. Write $[i]$ for the rank-one omission of $i$. A profile $(d_i)$ is viable when $\prod [i]^{d_i}F\ne0$. Permutations and entrywise decreases preserve viability. At every fixed order a nonzero coefficient in (1) is just a scalar times this differential for $d_i=e_i-m_i$ on the old slots. In particular we may discard a term whenever its profile contains an already excluded profile.

Suppose $\lambda_{a-1}\ge218$. Since $\lambda_{a-1}\le ab/(a-1)=a+3+3/(a-1)$ this implies $a\ge215$. We will contradict the existence of a viable profile of order $167$.

### 7.1. A bound on the number of positive entries

We claim that no viable profile has $102$ positive entries. Starting with (5), for $j=10,9,\ldots,0$ we exclude
$$
                   (2^j,1^{s_j}),\qquad s_{10}=40 .
$$
For $0\le j<10$ let $d=j\bmod2$ and put
$$
      u=\left\lceil(s_{j+1}-9-2d)/4\right\rceil,\qquad
      s_j=14+2d+4u .                                                      \tag{6}
$$
This gives $s_0=102$. We use $\lfloor j/2\rfloor$ passive blocks with old exponents $(2,2,0,0)$, $d$ blocks with $(2,1,1,0)$ and $u$ blocks with $(1,1,1,1)$. Each has order four with nonzero all-marked coefficient by the determinant construction with prime five. They are on disjoint labels.

The active test has rank three. With basis $x,z_1,z_2$ take two determinants
$$
                             [u_1,u_2,X][u_1,u_2,Y].
$$
On the two occurrences of $u_1$ use one ternary projection of order six from [the linear penultimate-row argument, equation (5)](../linear-penultimate/Proof.md), and on the two occurrences of $u_2$ use another. Each projection uses six new cubic probes polarized on separate labels. Its vector outputs take the places in the two determinants. The test has order fourteen, with $X,Y$ separate singletons. We recall the needed properties.

* When each probe supplies the tensor $xz_1z_2$ the projection kills distinct basis letters and preserves equal ones.
* With exactly one probe supplying a pure color cube and the others supplying $xz_1z_2$ the projection is zero. This is the vanishing first derivative of the modified projection, which uses the ternary Hessian.

If an active old label has old degree at least two, count it as an additional square. Without any such square all old cubic probes supply $xz_1z_2$, up to scalar. A clean projection at an old $u_i$ would require two equal letters, impossible since the old degree is at most one and a color cannot repeat. A single hit in a probe list kills that projection. Two hits in one list leave the other projection clean at an old receiver label. Thus without additional squares the designated pair is forced. Moreover, if both receivers are in a passive block, each of the two disjoint groups consisting of $u_i$ and its six probes must supply an additional square or the term is zero.

A passive block cannot have exactly one hit. With both hits it leaves two old labels of total old degree four, hence at least one square. It can therefore lose at most one prescribed square. In every wrong receiver pattern any nonzero coefficient supplies at least $j+1$ squares. The same holds with correct receivers and any additional square. In counting these $j+1$ we may leave at least $2d+4u+9$ other positive entries. When the passive blocks are untouched keep all their prescribed singletons. At least ten cubic probes are old and therefore positive, leaving at least nine after selecting the additional square. If one is hit, keep the singletons of the untouched blocks. The $(2,2,0,0)$ hit block needs at most two active squares for the count, leaving ten positive probes. Either other hit type needs at most one active square, leaving eleven positive probes and losing at most two passive singletons. An all-ones block with both hits retains two positive entries since each slot has degree three, so we lose at most two singletons. Equation (6) now excludes all these terms by induction.

In the remaining term the twelve probes are marked by both colors and the determinants force $X,Y$ to supply $x$. Its coefficient is nonzero with profile $(2^j,1^{s_j})$. There are $D=b-K$ donors to each receiver for the total order $K=2j+s_j$. They are all common. Reserve $X$ for last, using its degree $D+1$. All other donors have degree at least $D$ and bring each receiver to $D-1$, with their second donations still strict. The two donations from $X$ to reach $D$ are strict as well. The total order never exceeds $102$ and there are $K+2$ occupied output slots. This proves the claim.

### 7.2. A profile with many occurrences beyond the third

At order $k_*=167$ maximize
$$
            4s+j,\qquad s=\#\{i:d_i>0\},\quad j=\#\{i:d_i\ge2\}
$$
over viable profiles. At every smaller order a profile with larger score is impossible, by extension of viable products to $k_*$ and monotonicity of the score.

Call entries at least three heavy and let $c$ be their number. Then
$$
                H=\sum_{i\text{ heavy}}(d_i-3)=k_*-s-j-c.
$$
If $j\ge10$ then (5) gives $s\le49$ and $j,c\le49$. If $j<10$ then $s\le101$ and $c\le j\le9$. In particular $j\le49$ and $H\ge20$. We will keep at least three units at every heavy entry. If one has at least five, keep five at one such entry $C$. Otherwise at least twenty entries have value four. Keep four at each of two of them, called $C,C'$.

Write $s-j=4u+l$ with $0\le l\le3$, and $j-c=2v+d$ with $0\le d\le1$. Determine $e\in\{0,1\}$ by the parity of the sum of the heavy entries minus five. Put
$$
                          h=2l+2d+e\le9 .
$$
Remove $2h$ units from the heavy entries, retaining the stated lower bounds on all heavy labels. This is possible since $H\ge2h+2$. Record a label for each removed unit. The order of our output will be $K=k_*-2h$.

### 7.3. Constructing the output

Use the following separate groups of rank-three determinants. All auxiliary labels are fresh except for the indicated repetitions.

1. Use five of the reserved units in
$$
             [C,u_1,u_2]\,[C,u_1,t_1]\,[C,u_1,t_2]\,
                           [C,u_2,y_1]\,[C,u_2,y_2].                      \tag{7}
$$
   With a single reserved label use (7) as written. With two, use $C$ in the first three factors, $C'$ in the last two.
2. For the $4u$ singletons take $u$ passive blocks with profile $(1,1,1,1)$. For the $2v$ entries equal to two use $v$ passive blocks with profile $(2,2,0,0)$.
3. For each remaining singleton $i$ use a row $[i,A,B]$. If $d=1$ take the remaining label $i$ of degree two and use two rows $[i,A,B]$, $[i,A',B']$.
4. Pair the remaining heavy occurrences, leaving $e$ occurrences unpaired. First make pairs within each label and then pair up odd remainders. For a pair $(i,j)$ use
$$
                               [i,A,B][j,A,B].                           \tag{8}
$$
Here $i=j$ is allowed. An unpaired occurrence $i$ uses a row $[i,A,B]$.

The order count is exact. The number of old positions occupied for the designated receiver set is
$$
                        K+c-1+h+d\le k_*+j-1.
$$
Indeed the passive blocks consume their own orders in labels, the $l$ singleton rows use $3l$ labels, the leftover square uses $5d$, and the heavy labels use $c$ positions plus one auxiliary label per paired occurrence on average, two for the unpaired occurrence, and four private labels in (7). Thus all labels fit in the indicated range since $k_*+j-1\le215$.

### 7.4. Forcing the pattern

Expand each term of (1) by the locations of its old letters $x$. Each determinant supplies one. Compare the score $4s+j$ with the chosen maximum. The $l$ singleton rows always give $l$ distinct positive entries. If the leftover square label is marked or full, its two separate rows give at least two distinct positive entries in place of one, losing at most one square. Otherwise they retain the original profile.

For the heavy groups including (7), let $f$ be the number of full heavy labels, and $z$ the number of distinct new positive positions in the auxiliary labels of these groups. Count the six noncenter labels of (7) among the auxiliary labels. Every nonfull heavy label stays positive since it occurs at least three times and can supply at most two marks. Thus the support change here is $z-f$.

Every full heavy label outside (7) has a pair to itself and uses at least two groups. Each gives at least one new position. Two such labels may share their last pair but still give at least three positions. With one reserved label, a full $C$ gives at least two new positions just in (7), one from each pair of private rows, with disjoint noncenter labels. With two reserved labels, each if full gives at least one new position in (7) and one separately outside (7), since $C$ has one remaining occurrence and $C'$ a self-pair. With both full they therefore give at least three distinct positions. If one reserved and one other heavy label are full, the other has a pair to itself and contributes at least one further position even if a pair is shared. Consequently $z\ge f+1$ whenever $f>0$. With no hits at heavy labels, any mark there gives $z\ge1$.

The $z$ new positions carry at most $3z$ old letters. Of these at least $3f$ come from replacing full heavy labels. Every further loss of a square among heavy labels requires two displaced letters, since those labels originally occurred at least three times after our removal. Thus the number of lost heavy squares is at most
$$
                       f+(3z-3f)/2 .
$$
If no passive block is hit this already rules out any heavy hit or mark. Indeed $4(z-f)>f+(3z-3f)/2$ for $0\le f\le2$ and $z\ge f+1$. The leftover square cannot decrease the score.

If a passive block is hit, both receivers are there. Now $f=0$, and the two old $u_1,u_2$ in (7) have degree three and must each supply at least one old letter. Thus $z\ge2$. Since each reserved label has degree at least four in the test, any loss of a heavy square occurs away from the reserved labels. Such losses require two displaced letters each on auxiliary positions outside (7), of degree at most two. There are therefore at most $z-2$ lost heavy squares. A hit block of type $(2,2,0,0)$ retains at least one positive entry and one square among its two remaining positions of total old degree four. This costs at most five in score, less than $4z-(z-2)$. A hit block of type $(1,1,1,1)$ retains two positive entries since each has degree three, and acquires at least one square. This costs at most seven, again too little. These cases are impossible as well.

Hence every heavy label and the leftover square label are old and unmarked. In (7) the two labels $u_1,u_2$ must be the receivers since otherwise a degree-three label would have to use three distinct colors. Their order fixes the marks on $t_1,t_2,y_1,y_2$. All passive blocks are untouched. In (8) both auxiliary labels supply both colors, with nonzero coefficient from the square of a binary determinant, also for $i\ne j$ since both first entries supply $x$.

### 7.5. Recovering the singleton rows

The undecided marks now lie in the separate rows of steps 3 and 4, outside the pairs. Take the internal donors to be all three labels of each remaining singleton row, and just the two fresh labels of each row whose first label is already known to be unmarked. These supply $h=2l+2d+e$ internal donors per color. The unmarked first label in the latter rows is a common donor, used just once per color even if it occurs in several rows.

After internal transfers the sum is homogeneous at the involved slots. Indeed the old degree $D+e_i-m_i$ at such a slot becomes $D+e_i-2$, where $D=b-K$. Each receiver must reach $D+1$ since its degree in the test is three. Two final private donors of degree $D$ per receiver come from $t_1,t_2,y_1,y_2$. Use all common donors except $C$ after the internal ones, reaching $D-2$, then the private donors to reach $D$ and finally $C$ to reach $D+1$. Every step after the internal sum is strict, since common donors start at least at $D$, and $C$ starts at least at $D+4$. Cancel these steps.

Select the intended internal marks, using the prescribed first label as old letter and assigning the other two labels to the colors in order. For every one of the $2h$ internal donations take the cofactor vector of the rank-one bracket omitting its recorded heavy label, at the designated donor. Every heavy label is outside the internal set. These cofactors therefore separate the donors by the repeated-column argument of Section 2.2, even with repeated omitted labels. Extracting the product of the cofactor parameters gives zero for the chosen old coefficient times exactly the missing $2h$ rank-one brackets applied to $F$. Its scalar is nonzero by the forced evaluations and the selected determinants. This contradicts viability of the original order-$k_*$ profile.

This completes the explicit rank-one argument.
