# Three blocks and a kernel comparison for ordinary Foulkes multiplicities

Research draft of 22 December 2026. Independent mathematical review pending. Work over $\mathbb C$ for the characteristic-zero character comparison.

Let $b=a+k$, $k\ge4$, and $\lambda\vdash ab$. Write
$$
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
We may assume $\ell(\lambda)\le a$ by Pieri. Pad to $a$ rows. Write $\rho$ for the positive deficits $b-\lambda_i$ and $\delta$ for the positive excesses $\lambda_i-b$, both in decreasing order. Put $r=\ell(\rho)$, $s=\ell(\delta)$, $w=b-\lambda_a$ and $c=|\rho|=|\delta|$.

**Theorem 1.** Let $p$ be the least prime strictly larger than $k$ and $M=p-1$. Suppose
$$
              a\ge3M,\qquad \lambda_a\ge3M+1.                    \tag{1}
$$
Then $S\le T$ if any of the following holds.
$$
        b\text{ odd},\qquad \max(r,s)\ge k,\qquad
                     b\ge4k+2r-3.                               \tag{2}
$$
In particular (1) suffices for every shape if $b\ge6k-5$.

**Corollary.** For $k\ge4$, the single hypothesis
$$
                    \boxed{\lambda_a\ge6k-5}                      \tag{3}
$$
suffices at every height. For $k=1,2,3$ the earlier drafts give $2,4,8$ columns respectively, so $6k-4$ works simultaneously for all $k\ge1$. See [gap one](../../ordinary-1015/bottom-comparison.txt), [gap two](../distinct-omissions/Omissions.md) and [gap three](../three-receivers/Three.md).

Indeed $3M\le5k-5$ for $k\ge4$. For $k>25$ use [Nagura's prime interval, p. 177](https://www.jstage.jst.go.jp/article/pjab1945/28/4/28_4_177/_pdf#page=1), giving $p<6k/5$. For $4\le k\le25$ the successive values of $p$ are $5,7,11,13,17,19,23,29$, on intervals beginning at $4,5,7,11,13,17,19,23$ respectively. It suffices to test the left endpoints. Now (3) implies $b\ge6k-5$ and $a=b-k\ge5k-5$, so (1) holds. For $a\ge2$ the column bounds in this corollary can also use $k_0=\min(k,\max(0,\lambda_2-a))$ by [first-row propagation](../../ordinary-1015/width-propagation.txt). At $k_0=0$ the comparison is automatic.

**What changes from December 14.** The [earlier construction](../disjoint-transfer/README.md) used four blocks of $M$ slots, then $4k$ additional slots to handle the possible loss at even $b$. Here we join the middle two blocks. We also sharpen the description of vectors killed by products of disjoint root operators. Finally we construct extra target vectors in the kernel of the **same** coefficient extraction used to measure the rank. This last step removes the additional $4k$ full columns. No assertion of injectivity of the canonical Foulkes–Howe map is involved.

## 1. One extraction and two dimension estimates

Work in dimension $a$, sufficient for both highest multiplicities. Write $\mathcal S,\mathcal T$ for the spaces of highest vectors of type $\lambda$ in source and target. Model them by symmetric polynomials in $a$ slots of degree $b$ each, respectively $b$ slots of degree $a$ each, taking the entries of a slot to span a defining representation. For an $a$ by $a$ matrix $Z$ of old slots and a $k$ by $a$ matrix $A$ define
$$
   R:\mathcal T\to\mathcal S,\qquad
   R(H)(Z)=\left[\prod_{v,i}A_{vi}\right]H([Z\mid ZA^{\mathsf t}]).         \tag{4}
$$
Here brackets extract the indicated monomial. The substitution commutes with the letter action. Permuting old slots permutes the columns of $A$, and each old slot gains degree $k$, as required.

Put $n=3M$, $t=n+1$, $d=b-t$, $L=a-n=d-k+1$. Matrix Cauchy on the square matrix identifies $\mathcal S$ with residual highest vectors $F$ by
$$
                     F\longmapsto \det(Z)^t F.
$$
Indeed the determinant shifts both labels by $(t^a)$, possible by (1). The residual degree is $d$ per slot, the permutation character is $\operatorname{sgn}^t$, and the highest type is $\lambda-(t^a)$.

In Sections 2–3 we define a product $G$ of transfers, with kernel dimension $K$ on these residual vectors, and prove
$$
               \operatorname{rank} R\ge S-K.                    \tag{5}
$$
Sections 4–5 bound $K$ using only the source. Sections 6–7 construct at least $K$ independent target vectors killed by $R$. Rank plus nullity then proves the comparison.

## 2. The donor lists

For columns $u,z$ put $E_{u,z}=\sum_i u_i\partial_{z_i}$. In the Fischer inner product (monomial squared norms equal the product of factorials) its adjoint is $E_{z,u}$. For multihomogeneous $f$ and distinct slots the commutator gives
$$
     \|E_{u,z}f\|^2-\|E_{z,u}f\|^2=(\deg_z f-\deg_u f)\|f\|^2.    \tag{6}
$$

Choose $L$ common old labels $C$ and split the remaining $3M$ into ordered blocks $P,Q,W$ of size $M$ each. Write $P[m]$ for the first $m$ labels, and similarly for $Q,W$. Number the new slots $u_v$ from $0$ to $k-1$ and put $h=\lfloor(k-1)/2\rfloor$. Use the concatenated lists
$$
 I_v=
 \begin{cases}
 P[k-2v]\,Q[2v],& 0\le v\le h,\\
 Q[k-2(v-h)]\,W[2(v-h)], & h<v\le k-1 .
 \end{cases}                                                      \tag{7}
$$
For example, at $k=5$ their block sizes are $(5,0,0),(3,2,0),(1,4,0),(0,3,2),(0,1,4)$. The first row of the second phase uses at most $2h$ entries of $Q$. Thus each list after the first introduces exactly two new labels, at its final two positions. The union through row $v$ has size $k+2v$. Within each block the sets of rows using its successive labels are nested by inclusion.

At position $i=0,\ldots,k-2$ of list $I_v$ the donor has been used at most $k-2-i$ times earlier. Here are the counts.

* For $P$ the count is $v$, with $i<k-2v$. At $v=0$ use $i\le k-2$.
* In a growing prefix of length $2j$ (either $Q$ or $W$), write $i=k-2j+e$. The count is $j-1-\lfloor e/2\rfloor$, which suffices since $e\le2j-2$.
* In the decreasing $Q$ prefix the count is $v-1-\lfloor i/2\rfloor$. Use $i\le k-2(v-h)-1\le2(k-1-v)$.

Write $z_i$ for the columns of $Z$ and put
$$
                 G=\prod_{v=0}^{k-1}\prod_{i\in C\cup I_v} E_{u_v,z_i}.
$$
All factors commute. Let $d_i$ count uses of label $i$, so $GF$ has degree $d-d_i$ at $z_i$ and $d+1=L+k$ at $u_v$. If $d=k-1$, there are no common labels and the lists use each label at most $k-1$ times by the counts and freshness. The common transfers taken first are injective by (6), since donor degrees before use are at least $d-k+1=L$ and receiver degrees at most $L-1$. In each successive list every transfer up to and including position $k-2$ is injective since the donor degree is at least $d-(k-2-i)=L+i+1$ and the receiver degree is $L+i$. Only the last step is at equal degrees.

## 3. Certifying the rank

For each block $B$ use a polynomial $Q_B$ on $A_B$ of row character $\det^M$, degree $k$ at each column, with coefficient one on the product of all entries. We recall the proof of [Transfers, Lemma 2](../disjoint-transfer/Transfers.md). In characteristic $p$, on the algebra with $x_i^p=0$ the top monomial $\prod_{i=1}^M x_i^M$ transforms by $\det^M$ under linear substitutions. This holds on shears, diagonal matrices and permutations, hence on the general linear group over the algebraic closure. Comparing with substitution by a generic matrix gives coefficient $(M!)^M$ modulo $p$ on the product of its entries in the $M$th power of its determinant. This coefficient is nonzero in characteristic zero. Extract all entries in the last $M-k$ rows with exponent one, then normalize by that coefficient. Laplace expansion gives a sum of products of $M$ maximal minors on the remaining $k$ rows.

Set
$$
   P_*(A)=\left(\prod_{v}\prod_{i\in I_v}\partial_{A_{vi}}\right)
                            \prod_B Q_B(A_B).
$$
Its row degrees are $n-k$, and column degrees $k-d_i$, including zero on $C$. It is a sum of products of at most $n$ minors. For any polynomial $H$ with column degrees $d_i$ in $A$,
$$
 \left[\prod_{v,i} A_{vi}\right] P_*H
           =\left[\prod_{v}\prod_{i\in C\cup I_v} A_{vi}\right]H.      \tag{8}
$$
In fact $H$ has to supply all common columns. Within each block its contributing squarefree monomials have row and column counts equal to the differentiation pattern. These counts specify the pattern uniquely. Order the rows of that block so each column support is an initial segment, possible by nesting. Every initial group of $m$ rows then attains the largest possible sum $\sum_{i\in B}\min(m,d_i)$, forcing each column to attain its own maximum. Finally the coefficient of the complementary monomial in $P_*$ is one, since each differentiated entry had exponent one in the full monomial.

Define $B_*$ by
$$
         B_*(Z,ZA^{\mathsf t})=\det(Z)^t P_*(A).
$$
This gives a polynomial in $Z$ and the independent new columns $u_v$. Each minor of $A$ is a replacement determinant divided by $\det Z$, by substituting the indicated new columns into the corresponding old positions. Pad with unmodified determinants to get $t$ factors. The old degrees are $t-k+d_i$, the new ones $n-k$, so $B_*GF$ has degree $a$ at every slot and type $\lambda$. Average it over all $b$ slots to obtain a target vector $\Psi(F)$.

To compute $R\Psi(F)$, divide out $\det(Z)^t$ after substitution. In each summand all $t$ determinants contribute just a polynomial in $A$ after this division. The extracted residual degrees in $Z$ must all be $d$, because before division (4) gives $b$ at each slot. A new role in $GF$ placed at an old slot would already contribute $d+1$ there. Only permutations preserving the two sets can contribute.

For the identity permutation take the part of $(GF)(Z,ZA^{\mathsf t})$ with old degrees $d$. It has $A$-column degrees $d_i$ because each letter contributed to $z_i$ from a new slot carries a factor from column $i$ of $A$. By (8) the extraction gives $G^*G F$. Indeed each receiver returns one letter to each specified donor by Taylor expansion, with factorials all one. Permuting the new roles just permutes rows of $A$. An old permutation $\sigma$ permutes columns of $A$ and the slots of $Z$, with sign $\operatorname{sgn}(\sigma)^t$ from factoring the determinants. Pairing with $F$, of that same permutation character, gives
$$
    \left\langle \det(Z)^{-t}R\Psi(F), F\right\rangle
                   =\binom bk^{-1}\|GF\|^2.
$$
Thus $R\Psi$ and $G$ have the same kernel on residual highest vectors. This proves (5).

## 4. Disjoint pairs

If $GF=0$, every relabelling of the lists and common set also kills $F$. We claim that
$$
            E_{p_1 q_1}\cdots E_{p_k q_k}F=0
               \quad\text{for all }2k\text{ distinct old indices},      \tag{9}
$$
where $E_{pq}=E_{z_p,z_q}$. We give the size calculation in the reverse induction of [Transfers, Section 4](../disjoint-transfer/Transfers.md).

Apply all common transfers first, obtaining $F_C$. After replacing the last $j$ lists, the induction assertion is vanishing on $F_C$ for every relabelling of the remaining initial lists outside $C$ and every $j$ disjoint ordered pairs avoiding $C$ and those lists. The operations are the remaining list transfers and the $j$ pair operators. The case $j=0$ was just observed.

Set $v=k-1-j$. Fix the earlier lists, the $j$ pairs and two further unused labels $p,q$. Complete the first $k-1$ positions of list $v$ with the prescribed overlaps, avoiding the pairs and $p,q$. There is room because the last donor is fresh and
$$
                2j+(k+2v-1)+2=3k-1\le3M .
$$
After these operations $u_v,z_p,z_q$ all have degree $d$. Either $p$ or $q$ may be the last donor, so both transfers to $u_v$ kill the resulting polynomial. Both reverse transfers kill it by (6). The commutator $[E_{z_p,u_v},E_{u_v,z_q}]=E_{pq}$ therefore kills it. Commute $E_{pq}$ past the first $k-1$ transfers of list $v$ and cancel them using the strict degree checks in Section 2. This proves the assertion with $j+1$ pairs. Finally choose $C$ avoiding any prescribed $k$ pairs, commute through the common transfers and cancel them. This proves (9).

If $F\ne0$ take a nonzero product of as many disjoint pairs as possible on $F$, allowing zero pairs. At most $k-1$ pairs were used. On the untouched slots all root operators annihilate the result and its weight is constant $d$, so their general linear group acts by $\det^d$. At least two slots are untouched. A transposition of them also acts by $(-1)^t$, since it commutes with the chosen product. Thus $b=d+t$ is even. In particular $K=0$ for odd $b$.

## 5. The support bound by induction on the number of pairs

The following strengthens the size range in [Matching, Theorem 3](../disjoint-transfer/Matching.md). We use the same mixed polynomial model and keep permutation invariance at every induction step.

**Lemma 2.** Let $N\ge3j$, $j\ge1$. In a finite-dimensional rational $\mathrm{GL}_N$-module let $v$ be a zero-weight vector fixed by permutation matrices, killed by every product of $j$ off-diagonal matrix units with all $2j$ indices distinct. Then $v$ is a sum of vectors each fixed by the full coordinate group on the complement of at most $j-1$ indices.

**Proof.** Denote the sum of fixed spaces with at most $m$ omitted indices by $U_m$. The assertion for $j=1$ follows from the weight and root equations. Induct on $j$. For $i\ne l$, the vector $E_{il}v$ has zero weight and is permutation invariant on the remaining $N-2$ indices. It satisfies the hypothesis there for $j-1$, and $N-2\ge3(j-1)$. The inductive conclusion followed by $E_{li}$ places $E_{li}E_{il}v$ in $U_j$, allowing for the two omitted indices. Hence
$$
                       \Omega v\in U_j,\qquad
                       \Omega=\sum_{i,l} E_{li}E_{il}.
$$
The diagonal contributions vanish. The trace pairing makes this Casimir central. In a unitary-group invariant inner product $E_{il}^*=E_{li}$, so $\Omega$ is self-adjoint with kernel precisely the full group invariants. It preserves $U_j$, which contains its kernel. Projection to $U_j^\perp$ gives $v\in U_j$.

Reduce to an irreducible summand by equivariant projections. For nonzero $v$, branching down to $\mathrm{GL}_{N-j}$ contains the trivial representation, since some individual fixed space is nonzero. Interlacing bounds both the number $r$ of positive entries and the number $s$ of negative entries in the highest weight by $j$. Write that weight as $(\rho,0,\ldots,0,-\delta_s,\ldots,-\delta_1)$. The central weight is zero. The trivial case is immediate.

Use positive columns $x_i$ of length $r$ and negative columns $y_i$ of length $s$. The simultaneous row highest space of type $(\rho,\delta)$ modulo the entries of
$$
                           \sum_{i=1}^N x_i y_i^{\mathsf t}=0           \tag{10}
$$
realizes this irreducible, with $E_{il}=x_i\cdot\partial_{x_l}-y_l\cdot\partial_{y_i}$. This is the mixed Cauchy calculation in [Slices, Section 2](../dual-count/Slices.md), applicable since $r+s\le N$. Equal positive and negative degrees at each site mean weight zero.

We explain why $v$ has a representative $f$ in which each monomial uses at most $j$ sites, and every occupied site has both degrees at least two. For each summand fixed on a set $B$ of $N-j$ sites, lift equivariantly before the quotient in the prescribed finite bidegree by complete reducibility. Invariants in the variables on $B$ depend only on $\sum_{i\in B}x_i y_i^{\mathsf t}$. Indeed on the dense open set of positive matrices of full row rank on $B$, change site basis to put that matrix in the form $[I_r\ 0]$. The first $r$ negative columns are determined by the contractions. Scaling the remaining basis vectors forces polynomial invariants to be independent of the remaining negative columns. Evaluation there at zero gives a polynomial in the contractions, and density extends the identity. By (10) replace those contractions by the negative sum outside $B$.

Project to weight zero and average over permutations. A site with degrees $(1,1)$ in an orbit sum can be removed by fixing the other occupied sites and summing its factor $x_{pi}y_{qi}$ over unused indices $i$. By (10) this is minus the sum on the already occupied sites. The support decreases. Iterate, then project back to row highest type, which preserves site degrees. All these steps preserve the class of $v$.

For a product $D$ of $j$ disjoint root operators, each surviving monomial must have met every pair before differentiation. It used at most $j$ sites, so $Df$ depends only on the $2j$ paired sites. Since it vanishes modulo (10), it vanishes identically even before the quotient. In fact every assignment at the paired sites extends to (10), by putting a positive matrix of rank $r$ on the $N-2j\ge j\ge r$ free sites and solving for their negative columns.

Suppose a nonzero component uses exactly $j$ sites. Pair them to $j$ empty sites and orient the operators from occupied donors to empty receivers. Extract the original $y$ multidegree of that component in $Df$. A negative summand in any operator would require original $y$-degree one at its receiver, which was excluded. Thus only the prescribed component and the positive parts of the operators can contribute. They act injectively by (6), since each donor has positive $x$-degree and its receiver is empty. This contradicts $Df=0$. The support is at most $j-1$, which gives $v\in U_{j-1}$ by grouping monomials and applying the row highest projection. $\square$

**Counting the possible loss.** For even $b$ twist the residual slot representation by $\det^{-d}$, then pull back along $g\mapsto(g^{\mathsf t})^{-1}$. This gives the weight in Lemma 2 with the deficits and excesses from Section 1. The permutation character becomes trivial, the slot weight zero and the disjoint equations are preserved, since the pullback exchanges opposite roots up to sign. Take $N=a$, $j=k$. By Lemma 2 and interlacing we have $K=0$ if $\max(r,s)\ge k$.

For the remaining labels define $H$ as follows. Take each partition of $c$ into $l\le k-1$ parts $e_i\ge2$. On $l$ labelled sites take the row highest polynomials of type $(\rho,\delta)$, of degrees $(e_i,e_i)$ at site $i$, invariant under permutations of equal parts. Sum these dimensions to get $H$, including the empty profile when $c=0$. These spaces are taken **before** (10). The representative construction just proved shows
$$
                                  K\le H.                              \tag{11}
$$
In fact the entire solution space of (9) on the residual vectors has dimension $H$ in the even case. Each symmetric extension of a profile is killed by support alone. For independence, in any putative relation in the quotient take the largest positive support $l$ present. Use the same disjoint derivative test with $l$ pairs. The derivative depends only on paired sites and there are at least $r$ free sites. Extracting the original negative multidegree again detects each maximal component. Constant classes are independent by evaluation at zero. This equality concerns (9) and does not require sufficiency of those equations for $GF=0$.

## 6. A factor with two vanishing coefficients

It remains to treat even $b$ with $r,s\le k-1$. For $m$ columns of a $k$-row matrix $U$, let $\mathcal I_m$ consist of column-symmetric polynomials of degree $k$ in each column transforming under row changes by $\det^m$. Such polynomials are spanned by averages of products of $m$ maximal minors, by matrix Cauchy and Cauchy–Binet. For every even $m\ge k$ they are nonzero by [Surplus, Section 1](../disjoint-transfer/Surplus.md). Multiplication with averaging over the combined columns is multiplication in the polynomial ring $\operatorname{Sym}(\operatorname{Sym}^k\mathbb C^k)$, hence injective for a fixed nonzero factor.

Let $p_0$ be the smallest even integer at least $k$ and put
$$
                         q=p_0+4,\qquad z=b-p_0-q.
$$
We need $\dim\mathcal I_q\ge3$. Complementing the rectangle in $(q^q)$ gives
$$
          \dim\mathcal I_q=[s_{(q^{q-k})}]h_q[h_{q-k}].
$$
Indeed the weight $(k^q)$ in the slot module for $(q^k)$ becomes $((q-k)^q)$ in its dual twisted by $\det^q$, with trivial twist on permutations since $q$ is even. Now $q-k$ is either $4$ or $5$. The necessary starting values at fixed height $h$ are
$$
 \begin{array}{c|c|c}
 h & m & [s_{(m^h)}]h_m[h_h]\\ \hline
 4 & 4,8,10 & 1,3,5\\
 5 & 6,10,12,14 & 1,6,33,370 .
 \end{array}
$$
At height four the first multiplier increases $m$ by four, starting at $8,10$. At height five it increases $m$ by six, starting at $10,12,14$. This proves the bound in every required residue class.

These finite values are part of the proof. [rectangles.py](rectangles.py) calls the [alternant recurrence](../three-receivers/alternants.py). For clarity, compute $F_m=h_m[h_h]$ in $h$ variables by $mF_m=\sum_{j=1}^m h_h(x_1^j,\ldots,x_h^j)F_{m-j}$, starting at $F_0=1$. Multiply by the alternant with exponents $(h-1,\ldots,0)$ and extract exponents $\lambda+(h-1,\ldots,0)$. At a strictly decreasing exponent list $x$, subtract $j$ times every weak composition of $h$, sorting with sign and discarding negatives and ties. Within each residue class modulo $j$ the allowed entries after subtraction can be taken strictly above the next original entry of that class. Indeed the sign sum for a fixed decreasing output set in the class is the determinant of the zero-one matrix of allowable assignments (new entry at most old entry). Its nested rows force zero unless their lengths are all distinct and nonzero, exactly the stated interlacing. In that case the within-class assignment in order gives the sign after global sorting. This is the pruning used in the recurrence. As a second check [weights.py](weights.py) first counts monomial weights by the cycle containing a marked position and performs Weyl alternation only at the end.

For $D\in\mathcal I_q$ impose two scalar linear equations.

1. The coefficient of the product of every entry of $U$ is zero.
2. On setting the first $k$ columns equal to $e_1,\ldots,e_k$, the coefficient of the product of every entry of the remaining columns is zero.

Write $J$ for their common kernel. We have $\dim J\ge1$. In fact for every $D\in J$ the same coefficient vanishes after setting **any** $j$ columns to distinct coordinate vectors, for $0\le j\le k$. The endpoints use the two equations and column symmetry. For $0<j<k$ a row corresponding to a missing coordinate would have degree $q-j$ in the requested monomial and receive nothing from the fixed columns. Its prescribed degree is $q$.

## 7. Independent target vectors annihilated by the extraction

Assume $b\ge4k+2r-3$. The integers $p_0,q,z$ are even and
$$
                  p_0\ge k>k-1,\qquad z\ge\max(k,w).             \tag{12}
$$
Indeed $p_0+q\le3M+1$ and $p_0+q+k\le3M+k$ for $k\ge4$, using $M\ge k+1$ at odd $k$. Use $\lambda_a\ge3M+1$ for $z\ge w$ and $a\ge3M$ for $z\ge k$.

On $b$ sites use matrices $U,X,Y$ with $k,r,s$ rows respectively. If either alphabet is empty the corresponding conditions are void. Write $D_+=\binom{U}{X}$ and consider the equations
$$
                               D_+Y^{\mathsf t}=0.                 \tag{13}
$$
We construct a space of dimension at least $(\dim J)H$ on this locus. Fix nonzero elements $P_0\in\mathcal I_{p_0}$ and $P_z\in\mathcal I_z$.

**Construction.** For each profile in (11) place its $l$ marked sites in a block of $p_0$ columns, with the other two blocks of sizes $q,z$ unmarked. For a highest polynomial $f(X,Y)$ on the marked sites and $D\in J$ form
$$
                   P_0(U)\ D(U)\ P_z(U)\ f(X,Y)                   \tag{14}
$$
on these disjoint blocks, with $f$ using a subset of the first. Expand the $X$ part of $f$ as a linear combination of products of $w$ initial-row minors of heights $\rho'_1,\ldots,\rho'_w$. Such products span by matrix Cauchy, since column substitutions of the product on initial column sets span the highest space and expand by Cauchy–Binet. Take the prescribed column degrees and use fixed linear expansions acting trivially on $Y$. Expand $P_z$ in products of $z$ maximal minors. Pair each marked minor with a distinct occurrence of a minor from $P_z$, possible by (12), and make the replacement
$$
   \det(U_I)\det(X_{[h],B})
           \ \longmapsto\
           \det\begin{pmatrix} U_I&U_B\\ X_{[h],I}&X_{[h],B}\end{pmatrix}.
                                                                    \tag{15}
$$
The columns $I$ are in the last block and $B$ in the marked set. Leave $D$ wholly untouched. Take the normalized average over all $b$ sites.

Every positive determinant uses the $k$ rows of $U$ and an initial segment of $X$, possibly empty. There are $b$ determinants in all. Thus the positive row highest type is $(b^k,\rho)$ and the negative one is $\delta$. Positive degree minus negative degree at every site is $k$, since (15) preserves each column degree. This is the determinant replacement in [Reserve, Section 3](../reserve/Reserve.md), with one additional block reserved for $D$.

**Independence.** Before (13), project to the prescribed labelled $Y$ degrees of one profile and then set $X$ to zero outside the marked sites. All other profiles vanish. The surviving permutations preserve the marked degrees, so they fix $f$. Each determinant in (15) becomes block triangular, recovering the original product. Up to a positive constant we recover $f$ times the stabilizer average of $P_0 D P_z$. On the $U$ factor alone, averaging further over all columns gives multiplication of $D$ by two fixed nonzero factors in a polynomial ring. Thus the stabilizer average is injective in $D$. The variables of $f$ are disjoint from $U$, so recovery is injective on the tensor product as well.

For a generic fixed $D_+$, all its maximal minors are nonzero. Each $Y$ monomial uses at most $k-1$ sites and has no site of degree one, even after the average. Apply [Restriction, Lemma 1](../reserve/Restriction.md) with $n=b$, $t=k+r$, $l=k-1$. Its hypothesis is exactly $b\ge4k+2r-3$. Thus restriction to (13) preserves independence simultaneously over all profiles and all $D\in J$. More explicitly, a combination vanishing there would be zero in unrestricted $Y$ at every generic $D_+$, contradicting the preceding recovery unless all coefficients vanished.

**Return to the ordinary target.** For any invertible $b$ by $b$ matrix $W$ let $V$ be its first $a$ rows. Take the last $k$ rows of $W^{-\mathsf t}$ as $U$, its rows $a,a-1,\ldots,a-r+1$ in this order as $X$, and the first $s$ rows of $V$ as $Y$. This gives (13). Conversely all full-row-rank data for $D_+$ and $Y$ on (13) arise this way. Complete the prescribed $Y$ rows to a basis of the annihilator of $D_+$, of dimension $a-r$. Then choose the remaining rows of $W$ dual to the prescribed rows of $D_+$ in the indicated order. These data suffice for independence since $s\le a-r$ and full rank for $Y$ is dense in each such fiber.

Multiply the resulting polynomial by $\det(W)^b$. Jacobi's complementary minor identity turns each positive determinant of height $k+h$, times one copy of $\det W$, into a signed minor on the complementary columns of the first $a-h$ rows of $V$. Thus the product depends polynomially on $V$ alone. These initial minors give the rectangle $(b^a)$ with the bottom deficits removed, and $Y$ supplies the top excesses, so the highest type is $\lambda$. At each site the degree becomes $b-k=a$. The twist is symmetric on permutations because $b$ is even. We have independent elements of $\mathcal T$.

**Vanishing under (4).** In the prescribed chart take
$$
 W=\begin{pmatrix} Z& ZA^{\mathsf t}\\0&I_k\end{pmatrix}.
$$
Then $U=[-A\mid I_k]$, $X$ has zero new columns and its old columns come from $Z^{-\mathsf t}$, and $\det W=\det Z$. In each placement of the blocks, some $j$ of the $q$ columns for $D$ are distinct coordinate vectors. Every other column for $D$ already contributes degree $k$ in its own column of $A$. The desired monomial in (4) has precisely that degree there. Hence all other factors must contribute degree zero in those columns, including any $Y$ entries at new positions. Only the full squarefree coefficient of $D$ in its remaining columns can contribute, up to the sign from $-A$. Section 6 shows that this coefficient vanishes for every $j$. This holds term by term in the placement average, for invertible $Z$, hence identically.

Consequently $\dim\ker R\ge(\dim J)H$. Combining (5) and (11) gives
$$
                     T\ge S-K+(\dim J)H\ge S.
$$
This proves Theorem 1. The argument uses a last-part bound and leaves the unrestricted ordinary conjecture open. The [descent supplement](Descent.md) uses the same vanishing coefficients to compare multiplicity differences at two pairs of degrees.
