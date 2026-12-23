# The sign on negative lines in ordinary Foulkes multiplicities

Research draft of 23 December 2026. Work over $\mathbb C$. This proof and its earlier inputs await independent mathematical review.

## 1. A finite bound for shorter diagrams

Let $b>a$, $\lambda=(A,B,\nu)\vdash ab$, $4\le L=\ell(\lambda)\le a$ and $q=\lambda_3\ge3$. Define
$$
 \begin{gathered}
    S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad p=|\nu|,\\
    r=\#\{j:\nu_j\ge2\},\qquad t=\sum_j(\nu_j-2)_+,\qquad
    E=t+2(q-2),\qquad P=p+2q .
 \end{gathered}
$$
Thus $r$ is the height of the second column of $\nu$, and $t$ counts the boxes of $\nu$ beyond it. Truncate the two leading rows of $\lambda$ to length $q$. The resulting shape $\tau=(q,q,\nu)$ has size $P$ and $E$ boxes beyond column two.

**Theorem 1.** We have $T\ge S$ if
$$
 \boxed{\begin{gathered}
     t<r,\qquad E<L,\\
     B+P\le (L-E)(a-E),\qquad 2B+p\le L(2a-L).
 \end{gathered}}                                                            \tag{1}
$$
The bound is finite, with no condition on the gap $b-a$. It allows arbitrary variation among the parts subject to (1). In particular $B$ can exceed $L^2$ by an unbounded factor. The [previous product test](../binary-distance/Distance.md) required $2(B+P)\le L^2$. Its other advantages include treating tails for which $t\ge r$. The two tests are separate. The [earlier asymptotic result for extra columns](../extra-columns/Extra.md) can cover short diagrams by different means with unspecified constants.

For instance take $a=21$, $b=22$, $L=7$, $q=3$, $\nu=(3,2,2,2,2)$ and $B=55$. We have $E=3$ and $B+P=72=(L-E)(a-E)$. The [ordinary calculation](ordinary.txt) gives
$$
                         S=760670591,\qquad T=783047809 .
$$
An infinite family with $B/(aL)\to1$ and positive source appears in Section 7. The unrestricted conjecture remains open.

Three issues arise in passing beyond $B=L^2/2$. First, in the diagonal calculation the highest weights of some terms are too large. We use the sign from permuting cohomological factors of degree one to eliminate them before estimating weights. Second, the last shear degree can no longer be discarded on weight grounds. The two column counts exclude it. Third, at the auxiliary site degree $L$ some binary strings can end before the weight of interest. We prove monotonicity of a formal series at **all** weights on the affine chart. Only at the actual degrees $a,b$ do we interpret its coefficient as a difference of characters.

## 2. Positive degrees on the invariant row

We use [the arbitrary-lower-rows proof](../binary-all-rows/AllRows.md), denoted by M, and [the product bound](../binary-distance/Distance.md), denoted by D. Our notation for $E,t,r$ above is fixed throughout. Letters used there for resolution orders or numbers of free arguments will have subscripts when needed here.

Assume (1). We have $q\le E<L$ since $E\ge3(q-2)$ and $q\ge3$. For $L\le s\le a$ take $u=a-s$, $k'=b-s$, $1\le i\le\min(s,k')$, $T_i=(u+i)(k'-i)$ and $t_0=ab-p-2B$. Then
$$
       ab-T_i=s(2a-s)+(b-a)(s-i)+i^2>L(2a-L)\ge p+2B .                       \tag{2}
$$
Thus the comparison functional in M, Section 2 is nonnegative on genuine characters and only uses highest weights $w'$ with $|w'-t_0|\le T_i$. The loss of such a weight, defined as $ab-p-T_i-w'$, is at most $2B$.

Recall the [ordered resolution](../binary-diagonal/Diagonal.md#4-an-ordered-description-of-the-sheaves) on $s$ sites, of which $m=s-j$ are symmetric and the last $j$ exterior. On the invariant row $m\ge L$. At resolution order $r_0$ the slot type $\alpha$ is obtained from $\tau$ by adding $r_0$ boxes below the first two rows. Its width is at most $q$. The weight $\gamma$ of this slot representation has $j$ zeros appended. After the diagonal and exterior quotient resolutions the line degrees at the roots are
$$
                              w-\gamma_d,\qquad 1\le d\le s .                  \tag{3}
$$
Here $w\ge0$ is the common twist. Let $v_-$ count the line degrees at most $-2$. Any degree $-1$ already kills the term. Before taking cohomology we sum over the slot weights and project to symmetric tensors on the first $m$ sites and alternating tensors on the last $j$. These projections are exact. The other factors of the diagonal calculation are independent of the ordering of the first $m$ roots, since they come from the binary product, the divisor variables or the binary multiplicity factor in the resolution.

**Lemma 2.** A nonzero projected term must have
$$
     w v_-\le E+r_0\quad(w\ge1),\qquad
                        v_-\le E+r_0+1\quad(w=0).                            \tag{4}
$$

**Proof.** Realize the slot Schur module as an equivariant summand of the tensor product of the exterior powers of $\mathbb C^m$ of orders $\alpha'_h$. This follows by taking the highest component of the column product. The summand and its complement are stable under the diagonal torus and permutation matrices, so the bound can be checked on this larger space, weight by weight with the permutation action retained on their sum.

Use the basis with a subset of labels in each column. At most $E+r_0$ entries occur to the right of column two. Each negative line uses at least $w+2$ copies of its label, hence at least $w$ there. This proves the first assertion.

If $w=0$ and $v_->E+r_0+1$, for each basis element there are two negative labels absent from all columns to the right of the second. Each must occur once in **both** initial columns and nowhere else. Both labels lie among the symmetric sites. Their transposition acts on the column tensor by $(-1)^2=1$, fixing all other entries. Their two line groups are both $H^1(\mathbf P^1,\mathcal O(-2))$, each one dimensional. The transposition acts on their cohomological tensor product by $-1$. Indeed the permutation is the graded interchange on the tensor product of resolutions computing cohomology. Moving the two degree-one elements past intervening elements gives two equal signs in addition to their mutual interchange. No other factor changes.

Consequently the symmetrizer kills this tensor. The transposition can depend on the basis element, since the symmetrizer is unchanged by multiplication by any transposition. This proves (4). $\square$

**Proposition 3.** Every highest weight in strictly positive total degree on the invariant row with incidence has loss greater than $2B$.

**Proof.** Use the indices of [D, Section 3](../binary-distance/Distance.md#3-retaining-the-missing-rows-in-the-diagonal-calculation). At diagonal order $h=0$ put $w=s-i$ and $y=0$. At $h>0$ with exterior quotient order $l$, put $x=h-i-1\ge0$, $w=s-h-l+x$ and $y=h+l-i$. In either case a contributing term in positive degree satisfies
$$
               i\ge s-w-y,\qquad v_-\ge y+r_0+1,\qquad 0\le w\le q-2 .
$$
When $w=0$, (4) gives $y\le E$. When $w\ge1$, it gives
$$
                w+y\le w(y+1)\le E-(w-1)r_0\le E .
$$
Thus $i\ge s-E$ in both cases. By the loss formula D (7), including the order-zero case, half the loss is at least
$$
           q+\binom{y+1}2+i(a-w)-\sum_d(\gamma_d-w-1)_+ .
$$
The sum is at most $P+r_0-v_-\le P-1$. It follows that half the loss exceeds $(L-E)(a-E)-P\ge B$. The section calculation in D requires $a\ge q$ and the comparison functional uses (2). No upper bound on $B$ in terms of $L^2$ has been used. $\square$

## 3. Which shear degrees remain

Let $V=\#\{j:\nu_j\ge3\}$. Since $V\le t<r$, the smallest part at least two is exactly two and
$$
          1\le V\le L-3,\qquad q+V\le E+1\le L .                              \tag{5}
$$
We work at twists $c\ge L$. For $m$ symmetric sites let $N_m^v(c)$ be the transverse type $\nu$ in degree $v>0$ cohomology for the shears adding the first two letters to the transverse letters.

**Lemma 4.** These spaces vanish for $v>V$. Every nonzero space has $m\ge L$.

**Proof.** Use the [shuffle calculation (13)–(14)](../binary-veronese/Veronese.md#4-how-negative-degrees-arise). Its argument works at $c\ge L$ since $c>q$ and the first part at $m>0$ is at least $c$ by the length bound. At $m=0$ the zero partition would give $q\le2$. Thus with $\nu_{L-1}=0$, the shuffle requires
$$
 \begin{gathered}
    1\le v\le L-2,\quad \nu_{v+1}\le h\le\nu_v-1,\quad d_0=h-v,\\
    \rho=(\nu_1-1,\ldots,\nu_v-1,h,\nu_{v+1},\ldots,\nu_{L-2}),\qquad
    |\rho|=p+d_0 .
 \end{gathered}                                                               \tag{6}
$$
A necessary condition is $|\rho|\ge2\ell(\rho)$. Indeed, as in Lemma 4 of the shuffle calculation, a highest polynomial at these sites injects by dehomogenization into the translation-invariant symmetric polynomial functions with transverse shape $\rho$ after the first letter. These functions are generated by polarized power sums on centered points of degrees at least two. Products with $k$ generators have length at most $k$ by the horizontal strip rule.

For $v>V$ an internal drop must go from two to one, with $v=r$ and $h=1$. As $p=L-2+r+t$, this gives $|\rho|=L-1+t<2(L-1)$ and $\ell(\rho)=L-1$. At the last crossing $v=L-2$ one can take $h=0$ or, if there are no ones, also $h=1$. For $h=0$ the size is $r+t<2r$ and the length is $r$. For $h=1$ the size and length are $r+t+1$ and $r+1$, again impossible. The other indices $v\le V$ are internal and have $\ell(\rho)=L-1$, forcing $m\ge L$. $\square$

We recall the exact parts of M used from here on. At each $m$ take the shear cochains in transverse type $\nu$, quotient by their invariants in degree zero, and use good truncation through $V$ with the kernel there. Call this complex $\mathcal A_m(c)$. By Lemma 4 its cohomology is unchanged by truncation. The outer Koszul complex at site count $s$ has terms
$$
       \mathcal A_m(c)\otimes\bigwedge^j U_c,\qquad
        U_c=\operatorname{Sym}^c\mathbb C^2,\qquad m+j=s ,
$$
with exterior degree $-j$. Denote the total complex by $\mathcal T_s(c)$. Filter by increasing lower bounds on $m$. Its first page at total degree $\ell=v-j$ is
$$
             E_m^\ell=N_m^v(c)\otimes\bigwedge^j U_c .
$$
Each offset piece of $N_m^v(c)$ has strings $U_{mc-p-2d_0}$ with $1-v\le d_0\le q-1-v$ and constant multiplicity, as in M (4). This uses $c>q$ and (6). For $L\le s\le a$ take the incidence complex of M, Section 2. For $a<s\le b$ omit incidence and use $c=a$. By Proposition 3 and the [signed reduction](../binary-tableaux/Tableaux.md#4-reducing-the-obstruction-to-one-shear-degree), the functionals on the signed strictly negative cohomology M (5) give a lower bound for $T-S$. There is no error from discarded higher shear degrees.

## 4. The boundary and the incidence estimate

**Cutoffs.** Use [M, Sections 3–6](../binary-all-rows/AllRows.md#3-initial-components-and-transfer-of-the-differential) with $V$ from (5). For leading cycles and boundaries, respectively, the insertion thresholds of M (10) are
$$
        K_Z=q,\qquad K_D=q+\min(m-L,V-v+1).
$$
These follow from the offset bounds and $m\ge L$. Nonzero boundaries require $m\ge L+1$. In particular $K\le m$, $K+v\le L+1$ for both thresholds, and $K_D\ge q+1$ at nonzero boundaries. These conditions give the affine cutoff comparison M (12), using $K+j-2\le L$ when $j\le v+1$ and $q+j-1\le L$ there. For the finite primitive comparison,
$$
        (m-j)c-p-2d_0\ge(L-v-1)L-P+2v+2\ge L-2q+2\ge0 .
$$
Indeed $P\le Lq$, $v\le L-q$ and $L\ge3(q-2)+1$. Equality in the degree allowance still permits homogenization. Thus the degree recurrence M (13) and the boundary filtration M (14) apply. We list the required estimates after incidence, since estimates using $2B\le L^2$ would be insufficient.

**First page.** In the [word filtration (19)–(20)](../binary-veronese/Veronese.md#6-divisors-of-a-form-with-a-repeated-root) at an offset $d_0$, a positive incidence degree requires a line degree $e\le-2$. We have $e\ge m(s-i)-p-2d_0$ by the word calculation and $p+2d_0\le mq$, so $i>s-q$. Its corrected loss is at least
$$
 \begin{aligned}
   j(j-1)+2d_0+2i(u+i)+2e+2
         &\ge 2i(u+i)-2p-2d_0+2\\
         &> 2(L-E)(a-E)-2P\ge2B .
 \end{aligned}
$$
This excludes positive incidence degrees on every first-page term in the required interval.

**Boundary.** For the leading boundary $D_m^0$ of M take any factor of its filtration. Write $K=K_D$. The labels of M (14), using $t'$ for the number taken out of the exterior power, are
$$
 \begin{gathered}
 M_0=m+t',\qquad k=K+t',\qquad j'=v-t',\qquad s=m+v=M_0+j',\\
 w_0=d_0+\sigma,\qquad 0\le t'\le v,\qquad
      2\sigma\le2t'(K-1)+t'(t'+1),\qquad \sigma\le t'L .
 \end{gathered}
$$
The module is $U_{M_0c-p-2w_0-kj'}\otimes\bigwedge^{j'} U_{c-k}$. Its section degrees for $c\ge s$ are nonnegative by the primitive allowance and $\sigma\le t'L$, with the constant convention at $j'=0$. As $K\ge q+1$, the initial line degree in the [simultaneous resolution](../binary-incidence/Incidence.md#3-eliminating-the-free-factor) is at least
$$
 M_0(k-1)-p-2w_0\ge m(K-1)-Lq+2v+2+t'(m-K)>0 .
$$
As in M, Section 7, the middle twist is at least $i+1-k\ge-(s-i)$. Positive incidence degree therefore requires a resolution index $z$ with
$$
       y=M_0-z\le k-2,\qquad i\ge z\ge m-K+2\ge s-E ,
$$
where the last inequality uses $K\le q+V-v+1$ and (5). The signed loss contains
$$
             F=i(2u+i-2k+3+2y)\ge z(2u+M_0+y-2k+3)
$$
since $M_0\ge k$. For nonnegative line degree, as in D (12), half the loss is at least
$$
          1-v+z(m-K+2+u)\ge1-v+(s-E)(a-E)>B
$$
by $s\ge L+1+v$. Line degree $-1$ gives no cohomology.

For line degree at most $-2$ the corrected loss is
$$
       -2(p+w_0)+(s-y)^2+z-j'+2(j'+1)y+2+F+2M_0(k-2).
$$
Here $F+2M_0(k-2)\ge 2uz+M_0^2-M_0+y(2k-3-y)$. Subtracting $M_0$ from the terms between $-2(p+w_0)$ and $F$ gives
$$
               (z+j')^2-j'+(2j'+1)y+2>z^2 .
$$
Also $M_0^2-2\sigma\ge m^2$, and $m=s-v\ge s-E$. Hence the loss is greater than
$$
      m^2+z^2+2uz-2P\ \ge\ 2(s-E)(a-E)-2P\ \ge\ 2B .
$$
This proves the required vanishing on $D_m^0$.

**The rank comparison.** The [prefix argument of M, Section 7](../binary-all-rows/AllRows.md#7-the-boundary-after-incidence) gives M (16). Indeed projection to the initial incidence term embeds the leading boundary in degree zero after incidence into incidence degree zero cohomology of $D_m^0$. The two vanishings just proved allow the ranks and first-page terms to be bounded using Euler characters. The common-root identity needs only the section degrees already checked. With
$$
 \begin{aligned}
 R_s(c)&=\sum_{\ell<0}(-1)^{\ell+1}[H^\ell(\mathcal T_s(c))],\\
 P(n,c)&=[U_{nc-p-2B}]\sum_{s\le n}R_s(c)\operatorname{Sym}^{n-s}U_c ,
 \end{aligned}
$$
we obtain
$$
                         T-S\ge P(b,a)-P(a,b).                                \tag{7}
$$
We only use $P(n,c)$ for the two displayed pairs. The integer $P$ in (1) is distinct from this function.

## 5. A formal monotonicity statement at every weight

For the finite complex, record a binary string $U_{sc-p-2w}$ by $y^s x^w$. Write $N^v$ for the resulting series of $N_m^v(c)$ summed over $m$, independent of $c$ by the offset description. Let $b^\ell(c)$ encode $H^\ell(\mathcal T_s(c))$ over all $s$. Set
$$
 \begin{gathered}
       G_c=\prod_{i=0}^c(1-yx^i)^{-1},\\
       \mathcal P_c=-\sum_{v=1}^V(-1)^v N^v+
                             G_c\sum_{\ell=0}^V(-1)^\ell b^\ell(c).
 \end{gathered}                                                               \tag{8}
$$
Second weights may be negative. At each fixed site count all the Hilbert series we use have finite coefficients and a lower bound on their second weights.

The series in (8) uses just the first endpoint of each string in the nonnegative cohomology. For a finite string the character in second weights, after multiplication by $1-x$, is $x^w-x^{sc-p-w+1}$. At $c=L$ and $B$ large it is essential to distinguish these operations. We prove the property needed of (8) without interpreting it as a finite character at the auxiliary degree.

**Proposition 5.** For every $c\ge L$ the series $(1-y)\mathcal P_c$ has nonnegative coefficients at every second weight.

**Proof.** Take the direct limit of the complexes $\mathcal A_m$ by all first coordinates as in [M, Section 5](../binary-all-rows/AllRows.md#5-restriction-to-a-bound-on-the-free-degrees). This sets the first coordinate to one. Let $\mathcal A$ be the sum of these limits over $m$. It is a complex over
$$
                     R=\mathbb C[z_0,\ldots,z_c],
$$
where $z_i$ adjoins a pure binary site with second monomial of degree $i$ on the chart. Its bidegree is $(1,i)$. The differential commutes with simultaneous infinitesimal translation $\partial$, and
$$
        \partial(z_i f)=z_i\partial f+i z_{i-1}f,\qquad \partial z_0=0 .
$$
The correction term at $i=0$ is zero. We have $H^{\le0}(\mathcal A)=0$ by the quotient by invariants and exactness of direct limits. Use the Koszul complex on $z_0,\ldots,z_c$ with coefficients in $\mathcal A$, with the shear differential as well. This is precisely the affine complex $\mathcal T_s[c]$ of M summed over $s$. Write $h^\ell$ for the full bigraded Hilbert series of its cohomology.

On this affine cohomology $\partial$ is surjective at $\ell\ge-1$. To see the point at $-1$, filter by the number of symmetric sites. By M, Lemma 4 the leading cycles are the intersections of the unrestricted leading cycles with the free degree cutoff. On them $\partial$ is onto by the translation argument of M, Section 5, since $j\le v+1$ and the threshold is $K_Z=q$. Each associated graded of cohomology is a quotient of such a space by a translation-stable subspace. This gives surjectivity on it and then on cohomology by the finite filtration at each $s$. At degree $-1$ no identification of leading boundaries with unrestricted intersections is needed. For $\ell\ge0$ the primitive comparison M, Proposition 5 now gives
$$
                         (1-x)h^\ell=b^\ell(c).
$$
On the first page of the affine cutoff the symmetric part at $v$ contributes $N^v/(1-x)$, since every offset factor is a copy of a polynomial ring in the cluster coordinate. The alternating exterior sum is $1/G_c$. Taking Euler characteristics gives
$$
       \sum_\ell (-1)^\ell h^\ell=\frac{\sum_v(-1)^vN^v}{(1-x)G_c},
       \qquad
       \mathcal P_c=(1-x)G_c\sum_{\ell<0}(-1)^{\ell+1}h^\ell .                 \tag{9}
$$

Use the [free complex construction for the affine chart](../binary-syzygies/Syzygies.md#5-a-free-complex-on-the-remaining-variables) with these $c+1$ variables. We detail the translation issue because (9) has alternating signs. There is a bounded free complex $\mathcal F$ representing $\mathcal A$ over $R$ whose generators in degree $\ell$ have series $h^\ell$. Start with $R$ tensored with the exterior algebra on the variables and with $\mathcal A$, using the Koszul differential on the differences of the two variable actions, together with the differential of $\mathcal A$. This resolves $\mathcal A$ by translation of the polynomial variables by the commuting actions on $\mathcal A$. Modulo the variables of $R$ one obtains the affine cutoff complex up to signs. Choose homogeneous representatives of its cohomology and the first members of contractible pairs. Lift them and use the actual differentials of the lifted first members to complete the pairs. They form a free basis since the changes involving positive polynomial degree strictly decrease generator site count. Quotienting by the contractible subcomplex gives $\mathcal F$.

The original diagonal translation operator commutes with the differential. To pass it to the quotient, lift by a graded $R$-linear chain section, apply translation and project. Such a section is obtained from a graded section $s_0$ by subtracting $h(ds_0-s_0d)$ with $h$ a contraction of the pairs. The resulting operator on $\mathcal F$ satisfies the displayed derivation rule, commutes with its differential and induces the natural translation on generators modulo the variables.

In particular $\partial$ is onto on $\mathcal F^{-1}$ at each site count. Filter by increasing generator site count. On a quotient translation is the sum of its action on the degree $-1$ generators and its action on the polynomial factor. The first is onto as shown above. The second is locally nilpotent. Successive lifts on the first factor correct the error on the second, terminating by nilpotence. The finite filtration at each site count gives the assertion, with lifts increasing second weight by one.

Let $Z=\operatorname{im}(\mathcal F^{-1}\to\mathcal F^0)$. The negative terms resolve $Z$ since $\mathcal A$ has zero negative cohomology. Multiplication by $z_0$ is injective on $Z$ because it is contained in a free module. Translation is onto on $Z$ and on $Z/z_0Z$, by the surjectivity just proved and $\partial z_0=0$. Therefore (9) gives
$$
 \begin{aligned}
  (1-y)\mathcal P_c
      &=(1-y)(1-x)\operatorname{Hilb}(Z)\\
      &=(1-x)\operatorname{Hilb}(Z/z_0Z)
        =\operatorname{Hilb}\big(\ker(\partial:Z/z_0Z\to Z/z_0Z)\big).
 \end{aligned}                                                                \tag{10}
$$
This proves the proposition. $\square$

The argument for (10) uses the leading cycle comparison through degree $-1$ and the primitive comparison in degrees at least zero. It does not require a description of all negative cohomology by a list of independent families.

## 6. Returning to the two ordinary multiplicities

For $(n,c)=(a,b),(b,a)$ we have
$$
                         P(n,c)=[y^nx^B]\mathcal P_c .                         \tag{11}
$$
Indeed express the signed negative part as the nonnegative part minus the Euler character of the entire finite complex as in [M, Section 8](../binary-all-rows/AllRows.md#8-the-ordinary-comparison). The exterior and symmetric powers cancel in the full Euler term, leaving the vertical cohomologies alone. For every string on the first page, and hence in cohomology, the first exponent is at most $q-1-v+jc$, so
$$
                     sc-p-w+1\ge Lc-p-q+v+2>B .
$$
Here $c\ge a$ and $B+P\le(L-E)(a-E)\le La$. The same bound applies with $j=0$ to the vertical term. The required highest weight $ab-p-2B$ is nonnegative by (2). Thus the second endpoints do not occur in this coefficient, proving (11).

For $\ell\ge0$ the cutoff recurrence of M reads
$$
                    b^\ell(c+1)=b^\ell(c)+yx^{c+1}b^{\ell+1}(c).
$$
Expanding from $L$ to $c$ as in M (18) gives a formula for $\mathcal P_c-\mathcal P_L$. A multiset of parts from $0$ through $c$ with $z>0$ distinct sizes above $L$ occurs with weight $\binom{z-1}{\ell}$ after removing the factor $b^\ell(L)$, by alternating the choices of at most $\ell$ of the $z$ distinct sizes. If $z=0$ the difference gives zero. Thus by (7), (10) at $c=L$, and (11) at $c=a,b$,
$$
 T-S\ \ge\
 [x^B]\sum_{\ell=0}^V\sum_{s=L}^b ([y^s]b^\ell(L))
       \left(F_{\ell+1,L+1}(b-s,a)-F_{\ell+1,L+1}(a-s,b)\right)\ \ge\ 0 ,
$$
where $F$ is the [marked rectangle polynomial](../binary-jets/Jets.md#1-the-comparison). For $s\le a$ the comparison there uses $a-(a-s)=s\ge L$. For $s>a$ the subtracted polynomial is zero. This proves Theorem 1. $\square$

## 7. A positive family on the scale of the product of height and degree

For any integer $n\ge6$ take
$$
 \begin{gathered}
    L=2n^2,\quad a=2n^3,\quad b>a,\quad q=2n+2,\qquad
    \nu=(q,2^{L-3}),\\
    d=L-8n,\qquad B=q+ad,\qquad A=ab-p-B .
 \end{gathered}                                                               \tag{12}
$$
Then $T\ge S>0$. Indeed $r=L-2$, $t=2n$, $E=6n$, $P=2L+6n$ and
$$
 \begin{aligned}
      (L-E)(a-E)-B-P&=2na-6nL+36n^2-q-P>0,\\
                  L(2a-L)-2B-p&=16na-L^2-P>0 .
 \end{aligned}
$$
This verifies the shape and (1). To see positivity, on $a$ columns let $X_i$ denote the first letter, let $H_j$ be the sum of squares of leading $j$-row minors padded by $X_i^2$ at each unused site, and let $F$ be the sum over perfect matchings of the products of the squared two-row minors of their pairs. All are symmetric highest polynomials of degree two in each site and are positive at real Vandermonde columns with distinct parameters. Thus
$$
              H_L H_3^n F^d\left(\prod_i X_i\right)^{b-q-2d}
$$
is nonzero. The first factors give $q$ in rows two and three and two in each lower row. Each matching adds $a$ to row two, and the padding exponent is nonnegative. This proves the asserted positivity.

We have $B/(aL)\to1$ and $B/L^2\sim n$. The height restriction of the preceding product test fails by an unbounded factor. In this example $p/a\to0$, so the [earlier near-linear area result](../nearly-linear/Margin.md#1-a-bound-approaching-the-smaller-degree) also applies asymptotically. The point of (1) here is the explicit finite range and the removal of the square-root height requirement in this argument. We make no assertion of priority.
