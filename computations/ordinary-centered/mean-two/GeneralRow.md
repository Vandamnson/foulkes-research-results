# Ordinary Foulkes for tails of mean below two

Research draft in characteristic zero, relying on earlier project proofs and exact checks. Work over the complex numbers.

## 1. Statement and notation

Let $\lambda=(A,B,\nu)\vdash ab$, $A\ge B\ge\nu_1$, $a\le b$, and put $m=\ell(\nu)$, $p=|\nu|$.

**Theorem.** Suppose $p<2m$. Then
$$
                      [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a].                \tag{1}
$$
There is no restriction on any row or the gap. At $p=2m$ our calculation below still gives a comparison away from the adjacent gap and equal leading rows when $m\ge\nu_1$.

The cases $q=\nu_1\le4$ are covered by [the width-four theorem](../four-threes/Proof.md). Take $q\ge5$. We include the boundary $p=2m$ when $m\ge q$. Use the integers
$$
        \rho=\nu-(1^m),\quad R=|\rho|=p-m,\quad
        \delta=m-R,\quad L=m+2.
$$
Thus $m\ge R\ge q-1$. If $N=\sum_i(\nu_i-2)_+$ and $f$ counts the ones, then $\delta=f-N$. In particular $f\ge N\ge q-2$.

Use binary characters $U_i=\operatorname{Sym}^i\mathbb C^2$, $[j]=U_{j-1}$ for $j>0$, $[-j]=-[j]$, $[0]=0$, $G(v,t)=\operatorname{Sym}^t U_v$ and $E_i^M=\bigwedge^i U_{M-1}=G(i,M-i)$. Use zero for negative Gaussian arguments and $\succeq$ for the order by nonnegative multiplicities.

Let $K_{n,c}$ be the sum of $[s_{(A',B',\nu)}]h_n[h_c]\,U_{A'-B'}$ over $A'\ge B'\ge q$ with $A'+B'=nc-p$. In the [occupied construction](../occupied-splitting/Proof.md#2-separating-the-pure-sites) this is the transverse $\nu$ multiplicity in the joint kernel of the shears adding binary letters to transverse letters on $n$ symmetric sites of degree $c$. Write $P_{s,c}$ for its image at $n=s$ after projecting onto terms with every site using transverse letters. Set
$$
           Y_{n,c}=\sum_{s=L}^{\min(p,n)} G(c,n-s)P_{s,c}.
$$
If $a<L$, the source in (1) vanishes by Pieri. Otherwise $a\ge L$. We take $b>a$ as the diagonal is equality.

In Sections 2–5 fix $s=m+1+r$ with $1\le r\le R-1$, so $L\le s\le p$. The hypotheses for those sections are
$$
     q\ge5,\qquad m\ge R\ge q-1,\qquad m+r\ge q+1 .                            \tag{2}
$$
In particular when $m=R=q-1$, they still apply except at $r=1$. This extra case will matter for shifting the number of ones.

## 2. A single shuffle and the small degrees

Use the occupied shear complex of [the free-site calculation, Section 3](../occupied-splitting/Proof.md#3-a-complex-on-the-product-of-the-binary-lines). We recall its terms on $(\mathbf P^1)^s$. In shear cochain degree $u$ take the transverse $\nu$ multiplicity in
$$
   \mathcal O(c-d_1,\dots,c-d_s)\otimes
    \bigotimes_{i=1}^s \operatorname{Sym}^{d_i}X
         \otimes\bigwedge^u(U_1^*\otimes X),
       \qquad d_i\ge1,\quad \sum_i d_i+u=p .
$$

Here $X$ denotes the transverse space. Use symmetric site invariants in the hypercohomology, denoted $\mathcal H^j_c$. At $c<0$ it vanishes below degree $s$ by line cohomology. At zero vanishing holds everywhere since $p\le2m<2s$. For $c\ge1$ let $l$ count sites of degree one and $k$ sites with $d_i\ge c+2$. By [the elementary degree count](../occupied-splitting/Proof.md#31-arbitrary-width-in-family-3) a contribution needs
$$
            p\ge 2s-l+ck+u,\qquad m\le c+s-l+u.
$$
The second inequality uses the Cauchy bound of $c$ rows on the $l$ single sites. Hence $c(1-k)\ge m+s-p=\delta+r+1\ge2$. Only sections contribute and everything vanishes at one.

For $c\ge2$ resolve the occupied quotient by the outer Koszul complex on pure binary generators. Column $-j$ before shear cochains is
$$
           \bigwedge^j U_c\otimes\operatorname{Sym}^{s-j}
                       (\operatorname{Sym}^c(U_1\oplus X)).
$$
Take out the subcomplex of shear kernels in cochain degree zero. We now determine the positive shear cohomology in the quotient. At $n=s-j$ the outer bound is $n\ge s-c-1=m+r-c$.

By the [shuffle formula](../neighboring-tails/Proof.md#31-shuffles-at-a-fixed-inner-degree), before applying the shuffle the full partition must be
$$
  (\nu_1-2,\ldots,\nu_i-2,h_1,
       \nu_{i+1}-1,\ldots,\nu_t-1,h_2,\nu_{t+1},\ldots,\nu_m)
       \qquad(0\le i\le t\le m,\ i+t>0).
$$
At $n=0$ the cochain factor alone cannot supply width $q$. At $t<m$, deleting the first part leaves $m+1$ rows with at least $f$ ones, since a cut within the final ones would violate the partition condition. Their size is at most $p+q-2$ for $i=0$ and at most $p+q-4$ for $i>0$. Both are less than $2(m+1)+f$. This contradicts the [centered necessary condition](../third-width-transfer/Proof.md#4-positive-shear-cohomology), requiring at least two boxes per row and one extra per part of size one.

At $t=m$ one has $h_2=0$. If $i>0$ then the first row is $q-2$, so $c\le q-2$ and $nc=R+h_1-i\le R+q-3$. But for $2\le c\le q-2$,
$$
                  nc-R\ge c(m+r-c)-R\ge q-2.                               \tag{3}
$$
Indeed the lower bound is concave and at the two endpoints it is at least $m+2r-4\ge q-2$ and $(q-3)(m+r)-(q-2)^2+r\ge2q-6$, respectively. This excludes $i>0$.

Thus the sole possible positive shear row is at $t=m$, from shape $(nc-R,\rho)$, giving binary character $U_{nc+\delta}$ per copy. Denote the full highest multiplicity space by $I_n^{(c)}$, zero for illegal shapes. When $c\ge q-1$ this row description applies for every $n$, without any lower bound from $s$.

As a first consequence, the same centered condition eliminates all but $(t,h)=(m,0)$ from the list in [the correction criterion](../hook-classification/Proof.md#2-the-criterion-at-every-gap). We have $q\le L-1$. Proposition 3 of that calculation gives
$$
                    K_{b,a}-K_{a,b}\succeq Y_{b,a}-Y_{a,b}.                   \tag{4}
$$
This step puts no generation hypothesis on the occupied modules.

## 3. Why the cap does not affect the surviving increments

Let $I_n$ be the highest space of type $\rho$ in the symmetric polynomials on $n$ centered points, with $I_0=0$. Set
$$
                        e_M=\dim I_M-\dim I_{M-1}.
$$
Dehomogenizing the first letter identifies $I_n^{(c)}$ with the subspace of $I_n$ having degree at most $c$ on every site, using the translation-invariant representatives on independent points. The missing highest equations are precisely translation invariance, as in [the centered calculation](../third-width-transfer/Proof.md#4-positive-shear-cohomology). Homogenization is inverse on this capped subspace. A single site's degree cannot exceed $\rho_1=q-1$ by Pieri, so the subspace is all of $I_n$ at $c\ge q-1$.

Averaging after adjoining an unused site injects $I_{n-1}$ into $I_n$. Indeed on each monomial orbit this map gives a nonzero multiple of the orbit with one further empty site. In particular it reflects the site cap, so the induced map
$$
           I_M^{(c)}/I_{M-1}^{(c)}\longrightarrow I_M/I_{M-1}
$$
is injective. Products of the first letter at every site give ordinary inclusions on increasing $c$. In particular $e_M\ge0$.

For $M\ge s-c$, $2\le c$, we claim
$$
                   \dim I_M^{(c)}-\dim I_{M-1}^{(c)}=e_M,\qquad M\ge1 .     \tag{5}
$$
Only $c\le q-2$ needs proof. Put $A_c=\sum_{d=1}^c h_d(X)$ and $D(X)=\prod_{x\in X}(1-x)$. For $n=M,M-1$, (3) holds and the first-letter Weyl extraction gives
$$
             \dim I_n^{(c)}=[s_\rho]D(X)\sum_{j=0}^n h_j[A_c].                \tag{6}
$$
Indeed after setting the first letter equal to one, $j$ is the number of occupied sites in this one-letter extraction and $D(X)$ supplies the roots between the initial and other letters. The first exponent is recovered by total degree. When $nc-R=q-2=\rho_1-1$, the requested exponent of the first letter in the alternant equals that of the second, so both sides are zero. The same formula with $A_\infty$ holds for $\dim I_n$ by taking the cap large. It holds also at $n=0$, as $\rho$ is not a column. Subtraction leaves just $h_M[A_c]$ in (6). A discarded site in $h_M[A_\infty]$ would require degree at least $M+c\ge s>R$. This proves (5). The uncapped formula also gives $e_M=0$ for $M>R$, and $I_1=0$.

## 4. Several repeated-root modules in different degrees

Take out the subcomplex of shear kernels as in Section 2 and take shear cohomology first on its quotient. The only row is at height $m$ and has multiplicity spaces $I_n^{(c)}$. The upper binary parts of the two multiplication actions are the maps just described, by adjoining a site or increasing $c$. This follows from the [maximal first-letter slice](../third-width-transfer/Proof.md#4-positive-shear-cohomology). In each full summand with tail $\rho$ the maximal first-letter slice is $\mathbf S_\rho$ on the remaining letters. Its cochains of maximal first-letter weight use only duals of shears from the second binary letter. The two multiplications by highest generators preserve this slice, respect its complexes and act on the multiplicity spaces by the corresponding highest polynomial maps. Since the output binary string $U_{nc+\delta}$ has additive top index under each multiplication, these are ordinary binary multiplication along the strings.

For $e_M>0$ put
$$
              J=J_M=s-M\ge r+1,\qquad k_M=M-r.
$$
Choose lifts of a basis of $I_M/I_{M-1}$ already in $I_M^{(J)}$, possible by (5). At every $c\ge J$ these give a complement to $I_{M-1}^{(c)}$ in $I_M^{(c)}$. At fixed $c$ decompose the shear row on $n_0\le n\le s$, $n_0=\max(0,s-c-1)$, into the chains with these starting vectors for $M>n_0$ and the chain on $I_{n_0}^{(c)}$ at the left end. A chain starting at $M$ contributes outer homology only in column $-J$, with character
$$
                       B_{M,c}=G(J,c-J)U_{Mc+\delta-J}.                     \tag{7}
$$
Use zero when $J>c$. In particular when $n_0>0$ the leftmost chain contributes zero since $s-n_0=c+1$.

For (7), use the exterior evaluation sequence of order $J$ on the binary line for $U_c\mathcal O\to\mathcal O(c)$ and twist by $Mc+\delta$. All terms have nonnegative twist. The evaluation kernel is $U_{c-1}\mathcal O(-1)$, with $J$th exterior power zero for $J>c$. For $J\le c$ its twist by $Mc+\delta$ has no higher cohomology. This proves (7).

The rows (7) are compatible with multiplication by the symmetric multilinear binary forms $U_s$ increasing $c$. Indeed the chosen vectors for a starting $M$ persist at every $c\ge J$ and every $n\ge M$. In the evaluation kernel the $J$ alternating points have a bracket with the fixed point $x$ apiece and the Vandermonde among themselves. Dividing out those factors gives sections on $\mathbf P^1\times\mathbf P^J$. A pure power of a linear form in $U_s$ multiplies by its value at each of the $J$ points and its $M$th power at $x$, by the top-string action. These powers span, so the graded module $B_M=\bigoplus_{c\ge1}B_{M,c}$ over $\mathcal R=\operatorname{Sym}(U_s)$ uses the map $(x,W)\mapsto x^M W$ to $\mathbf P^s$, as in [the evaluation calculation](../binary-tableaux/Tableaux.md#5-outer-cohomology-of-the-retained-term).

The quotient term (7) occurs in total degree $m-J=k_M-1$. These degrees distinguish the different $M$. The shear-kernel subcomplex lies in nonpositive degrees and has image $P_{s,c}$ in degree-zero occupied cohomology. Its long exact sequence thus gives, in degrees below $s$ on summing over $c\ge1$,

$$
 \begin{aligned}
   \mathcal H^{k_M-1}&=e_M B_M &&(M>r+1),\\
   0\longrightarrow P_s&\longrightarrow \mathcal H^0
             \longrightarrow e_{r+1}B_{r+1}\longrightarrow0,
       \qquad P_s=\bigoplus_{c\ge1}P_{s,c}.                                  \tag{8}
 \end{aligned}
$$
There are no other positive groups. Zero coefficients may be omitted everywhere.

## 5. Why the relations separate

Use $\operatorname{Tor}$ over $\mathcal R$ against its residue field, with internal grading by $c$. The [line calculation for a repeated root](../shared-row/Proof.md#22-koszul-homology-of-the-repeated-root-module) gives the two possible graded pieces of $\operatorname{Tor}_i B_M$:
$$
 \begin{array}{c|c}
    \text{degree}&\text{character}\\ \hline
    J+i&E_i^M[\max(0,b_i)]\\
    J+i+1&E_{i+1}^M[\max(0,-b_{i+1})]
 \end{array}
 \quad
             b_i=(M-i)(J+1)-R-r.                                            \tag{9}
$$
Indeed over the fixed point line the module has generator degree $J$ and twist $MJ+\delta-J\ge0$ on the symmetric algebra of $U_J\mathcal O(M)$. The kernel of $U_s\mathcal O\to U_J\mathcal O(M)$ is $U_{M-1}\mathcal O(-J-1)$. In each internal degree the sheaf Koszul homology lies in just one homological index. Its two line cohomology groups give (9), since $MJ+\delta-J+1-i(J+1)=b_i$.

At fixed internal degree $g$, apply the Koszul complex of $U_s$ to the sheaf complex of Section 2. The total is acyclic because this linear system is base-point free. Indeed a linear form nonzero at all $s$ points gives a product section nonvanishing there. As in [the occupied Koszul proof](../shared-row/Proof.md#23-where-the-relations-occur), column $-i$ uses twist $g-i$, $0\le i\le s+1$. Taking hypercohomology first, page two below height $s$ has the Tor groups of (8) in these columns. Rows at height at least $s$ can come only from negative twists and are absent if $g>s$.

**There are no differentials between the positive rows in (8).** In fact fix $g=s-h$. At height $M-r-1$ the first line of (9) has total degree $h-r-1$ and requires
$$
                           h(J_M+1)-R-r>0 .
$$
The second has total degree $h-r$ and requires the strict reverse inequality. A differential raises total degree one and strictly decreases height. Hence it could only go from a first line at $M$ to a second line at $M'<M$. But $h>0$ and $J_{M'}>J_M$, precluding that sign change.

A term $\operatorname{Tor}_i B_M$ with $i\ge k_M\ge2$ cannot be hit from height at least $s$, since that would require traveling at least $s-k_M+2$ columns from column $-(s+1)$ or further right. Its only outgoing map is to the bottom on page $k_M$, moving $k_M$ columns right. Thus this map into the surviving bottom quotient is injective by acyclicity. At strictly negative columns of the bottom row these maps exhaust the row, since any other incoming map must start at height at least $s$ and can only reach column zero.

Consequently for positive homological indices $j$, as graded characters,
$$
  \operatorname{Tor}_j\mathcal H^0=\sum_{M>r+1}e_M\operatorname{Tor}_{k_M+j}B_M.
$$
At $j=0$ add a genuine remainder supported in degrees $2$ through $s$, since any remaining generator is hit from height at least $s$. To pass to $P_s$ subtract $e_{r+1}B_{r+1}$ at the level of Hilbert series. Its generators in (9) are in degrees at most $J_{r+1}+1=s-r$, and in fact only $s-r-1$ since $b_1=rm-R\ge0$ for $M=r+1$. They must be covered by the remainder since the surjection in (8) induces a surjection of generators and all $\operatorname{Tor}_{k_M}B_M$ have degrees at least $s-r$. Thus a genuine remainder $F_{s,g}$, $2\le g\le s$, persists. Also $P_s$ is generated in degrees at most $s$, since $\operatorname{Tor}_1 B_{r+1}$ and the generators of $\mathcal H^0$ have this bound.

Using the Koszul Euler identity gives
$$
  P_{s,c}=\sum_{g=2}^s F_{s,g}\,G(s,c-g)+
  \sum_{M>r} e_M \sum_{i\ge k_M}(-1)^{i-k_M}
                      \sum_g(\operatorname{Tor}_i B_M)_g\,G(s,c-g).           \tag{10}
$$
For each $M>r$ write $K_M=rJ_M-R$. Combining (9) at consecutive indices gives the inner double sum in (10) as
$$
 [\max(K_M,0)]E_r^M G(s,c-s+r)
 +\sum_{h=0}^{r-1}(-1)^{r-h}[h(J_M+1)-R-r] E_h^M G(s,c-s+h).                 \tag{11}
$$
Indeed $h=M-i$ in the first line of (9), and the second line at $i-1$ is absent at $i=k_M$.

## 6. The first positive twist

At fixed $\rho,r$ vary $m$ by changing only the number of ones. Define a genuine character
$$
 W_r(m)=F_{s,s-1}+
               \mathbf1_{r=1}\sum_{M>1} e_M E_1^M [\max(K_M,0)].             \tag{12}
$$
For $r=1$ this is the entire coefficient of $G(s,c-s+1)$ in (10). For $r\ge2$ the relations are kept separate. We claim that whenever $\delta\ge2$,
$$
                          (U_2-U_0)W_r(m)\succeq0 .                         \tag{13}
$$

Let $V_r(m)$ be the coefficient of $G(s,c-s+1)$ in the **occupied Euler character** at large $c$, expanded with shifts $G(s,c-g)$ for $0\le g\le s$. These shifts are independent as functions of sufficiently large $c$, as follows by expanding the Gaussian product in the $s+1$ distinct powers of $z^c$ and using the Vandermonde matrix in $z^{2g}$. By (8) this character is
$$
           P_{s,c}+\sum_{M>r}(-1)^{k_M-1}e_M B_{M,c}.
$$
In the numerator of (10), all Tor indices at least $k_M$ now cancel. The surviving indices below $k_M$ have degrees at most $J_M+k_M=s-r$. At $r=1$ the only one reaching $s-1$ is the second line of (9) at $i=k_M-1$, with positive sign. This proves
$$
 W_r(m)=V_r(m)+\mathbf1_{r=1}
               \sum_{M>1}e_M E_1^M [J_M-R].                                \tag{14}
$$

The [moving-pole calculation](../neighboring-tails/Proof.md#4-three-twists-and-the-shift-identity) applies verbatim to $V_r$. Indeed the conjugate partition is $(m,\ell(\rho),\theta)$ with $|\theta|=N\le m$, and $s=m+1+r\ge m+2$. Its formula (10) for the Euler character at large $c$ reads
$$
          V_r(m)=[u^s](Y_1-U_sY_0).
$$
The computation of the poles uses only these bounds and the large-$c$ Euler identity. Thus $V_r(m)$ is a combination of $z^m,z^{-m}$ with coefficients independent of $m$. The same holds for (14), since $e_M$ is independent of $m$ and $J_M=m+1+r-M$. Therefore
$$
                  (U_2-U_0)W_r(m)=W_r(m-2)+W_r(m+2) .                       \tag{15}
$$
When $\delta\ge2$ both shifted values satisfy (2) except possibly for $r=1$, $\delta=2$, $R=q-1$, $\rho=(q-1)$. Thus (12) proves (13) except in this single case.

### 6.1. The hook at the lower endpoint

For $\rho=(R)=(q-1)$ and $r=1$ we show directly that $W_1(m)$ for $m\ge q$ is a two-power expression extending to a genuine value at $m=q-1$. We have $s=m+2$ and $P_{s,c}=K_{s,c}$ at large $c$. This follows for instance from the [exact correction formula](../third-width-transfer/Proof.md#5-the-exact-formula), since no starting site $M\ge2$ can have $s-M\ge m+1$. Moreover $W_1(m)$ is the entire coefficient at shift $s-1$ in (10).

Remove a determinant from the length-$s$ label. In the $s$-slot model this replaces the symmetric sites of degree $c$ by alternating sites of degree $c-1$, and the label becomes $(A'-1,B'-1,R)$ in the notation of $K_{s,c}$. Indeed all polynomials of the prescribed highest type are divisible by the determinant, which changes the permutation sign and subtracts one from every site and letter degree. Hence for large $c$,
$$
  P_{s,c}=[x^R](1-xU_1+x^2)
       \bigwedge^s\left(\sum_{j=0}^R x^j U_{c-1-j}\right).                    \tag{16}
$$
To see that the Euler extraction has no extraneous shuffle, in three letters a positive shuffle would require the first part $R-2$ or the second part $R-1$. The former is excluded at large $c$. The latter leaves at most $2R-2$ letters outside the first coordinate. But $s$ distinct monomials require at least $2s-4\ge2R$ such letters since at most one costs zero and two cost one.

Let $H_t=\bigoplus_{j\ge t}\operatorname{Sym}^j\mathbb C^2$ graded by ordinary degree, and $\mathcal D(x)=1-xU_1+x^2$. Continue (16) at $c=-1,-2$ in $z^c$. At $c=-1-t$, $t=0,1$, the string $U_{c-1-j}$ becomes $-U_{t+j}$ by the bracket convention. The exterior power thus becomes $(-1)^s$ times a symmetric power, also directly by the Adams-operation formula. At this twist $G(s,c-g)=(-1)^sG(s,g+t-s)$. Consequently
$$
 W_1(m)=
    \left(\mathcal D\,\operatorname{Sym}^s H_1\right)_{s+R}
             - U_s\left(\mathcal D\,\operatorname{Sym}^s H_0\right)_R.        \tag{17}
$$

For $s\ge R+2$ the first term of (17) is a combination of $z^s,z^{-s}$ with coefficients independent of $s$. Indeed in any relevant term at most $R$ factors can have degree above one, leaving a symmetric power $U_{s-j}$ on the others for some $j\le R$. The parenthesis on the right is independent of $s$, since at most $R$ positive sites occur. Thus (17) extends the same two-power expression to $s=R+2$.

The extension is genuine. The parenthesis on the right is the degree-$R$ character of symmetric polynomials on $s$ centered binary points. It is the free symmetric algebra on binary forms of degrees at least two in this range, by counting occupied sites and removing the mean. The first term on the right of (17) is the character of the positive-site quotient by both sums of coordinates in degree $s+R$. Indeed [the minimum-degree formula (1)](../minimum-sites/Decomposition.md#1-statement) with $k=1$ has no exceptional term in two letters for $s>2$. Its kernel expression is dual to that quotient by the factorial pairing, since differentiation in each coordinate with the degree-zero output discarded is adjoint to multiplication on positive sites.

By [the polarized-product injection, Sections 2–3](../sparse-increments/Blocks.md#2-evaluation-after-removing-one-power-per-site), the product of $U_s$ and the degree-$R$ free character injects into this quotient. The profile condition there follows from $R\le s-2$, and the degree cap can be taken arbitrarily large. Thus (17) is genuine at $s=R+2$, which proves (13) also in the exceptional case.

## 7. The ordinary comparison

It remains by (4) to compare $G(a,b-s)P_{s,a}$ and $G(b,a-s)P_{s,b}$. Take $s\le a$ since greater $s$ gives only a target term. Set $x=a-s$, $y=b-s$. Generation of $P_s$ through degree $s$ gives the comparison by multiplication when $x=0$. At even gaps it gives the comparison by [the quotient transfer](../even-gap-transfer/Proof.md#3-one-map-at-all-twists).

Take $1\le x<y$ at odd gap. The factor in (10) or (11) at twist $h=s-g$ gives
$$
            D_h=G(a,y)G(s,x+h)-G(b,x)G(s,y+h).
$$
At twist zero it vanishes. When $r\ge2$ the entire contribution (11) is genuine in the difference by [the relation comparison](GeneralPair.md#1-the-binary-comparison), with $B=J_M+1$. The genuine free coefficients of twists $2\le h\le s-2$ work by [the positive-twist theorem](../odd-exterior/Proof.md) and [the adjacent theorem](../adjacent-twists/Proof.md#1-the-result).

The remaining term is $W_r(m)D_1$. For gaps at least two, [the first twist comparison](../occupied-splitting/Proof.md#5-the-first-positive-twist) applies since $s\ge6$. At the adjacent gap the adjacent theorem gives a genuine character plus a genuine multiple of $U_2-U_0$. Any loss after multiplying can occur only at the trivial representation, which requires $p$ even since $a(a+1)$ is even. Hence $p<2m$ leaves only $\delta=2m-p\ge2$, settled by (13). This proves (1) and gives the stated partial comparison at equality.
