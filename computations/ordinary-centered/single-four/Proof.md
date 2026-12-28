# The ordinary comparison with one four and at least one trailing one

Research draft, 28 December 2026. Work in characteristic zero over $\mathbb C$. Independent review is pending.

## 1. Setup

Let
$$
 \nu=(4,3^v,2^w,1^f),\quad r=v+1,\quad m=r+w+f,\quad L=m+2,\quad p=|\nu|.
$$
Use $U_j=\operatorname{Sym}^j U$ for the standard binary space $U$ with letters $X,Y$, $[j]=U_{j-1}$ for positive $j$, with $[0]=0$ and $[-j]=-[j]$. Let $G(n,d)=\operatorname{Sym}^d U_n$ and $E_i^n=G(i,n-i)=\bigwedge^i U_{n-1}$. Negative symmetric powers are zero. Write $c_j$ for multiplicity at $U_j$ and $\succeq$ for comparison of all irreducible multiplicities.

Set
$$
 K_{n,c}=\sum_{A+B=nc-p,\ A\ge B\ge4}
                       [s_{(A,B,\nu)}]h_n[h_c]\,U_{A-B}.
$$
This is the invariant space for shears from the transverse letters $z_j$ to the binary letters, taken in transverse type $\nu$. Let $P_{s,c}$ be its image on setting the pure binary generators to zero at $n=s$. Equivalently, retain only monomials with positive transverse degree at all sites. Thus $L\le s\le p$ for a nonzero image.

**Main result.** For $1\le a\le b$ and every partition $\lambda=(A,B,4,3^v,2^w,1^f)$ of $ab$ with $f\ge1$,
$$
                  [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a] .
$$
This is Theorem 5 below. We include formulas for some intermediate terms without a trailing one. The unrestricted conjecture remains open in this work.

## 2. Mixed tails

**Proposition 1.** If $w,f\ge1$ then $K_{b,a}\succeq K_{a,b}$ for every $1\le a\le b$.

*Proof.* By [the shifting theorem](../neighboring-tails/Proof.md#1-the-result) only $w=1$, $f=1,2$, $b=a+1$, $p$ even and the scalar need attention. The [small adjacent calculation](../rank-compensation/small.py) covers $a\le11$. Suppose $a\ge12$. In the free expansion of that theorem the only concern is the twist-one term at $s=a-1$, with $L\le s\le p$. In particular $v\ge1$, since $v=0$ would give $p\le8$. Write $k=s-L$.

Apply [the first-moment criterion](../rank-compensation/Proof.md#5-the-comparison-at-one-site-count) with $u=1$. We check the range explicitly. The identity in Section 2 there uses only the Euler character at large twist and the free expansion. In Section 3 the sign proof still applies. If $1+v\le3$, then $m\le6$ and $k\ge3$. Otherwise the third column has length at least four. For (5) there the needed cells $(2,2),(2,3),(3,2)$ all exist, as $v,w\ge1$. The binary estimate is unchanged and there is no correction.

In [the polynomial test](../rank-compensation/Proof.md#6-a-finite-test-of-the-first-moment), removing a full four leaves a shape of width three. This suffices for the falling factorial starting at $L-1$, and all shapes after horizontal strip removal still have width at least three. Thus use the same polynomials $Y_h$ at $u=w=1$ in the two variables $v-1,k-h$. The [mixed calculation](mixed.py) interpolates each on the simplex of total degree $5-h$, shifts the second variable first and tests the first variable by binomial differences. It retains $f=1,k=0$ as a family. For the remaining individual candidates it checks the original first moment and leaves only 13 for explicit evaluation.

Use [the scalar extraction](../rank-compensation/Proof.md#71-computing-the-generator) on these inputs. The continuation and complementary minors require width four and the stated expansion, both available here, and there is no late term. The cost bound for (18) there is $2f+3+3k\le8$ on the list. For the family take $v$ odd, using direct evaluation through 59 and the same twelve progressions thereafter. The [output](mixed.txt) proves all the required signs. $\square$

## 3. The positive shear terms

For the remaining cases use the full and occupied complexes of [the four-column calculation](../four-splitting/Proof.md#2-geometry-and-the-section-range), taking site invariants, the indicated transverse type and binary line cohomology. At $c\ge3$ only sections occur on the lines. In the full complex, the only possible positive shear terms are as follows. The table gives the shear degree $t$, the inserted second part $h$, the first site count $M$ and the binary offset $\beta$.

| Condition | $t$ | $h$ | $M$ | $\beta$ |
|---|---|---|---|---|
| $w=0$ | $r+f$ | 0 | $r+2$ | $f-r-1$ |
| $f=0$ | $r$ | 2 | $r+w+3$ | $-r-2w-5$ |

**Lemma 2.** For $c\ge3$ each applicable row gives one copy of $U_{nc+\beta}$ for $n\ge M$ and zero below. On the associated quotients the pure-site multiplication and multiplication by symmetric multilinear binary coefficients are ordinary binary multiplication.

*Proof.* The shuffle rule fixes the first letter since $\gamma_1\ge c>2$. Delete the first row of the original constituent. The remaining shape is
$$
    (\nu_1-1,\ldots,\nu_t-1,h,\nu_{t+1},\ldots,\nu_m),
              \qquad \nu_t>h\ge\nu_{t+1},
$$
omitting zeros. By [the centered restriction](../neighboring-tails/Proof.md#2-two-centered-restrictions) its only possibility is $(3,2^d)$, with at most one copy because there is just one cubic factor and the quadratic factors give even rows with multiplicity one. This gives the two rows, with $d=v$ and $d=r+w$, respectively. Here $\beta=-p-2(h-t)$.

We claim the first occurrence of $(3,2^d)$ below the leading row is at $n=d+3$. Length excludes $n<d+2$. At $n=d+2$ factor the square of the full determinant from the highest vectors. Indeed the first two columns of each initial-minor product are full. Site symmetry is preserved and the remaining shape has second part one and no other rows below the first, impossible by centering.

For existence, let $D_I$ be the determinant on $d+2$ sites of the leading letter $X$ and the $d+1$ letters of this tail in shuffle order. Write $Z$ for the first of those letters, namely $z_1$. At degree three use
$$
   F_n=\sum_{|I|=d+2}D_I^2\prod_{j\notin I}X_j^2
       \left(\prod_{j=1}^n X_j\right)
       \left(n\sum_{i\in I}\frac{Z_i}{X_i}-(d+2)\sum_{i=1}^n\frac{Z_i}{X_i}\right).        \tag{1}
$$
This is polynomial, symmetric on sites and highest for the shuffled order. In particular adding $X$ to $Z$ cancels in the parentheses. With $X_j=1$, take the other coordinates to be the vertices of the standard simplex, repeating the origin $n-d-2$ additional times. Each nonzero determinant selects all nonzero vertices and one origin. The parentheses then give $n-d-2>0$. For $c>3$ multiply by $\prod X_j^{c-3}$.

The two actions follow by [the maximal first-letter calculation](../third-width-transfer/Proof.md#4-positive-shear-cohomology) and the same dehomogenization as in [the two-constituent calculation](../occupied-threes/Proof.md#3-the-two-layers-of-relations). More explicitly the maximal first-letter shear slice uses only duals of replacements into $Y$. The highest pure binary generator injects these spaces by multiplication on the full highest vectors, and multiplication by $\prod X_j$ does so without changing the dehomogenized expression. In a single row the only binary map is the top projection, and the two actions commute on highest lines, so one can normalize them simultaneously. When both rows occur, the smaller binary type is a submodule and the statement applies to the subquotients. $\square$

The [one-row test](centered.py) checks the occurrence threshold for $0\le d\le80$ by a separate transposed Weyl extraction. See [output](centered.txt).

## 4. Crossing from degree two to three

**Lemma 3.** Assume $v+f>0$. In the full complex at $c=2$, the table of Section 3 is still valid for hypercohomology, with the same actions on the subquotients, including the map to $c=3$. There is no degree-zero hypercohomology.

*Proof.* Use [the two line rows](../four-splitting/Proof.md#4-twist-two). Row zero is the usual shear complex at $\nu$ on $n$ sites of degree two. Row one uses $\nu^-=(3^v,2^w,1^f)$ on $n-1$ sites at the same degree, with the cohomological shift by one from the extra site. No other rows occur. Both use the multiplicity-one even-row identity for the symmetric algebra of a symmetric square.

At row zero the kernel vanishes by the odd part, and every positive shuffle must start with a transverse letter displaced by two. Indeed a fixed first binary letter would require second row three. Thus the partition is $(2^n)$ by size and length. The shuffles match the rectangle shuffles in row one by deleting that first transverse letter and the first part of the rectangle, decreasing shear degree by two. Conversely every rectangle shuffle in row one gives such a shuffle by insertion. Here the shortened tail is nonempty. A zero-site term in row one uses the empty rectangle. The differential between each pair is an isomorphism by the same two-chart calculation as [Lemma 3 there](../four-splitting/Proof.md#4-twist-two). That calculation pairs the output $12 z_1^2\epsilon_{X,1}\wedge\epsilon_{Y,1}$ on the extra site times the shorter representative with the longer determinant square times its wedge. The coefficient tested in the longer square is the shorter square, also when the shorter square is one. Each rectangle shuffle is unique when present.

For the remaining terms in row one the first binary letter is fixed since the first row is greater than two. The kernel is zero by the odd part of $\nu^-$. In a positive shuffle every row before the insertion must have been odd in $\nu^-$, and every row retained after it must be even. A cut with inserted value zero therefore requires $w=0$ and every row preceding the insertion. An inserted two requires $f=0$ with the cut just after the threes. These are precisely the table entries with shear degree reduced by one. The shape after deletion of the leading row is $(2^d)$ with the same $d$ as in Lemma 2. Thus $n-1\ge d+2$ after excluding the rectangle, giving $n\ge M$. The binary order is
$$
                 2(n-1)-(p-4)-2h+2(t-1)=2n+\beta .
$$
This computes the full hypercohomology. The pure-site maps act on the surviving row-one terms by multiplication on the shorter complex, giving the asserted top maps by the same slice argument.

### Lifting the highest classes

We prove that multiplication by the highest symmetric multilinear $\prod_i X_i$ reaches the binary highest class at $c=3$ for each row. On the product of $n$ binary lines, write $D_i$ for the divisor $X_i=0$ in this paragraph and $D=\bigcup_i D_i$. The quotient complex of the full sheaf complex at three by the one at two multiplied by $\prod_i X_i$ is its restriction to $D$. This is termwise exact, since the terms are sums of line bundles and the shear maps commute with the multiplication.

Use the degree-three representative
$$
              F_n\,\epsilon_{Y,1}\wedge\cdots\wedge\epsilon_{Y,t}
$$
from (1), where $\epsilon_{Y,j}$ denotes the cochain variable for the replacement $z_j\mapsto Y$. This is the highest shuffle class. It is Levi highest and closed, since every replacement not in the wedge is a raising operation for the shuffled order. The adjoints of the replacements in the wedge also raise for that order, so it is orthogonal to boundaries by the unitary polynomial inner product.

Every monomial of (1) can lack an $X$ at only one site. In particular on $D_i$ we have
$$
              F_n|_{D_i}=\left(\prod_{j\ne i}X_j\right)P_i
$$
with polynomial $P_i$. The shear derivations for variables absent from the wedge kill $P_i$ by cancellation of this common factor. On $D_i$ put
$$
         \partial=\sum_j Y_j\partial_{z_{1j}},\qquad q_i=z_{1i}/Y_i.
$$
Here $Y_i$ is nonvanishing, $\partial q_i=1$, and every other shear derivation kills $q_i$, including the replacement to $X$ at the first transverse letter. The finite expression
$$
                 Q_i=\sum_{a\ge0}\frac{(-1)^a q_i^{a+1}}{(a+1)!}
                                        \partial^a P_i
$$
satisfies $\partial Q_i=P_i$ and is killed by all the same absent replacements as $P_i$, since the derivations commute. The factors have the correct degrees on every line. Thus on $D_i$ a primitive is
$$
     \left(\prod_{j\ne i}X_j\right) Q_i\,
                  \epsilon_{Y,2}\wedge\cdots\wedge\epsilon_{Y,t}.
$$
It vanishes on all intersections with the other components and extends by zero across them. Locally one may lift $Q_i$ and multiply by the displayed product, giving a well-defined section on $D$ independent of the lift. Summing these primitives makes the restricted class exact. The argument can be performed in all transverse types of total degree $p$ and projected at the end. This avoids imposing a separate degree cutoff at a distinguished site. Projection onto site invariants also preserves the equality.

The long exact sequence now gives the lift. If both rows occur, the top of the larger binary type cannot come from the smaller. For the smaller highest class, the preimage at the required weight could a priori lie in the larger type. The projection to that larger output is itself injective on the larger input under multiplication by the highest multilinear, since it is a nonzero top product of binary forms. Hence the lift of the smaller class comes from the smaller input. This proves nonvanishing on both associated quotients. The pure-site and multilinear highest products commute upon also multiplying the additional pure site by $X$. Normalize along highest lines as in Lemma 2. $\square$

## 5. Two first-site identities

At $s=L$ we give the identities for $K$ itself. We justify their use for the occupied image below.

**Lemma 4.** At $s=L\ge4$ and $c\ge3$,
$$
\begin{array}{ll}
 f=0:& K_{s,c}=[r]E_w^{s-1}G(s,c-s+w-1),\\[2mm]
 w=0,\ f=1:& K_{s,c}=[3]G(3,v-1)G(s,c-s+1)+[4]G(2,v)G(s,c-s).
\end{array}                                                                  \tag{2}
$$

*Proof.* Let $W$ be the $s$-dimensional site space, and take the Grassmannian with tautological sequence
$$
              0\to A\to W\mathcal O\to B\to0,\qquad \dim B=2.
$$
Use the [ordered-site model](../common-roots/Mixed.md#3-a-module-on-the-grassmannian) with three determinant columns. Thus subtract three from every part of the transverse partition and take
$$
   \chi\left(\operatorname{Sym}(U\otimes B)\otimes\mathbf S_{\nu-3}A\right)
$$
in the component of weight $(d^s)$ on the slots with alternating site action, $d=c-3$. Here we suppress binary determinant factors. Indeed in a Cauchy summand with binary parts $\alpha_1\ge\alpha_2\ge0$, the slot weight for induction is $(\alpha_1,\alpha_2,\nu-3)$. This gives the stated Schur module when $\alpha_2\ge1$, and zero by repetition after the Weyl shift when $\alpha_2=0$. Restoring three determinant columns changes the slot sign and weight as claimed. This also proves the description directly by Cauchy's formula and Borel–Weil–Bott.

In the two cases the rational Schur character $\mathbf S_{\nu-3}A$ is, respectively,
$$
       A\bigwedge^w A^*-\bigwedge^{w-1}A^*,
       \qquad A\operatorname{Sym}^2 A^*-A^* ,
$$
by Pieri, interpreting the exterior power at $-1$ as zero. Expand using $A=W-B$ and $A^*=W^*-B^*$ in the character ring. After the indicated weight and sign extraction, we may perform the following replacement. Use $\operatorname{Sym}(U\otimes W)$ for the symmetric factor and $U$ in place of each remaining $B$ or $B^*$, retaining symmetric powers where applicable.

To verify this rule, consider a term with coefficient $T(B)$ and the separate slot factor. For any partition $\gamma$ with at most two parts, the coefficient on $\mathbf S_\gamma B$ of the Cauchy series times $T(B)$ is the character $\mathbf S_\gamma U\otimes T(U)^*$ with any summands of negative last part omitted, by tensor adjunction for $\mathrm{GL}_2$. We restrict to $\mathrm{SL}_2$ only after this argument. Terms with a negative second part on $B$ itself have that part at least $-(s-2)$, so their Euler induction to $W$ is zero by repetition. For a missing summand of $\mathbf S_\gamma U\otimes T(U)^*$ we must have used the one positive $B$ in $W-B$ and $\gamma_2=0$. The separate factor on $W$ then embeds in a tensor power of $W^*$ of degree at most $w$ or two, respectively. On a basis tensor at least two slots are unused. Their transposition fixes that tensor and the required weight vector of $\operatorname{Sym}^{\gamma_1}W$, if present. Thus the missing terms have no alternating extraction. This proves the rule.

Write $\langle Q\rangle$ for the weight and sign extraction on $\operatorname{Sym}(U\otimes W)\otimes Q$. Write $e_j=E_{s-j}^{d+1}$. A slot not used by $Q$ contributes $U_d$, with exterior powers on indistinguishable slots.

### Twos without ones

Put $H_j=G(d+1,j)$, zero for negative $j$. Then
$$
 \left\langle\bigwedge^j W^*\right\rangle=H_j e_j,\qquad
 \left\langle W\bigwedge^j W^*\right\rangle
             =[d]H_j e_{j+1}+[d+1]H_{j-1}e_j .
$$
Indeed the dual slots are distinct and have internal alternating sign, cancelling the prescribed sign there. The positive slot may be separate or coincide with one dual slot. Expand the exterior powers of the virtual difference $W^*-U$. The coefficient on $\langle W\bigwedge^j W^*\rangle$ is $(-1)^{w-j}[w-j+1]$, and on $\langle\bigwedge^j W^*\rangle$ it is $-(-1)^{w-j}[w-j+2]$. Combining consecutive terms gives
$$
 K_{s,c}=\sum_{j=0}^w(-1)^{w-j}H_j
                      \left([d-w+j]e_{j+1}-[w-j+2]e_j\right).               \tag{3}
$$
Use $H_j e_{j+1}=E_j^{s-1}G(s-1,h)$ and $H_j e_j=E_j^s G(s,h-1)$ where $h=c-s+j-1$. These follow from Gaussian factorials, including the vanishing ranges. Now $d-w+j=h+r$, and
$$
 \begin{aligned}
 [h+r] G(s-1,h)&=[r]G(s,h)+[s-r]G(s,h-1),\\
 [w+2]E_j^{s-1}-[w-j+2]E_j^s&=[r]E_{j-1}^{s-1}.
 \end{aligned}
$$
Both are the two-term bracket identity after clearing denominators, using $s-r=w+2$. This telescopes (3), leaving exactly the first line of (2).

### A single one without twos

Expand the second rational character by the same rule. We need
$$
 \left\langle W\operatorname{Sym}^2 W^*\right\rangle
   -[2]\langle WW^*\rangle+\langle W\rangle
   -[2]\left\langle\operatorname{Sym}^2W^*\right\rangle+[3]\langle W^*\rangle .
$$
With $H=\bigwedge^2 U_{d+1}$, grouping equal dual slots or two distinct ones gives
$$
 \begin{aligned}
 \left\langle\operatorname{Sym}^2 W^*\right\rangle&=[d+3]e_1+H e_2,\\
 \left\langle W\operatorname{Sym}^2 W^*\right\rangle
    &=[d+2]e_1+\big([d][d+3]+[d+1][d+2]\big)e_2+[d]H e_3 .
 \end{aligned}
$$
Use $[2]H=[d+1][d+2]$. Substitution gives
$$
 K_{s,c}=[d]\left(e_1-[d+1]e_2+G(2,d)e_3\right)
           =[d]\mathbf S_{(3,1^{s-4})} U_d
$$
by Pieri. It vanishes at $c<s-1$. Otherwise the hook-content formula, with $l=s-3$, gives
$$
          K_{s,c}=\frac{[d][l][d+2][d+3]}{[2][l+2]} E_l^{d+1}.
$$
Use $[s][c-3]=[s-4][c+1]+[4][c-s+1]$ and the Gaussian factorials. This is the second line of (2), including $v=0$. $\square$

The [direct checks](first.py) compare both formulas in (2) with ordinary Weyl extraction through nine sites. See [output](first.txt).

## 6. A single positive row

We now prove the following result.

**Theorem 5.** For every $v,w\ge0$, $f\ge1$ and $1\le a\le b$, we have $K_{b,a}\succeq K_{a,b}$.

By Proposition 1 we need only $w=0$. Assume $b>a\ge L$ by equality and Pieri. There is just the first row of Section 3. Use the [one-row correction](../hook-classification/Proof.md#2-the-criterion-at-every-gap), with
$$
              t=m=r+f,\quad M=r+2,\quad\beta=f-r-1 .
$$
It gives
$$
            K_{b,a}-K_{a,b}\succeq
              \sum_{s=L}^p
                   \left(G(a,b-s)P_{s,a}-G(b,a-s)P_{s,b}\right).              \tag{4}
$$
Here the row data are justified by Lemma 2, including when $L=4$ lies below the stated hypothesis $q\le L-1$ of the earlier application. In detail, the [exterior evaluation calculation](../third-width-transfer/Proof.md#51-which-part-of-the-koszul-resolution-contributes) needs $(M-1)c+\beta\ge0$ for $c\ge L$, which holds. The correction is a sum of the products in [equation (6) of the sign criterion](../hook-classification/Proof.md#2-the-criterion-at-every-gap) with third hook parameter $t+1$ and bracket length at least $(M-1)a+\beta+1\ge4$, so no exception applies. This verifies (4) also in the small case. We only need $s\le a$ since the other summands are target terms.

For fixed $s$ put
$$
  \rho=s-m-1\ge1,\qquad J=s-M=f+\rho-1,\quad k=t-J+1=M-\rho,\quad
  K=\rho J-2r-1 .
$$
Here $K$ without indices is a signed length. We will use the expansion
$$
\begin{aligned}
 P_{s,c}&=\sum_{g=2}^s F_g G(s,c-g)+S_s(c),\\
 S_s(c)&=[\max(0,K)]E_\rho^M G(s,c-s+\rho)\\
 &\quad+\sum_{h=0}^{\rho-1}(-1)^{\rho-h}
              [K-(\rho-h)(J+1)] E_h^M G(s,c-s+h),                            \tag{5}
\end{aligned}
$$
with genuine $F_g$. Use zero for the whole $S_s$ when $J>t$. The first equality is for $c\ge3$, and we give it for $J\ge2$. At $J=1$ necessarily $s=L,f=1$, and (2) suffices.

### The occupied calculation

For $c\ge2$ take the outer Koszul complex on pure sites, which computes the occupied hypercohomology, as in [the two-line-row calculation](../four-splitting/Proof.md#4-twist-two). The full complex on each number of sites can be truncated canonically at cohomological degree zero. This gives the row of shear kernels $K_{n,c}$, zero at $c=2$ by Lemma 3. After this truncation the quotient has one cohomology row at height $t$, by Lemmas 2 and 3. These truncations can be taken in the category of complexes, using cycles in the last retained degree. Equivalently filter the outer double complex by columns. The maps increasing the twist use multilinears in all slots, including the exterior slots, and commute with the outer differential.

As in [the one-row calculation](../shared-row/Proof.md#21-the-two-cohomology-degrees), the positive row has outer cohomology only at exterior index $J$ with value
$$
                     B_c=G(J,c-J)\,U_{Mc+\beta-J},                           \tag{6}
$$
zero for $c<J$. Its module structure over $R_s=\operatorname{Sym}U_s$ is restriction to forms $x^M W$ with $x$ linear and $W$ of degree $J$. Indeed the exterior evaluation uses kernel $U_{c-1}\mathcal O(-1)$ and initial line twist $Mc+\beta$. This and the final twist $Mc+\beta-J$ when $J\le c$ are nonnegative. Dividing by the point brackets and the Vandermonde of the $J$ moving points gives the indicated action, using the two commuting actions verified above.

The shear-kernel complex lies in nonpositive degrees and its image in degree zero is $P_{s,c}$. The quotient has (6) in total degree $t-J$. Thus if $J>t$ there is only the occupied image, if $J<t$ there is the image in degree zero and (6) in degree $t-J$, and at $J=t$ the degree-zero term is an extension with quotient (6). At $s=L$ we have $J=f<t$ and no earlier kernel terms, so $P_{L,c}=K_{L,c}$ for $c\ge3$, also for $J=1$.

### Low twists and the inner Koszul complex

When $J\ge2$ we have $s\ge v+5$. The occupied hypercohomology at one vanishes. In [the computation at one](../four-splitting/Proof.md#3-twist-one), let $l$ be the number of sites in line cohomology degree one. The quotient by the two bilinear equations, before restoring $\det^l$, has highest weights $(a,b,0,-l)$ with $a\ge b\ge0$. Indeed on the normalizing slice only the first three columns of a two-row matrix remain besides the last dual coordinate, so its polynomial highest weights on these columns have length at most two by Cauchy's formula. Restoring the determinant gives third part $l$. The remaining factor $\bigwedge^{s-l}\mathbb C^4$ can increase this to $v+1$ only with $l\le v+1$. At $s\ge v+5$ this forces $s-l=4,l=v+1$ and the exterior power increases the third part again, impossible. At $c\le0$ every occupied site needs first cohomology or is acyclic, so total degrees are at least $s$.

Apply the [inner Koszul calculation](../shared-row/Proof.md#23-where-the-relations-occur) in the binary degree, with the following upper-degree detail. For $J>t$ there is a free numerator. For $J\le t$, the additional numerator of $P$ comes from the terms
$$
                     \sum_{i\ge k}(-1)^{i-k}\operatorname{Tor}^{R_s}_i(B,\mathbb C)
$$
with $B$ from (6). In both cases the remaining numerator consists of genuine generators $F_g$ at $2\le g\le s+1$. In fact the Koszul columns at internal degree $g$ have twist $g-j$ and cohomological shift $-j$, $0\le j\le s+1$. The total complex is acyclic by base-point freeness of the symmetric multilinear coefficients. The only possible incoming differential from rows at height at least $s$ to the bottom row ends in column zero and needs $g\le s+1$. At $k\ge2$ the differential from height $k-1$ moves right by $k$, and no source at column $-j$ with $j\ge k$ can be hit from height at least $s$. This identifies the positive Tor groups and the indicated part of the generators. At $k=1$ apply the long exact Tor sequence of the degree-zero extension, whose middle module is free by the one-row argument.

The [line Koszul formula](../shared-row/Proof.md#22-koszul-homology-of-the-repeated-root-module) applies since $MJ+\beta-J\ge0$. The signed length at exterior index $i$ is
$$
       MJ+\beta-J+1-i(J+1)=K-(\rho-h)(J+1),\qquad h=M-i .
$$
A positive length contributes at index $i$, a negative one at $i-1$ with absolute length, both with factor $E_i^M$ and shift $J+i$. This gives $S_s$ in (5), with just the positive part at the cutoff. Its degrees are at most $s$. We eliminate the possible $F_{s+1}$ next.

## 7. A shift and the first three site counts

Write $\mathcal E_{s,c}$ for the Euler character of the occupied complex at large $c$. From Section 6,
$$
 \mathcal E_{s,c}=
 \begin{cases}
      P_{s,c}+(-1)^{t-J}B_c&J\le t,\\
      P_{s,c}&J>t .
 \end{cases}                                                                 \tag{7}
$$
This includes $J=1$ by (2). We use the numerator in the basis $G(s,c-g)$, understood for large $c$ and then continued as a Laurent polynomial in $z^c$ by the [Gaussian product calculation](../four-splitting/Proof.md#6-the-last-degree). The numerator of (6) is
$$
       \sum_{i=0}^M(-1)^i E_i^M[MJ+\beta-J+1-i(J+1)]\,T^{J+i}.               \tag{8}
$$
This uses the line Koszul computation alone and applies to $J=1$ as well since $M+\beta-1=1$ there. We refer to a coefficient of $T^g$ as a coefficient at shift $g$.

Use the [three negative-twist series](../neighboring-tails/Proof.md#4-three-twists-and-the-shift-identity), with site variable $u$, and denote their coefficients at $u^s$ by $Y_{-1},Y_0,Y_1$. They apply to the Euler character, regardless of any higher cohomology at the continued twists. Since $\mu=\nu'=(m,r,r,1)$ and $m\ge r+1$, the first-variable pole argument there gives $Y_{-1}=0$. Indeed the remaining transverse degree after the first two variables is $N=r+1$ and $s\ge m+2$. The fixed poles have site degree at most $N+1$ at infinity and the polynomial part cannot enter. As (8) stops at $s$, this proves $F_{s+1}=0$ and completes (5).

The Euler coefficient at shift $s-1$ is therefore
$$
               V_\rho(f)=Y_1-U_sY_0 .
$$
By (7) and (8) this equals $F_{s-1}$ when $\rho\ge2$. Indeed when $J\le t$ the term of (8) at $i=M-1$ cancels that of (5) as $M-1>k$. At $\rho=1$ use instead the entire coefficient of $P_{s,c}$ at this shift, namely
$$
           W(f)=V_1(f)+[M][f-2r-1].
$$
Here $W(1)$ is given by (2). For all $f\ge1$, $W(f)$ is genuine. For $f\ge2$ this follows from (5) at $h=\rho=1$.

### Adding and removing two ones

At fixed $v,\rho$, let $H(f)$ stand for $V_\rho(f)$ at $\rho\ge2$ or $W(f)$ at $\rho=1$. For every $f\ge3$,
$$
                      (U_2-U_0)H(f)=H(f-2)+H(f+2)\succeq0 .                  \tag{9}
$$
In fact the [first-variable calculation](../neighboring-tails/Proof.md#42-the-moving-poles) makes $Y_0$ independent of $f$ and $Y_1$ a sum $z^m C_++z^{-m}C_-$ with coefficients independent of $f$. It needs only $m\ge N$ at all three inputs. The site count shifts by exactly the change of $m$. Both $U_s$ and the added signed bracket have the same two-power dependence. The shifted site counts stay in range since $p-m$ is fixed. This proves (9).

For $\rho\ge4$, we claim $V_\rho(f)=U_f J_s'$ for a genuine character $J_s'$ even at $f=1,2$. Use the [second-variable elimination](../hook-generators/Proof.md#3-eliminating-the-first-two-transverse-variables). The moving pair contributes exactly the product asserted, by the positivity of the quotient there. There is no moving pair for $Y_0$. The first-variable fixed poles have already been excluded.

Here the second exponent is $r+2=N+1$, one below the upper bound $N+2$ for the polynomial part in the second variable. We bound the site degree of this polynomial contribution explicitly. At a moving pole $\alpha=u$ or $uz^{\pm1}$ of the first variable, the prefactor has degree at infinity at most $m$ in $u$. The remaining factor in the second variable alone is one for $Y_0$ and
$$
                    (1+z^{-3a}x_2)/(1-uz^{-a}x_2),\qquad a=\pm1
$$
for $Y_1$. In its expansion at $x_2=\infty$ all coefficients have site degree at most $-1$ in the latter case. The Vandermonde in $x_2$ supplies at most two degrees. Thus at least $N-1$ of the $N$ letters from $x_3,x_4$ must accompany $x_2$, counting one such letter for each additional occurrence of $x_2$. This allows at most one extra site power from letters unaccompanied by $x_2$. Interactions containing $x_1$ have site degree zero after substitution. Those involving $x_2,x_3$ alone supply at most two site powers for $Y_0$ and three for $Y_1$ by their exterior factors. At most one further site involves $x_2,x_4$, with or without $x_3$, since the requested fourth exponent is one. All these bounds also apply after expanding the Vandermonde in the last two variables, using its degree one there separately. Hence the polynomial part has site degree at most $m+4$ in either case. It cannot reach $s=m+1+\rho$ when $\rho\ge4$. This proves the claim.

### The short offsets

It remains to take $f=1,2$ and $\rho=1,2,3$. Write $j_0=\rho-1$. Here $J\le t$, since $\rho=3,v=0$ would give $s>p$. The outer inversion of the actual $K$ at $s$ gives $P$ itself, by [the negative-degree correction formula](../third-width-transfer/Proof.md#51-which-part-of-the-koszul-resolution-contributes), since the row quotient has no negative degree. In particular we can compute the shift $s-1$ of $P$ by [complementary minors](../rank-compensation/Proof.md#71-computing-the-generator). The same calculation as (17) there gives
$$
  H(f)=\sum_{j=0}^{j_0}(-1)^{j_0-j}T_4(L+j)-U_s T_3(s)
                +\mathbf1_{\{j_0>0\}}(-1)^{j_0}[v+3][2v+3-f] .             \tag{10}
$$
There is no late term. The last summand converts the coefficient of $P$ into that of $\mathcal E$ when $\rho\ge2$, by (7) and (8). In particular this conversion is omitted at the first site.

We verify $c_2(H(f))\ge c_0(H(f))$ except at $v=0,f=2,j_0=0$. The [short calculation](short.py) expands the four-variable coefficient for $T_d$ using $\beta_{L+j}'=(v+f+j,f+j,f+j,j)$, keeping $G(d-1,v+B)$ from the first singleton, as in [the scalar extraction](../rank-compensation/Proof.md#71-computing-the-generator). The other variables have bounded exponents. The positive cost is at most $2f+3j+2\le12$. The separated terms are $z^eG(3,v+B)$ and $z^eG(2,v+B)U_s$, in addition to the explicit product of two brackets. At $v<60$ evaluate directly, checking the difference by $2[z^2]H-[z^0]H-[z^4]H$. At the two larger offsets the calculation is compared with the direct occupied Euler coefficient through $v=4$.

For $v\ge60$ the other parity $v+f$ odd gives zero at both outputs. At even parity multiply the character by $(z^2+z^{-2})(1-z^{-2})$ and take the constant term. With $q=z^{-2}$ the Gaussian products have common denominator $(1-q)(1-q^2)(1-q^3)$ after this operation. Every numerator monomial $z^{iv+e}$ thereby contributes the number of partitions of $(iv+e)/2$ with parts one through three, zero at negative indices, with its signed coefficient. On each of the six progressions of step twelve starting at $60\le v<72$ with the required parity the script verifies that every argument remains negative or remains nonnegative. The partition count is then polynomial of degree at most two by partial fractions. Nonnegative forward differences through order two and zero third difference prove the inequality. Each initial value is checked against (10) by direct calculation. See [the output](short.txt).

At the exception $s=5$ and $H=U_4+U_0$. Its full comparison will be covered by the small checks below.

## 8. Comparing the terms

At $s\le a$ put
$$
       x=a-s,\quad y=b-s,\quad D=x+y,\qquad
       D_h(s)=G(a,y)G(s,x+h)-G(b,x)G(s,y+h).
$$
The comparison is zero at $h=0$. For $s\ge5$ and $2\le h\le s-2$ it is genuine by the [positive](../odd-exterior/Proof.md#1-the-comparison) and [adjacent](../adjacent-twists/Proof.md#1-the-result) twist inequalities. For $h=1$ use also [the nonadjacent comparison](../occupied-splitting/Proof.md#5-the-first-positive-twist). At $s\ge6$ a genuine multiplier $H$ with $c_2(H)\ge c_0(H)$ suffices at every gap. Indeed $(U_2-U_0)H$ is genuine by Clebsch–Gordan. At $s=5$ the [five-site calculation](../binary-kernel/Proof.md#4-the-small-site-count) leaves only the additional pair $(a,b)=(6,9)$. The [direct verification](layers.txt) covers this pair for the possible tails $(4,1),(4,3,1),(4,1,1)$. At the exceptional multiplier of Section 7, use the [small adjacent verification](../rank-compensation/small.txt) through $a=11$. At larger adjacent orders there is no loss at $s=5$. At $s=4$ the only case here is $(4,1)$ in (2), with zero twist-one term.

Thus the genuine part of (5) is settled, using at $\rho=1$ the entire coefficient $W(f)$ from Section 7 since the other twist is zero there. It remains to consider $2\le\rho\le M-1$, $J\ge2$, and to prove the sign of
$$
      [\max(0,K)]E_\rho^M D_\rho(s)+
      \sum_{h=0}^{\rho-1}(-1)^{\rho-h}[K-(\rho-h)(J+1)] E_h^M D_h(s).          \tag{11}
$$

### The exterior factors

Use [the common-root formula](../two-column-splitting/Proof.md#4-an-odd-width-gaussian-difference). As in [the line Koszul comparison](../end-twos/Syzygies.md#4-the-signed-relation-sum), the expression in (11) equals
$$
 \sum_{i=1}^{\min(\rho,y)} E_i^M T_i R_i(K),\qquad
                    T_i=G(x+i,y-i)-G(y+i,x-i),
$$
where $R_i$ is the [Koszul sum (1)](../end-twos/Syzygies.md#1-a-koszul-sum) with parameters
$$
          B=J+1,\quad n=M-i,\quad k=M-\rho,\quad S=s-i,\quad p'=D+\rho.
$$
Here $p'$ denotes the parameter called $p$ there. In particular all $R_i$ are genuine as $1\le k\le n$. At even gaps exterior Lefschetz gives $T_i\succeq0$. At odd gaps, each product has binary parity $v+f$ since on expanding the term of twist $h$ its parity is
$$
           K-(\rho-h)(J+1)-1+h(M-h)+s+sh\equiv v+f\pmod 2 .
$$

Suppose $M\ge5$. By [Lemma 2 of the line calculation](../end-twos/Syzygies.md#3-a-layer-comparison), $E_i^M T_i$ has only a possible scalar loss. It then has at least as many copies at two as the loss, so a genuine multiplier can also give a loss only at the scalar. Hence we may suppose $M$ odd and $v+f$ even. Thus $v$ is even and $f$ even. Now $\rho$ and $J=f+\rho-1$ have opposite parity, so $K$ is odd. At $|K|\ge2$ the same note gives $c_2 R_i\ge c_0 R_i$. At $|K|=1$ it gives $c_2 R_i+c_4 R_i\ge c_0 R_i$, and the factor $E_i^M T_i$ also has enough copies at four unless $M=5,i=1,(x,y)=(5,6)$. In that exception $|K|=1$ requires $\rho J=6$ or eight. As $J\ge\rho\ge2$ this forces $\rho=2$. Then (11) is genuine directly. Its twist-one coefficient is $[J+1-K]U_4$ with positive bracket, and the top coefficient is genuine. This finishes $M\ge5$.

### The two small sizes

For $M=4$ the products $E_i^M T_i$ are genuine. For $M=3$ we only need $\rho=2$ and $K=2J-3\ge1$. The factor $E_2^3T_2$ is genuine. At $i=1$ use [the alternating sum identity](../shared-row/Proof.md#3-cancelling-the-alternating-sum), giving
$$
   R_1(K)=[K-1]G(s-1,D+2)+[2J+D]G(s-2,D+2).
$$
We use $[j]T_1\succeq0$ for every positive even length $j$ and $[j]U_2 T_1\succeq0$ for every odd $j\ge D+4$. These suffice since $K-1$ is even and $E_1^3=U_2$.

Here are the verifications of the small-size assertions, taking $D$ odd. At $i>x$ there is no subtraction. At $i=x$ the argument with the last multiplication on $G(i,M-i)$ in [Lemma 2 there](../end-twos/Syzygies.md#3-a-layer-comparison) applies for both sizes. For the string test at $x=i=1$, $T_1\succeq U_2-U_0$, so every positive-order string works.

For $D\ge45$ and $i<x$, use the [exterior classification](../exterior-drops/Proof.md#4-applying-the-classification). At $i>1$ that proof leaves a possible scalar only for odd $i$ and adjacent orders with $x=i+1$ even. Then $M=4$, $i=3$, and $E_i^M$ has odd weights, excluding a scalar. At $i=1$ the only possible loss in $T_1$ belongs to a block
$$
                           U_{R-2}+U_{R+2}-U_R,\qquad R\ge2
$$
with $R$ even. Every odd-order irreducible suffices, covering $E_1^4$ and every even length. The only loss after multiplication by a positive-order irreducible is one scalar if its order equals $R$. The product $[j]U_2$ for odd $j\ge D+4$ supplies three consecutive positive even orders, so an adjacent order supplies this scalar.

For $D\le43$ the [finite test](layers.py) checks $E_i^4 T_i$, $E_2^3T_2$ and the even-length assertion for $T_1$ directly. For the odd bracket lengths, set $Q=U_2 T_1$. Where $Q$ is not already genuine the test checks the nonnegative weights of $Q$ and the sign after multiplication by every required string shorter than the weight list. At greater lengths weight subtraction uses only the weights themselves in the upper half. This applies to $T_1$ too, for which all even lengths below its list size are tested by the same subtraction. This proves all assertions and finishes Theorem 5. $\square$
