# Adjacent powers with many rows below the width

Research draft of 30 December 2026. Work over $\mathbb C$ in stable dimension. We use the complement, derivative complex and odd evaluation of [One excess box](../one-over/Proof.md), abbreviated OE.

## 1. Statement

Let $b=a+1$, $\ell(\lambda)=a$, $\lambda\vdash ab$, and
$$
           q=\lambda_2=b+c,\qquad c\ge1,\qquad e=\lambda_1-q .
$$
Put
$$
 S=\sum_{i=2}^a(\lambda_i-b)_+,\qquad
 T=\#\{2\le i\le a:\lambda_i<b\}.
$$
Thus $S\ge c$. The number $T$ counts rows strictly shorter than $b$ below the first row. The quantity $S$ counts boxes beyond $b$ below the first row.

**Proposed theorem.** If
$$
                        T>S+c,                                               \tag{1}
$$
then the ordinary comparison holds,
$$
                  [S^a(S^b V)]_\lambda\le [S^b(S^a V)]_\lambda.
$$
Section 8 discusses the other range for bounded $S$.

The key step is to read all the ordinary marker copies at once. To this end we use the adjoint of a coefficient test, realized as a highest polynomial that is centered after restricting the sites to their sum-zero hyperplane. A first-order test on just three site coordinates keeps this restriction injective after site symmetrization. No bound on the number of singleton or other low sites is assumed.

## 2. Active sites and markers

Use the [two-full-column theorem](../four-slot-transfer/Four.md#1-statements) to assume $\lambda_a=1$. Since
$$
       e=\sum_{i=2}^a(b-\lambda_i)_+-S-c
                    \ge a+T-1-S-c ,
$$
condition (1) gives $e\ge a$.

Complement at width $q$ as in OE Sections A–C. The source label on $a$ sites of threshold $c$ and the target label on $b$ sites of threshold $c+1$ are respectively
$$
              \rho=(q-\lambda_a,\ldots,q-\lambda_2),
                 \qquad (q,\rho).
$$
Both site characters are $\epsilon=\operatorname{sgn}^q$, meaning trivial for $q$ even and alternating for $q$ odd. We require the joint kernel of simultaneous derivatives, discarding every term falling below threshold. We have $|\rho|=ac+e$, $\ell(\rho)\le a-2$, and $\rho_1\le q-1$. On a purely odd alphabet with underlying ordinary space $E$ of dimension $q$ the required types are $\rho'$ and $\rho'+(1^q)$. In particular
$$
            \sum_{i=1}^c\rho'_i=c(a-1)-S,\qquad \rho'_{c+1}=T.          \tag{2}
$$
A symbol corresponding to an exterior site of size $i$ has parity $i+q$ modulo two. The algebra of unordered sites is free supercommutative, and the simultaneous derivatives are anticommuting contractions $D_i$ extended as odd derivations.

Filter the source by the least number $j$ of sites of size $c$, called the low sites. At zero the associated piece is supplied in the image of the top-symbol derivative $\partial_Z$ from the target by OE Section D. The proof there applies at threshold $c+1$ since $\ell(\rho)<a$ and $ac+e\ge a(c+1)$. The top symbol $Z$ of size $q$ is polynomial.

At $j\ge1$ put $k=a-j$. In ordinary letters the associated piece embeds in
$$
                 B_j\otimes H^0(A_{k,c+1}),\qquad
          B_j=P^\epsilon_j(S^c V),                                    \tag{3}
$$
where $P^\epsilon_j$ denotes the symmetric or exterior power according to $\epsilon$. The second factor is the joint kernel on the remaining $k$ sites of threshold $c+1$ and the same site character. Indeed a derivative either increases $j$ or acts on the remaining sites in this projected way. Their active degree $kc+e$ exceeds $k(c+1)$. Thus $k\ge2$ in every nonzero term, and the active labels have ordinary length at most $k-1$ by OE Section B. In odd letters each active label therefore has first part at most $k-1$.

Take a contributing ordinary marker label $\gamma$ in $B_j$. It has size $cj$ and length at most $j$ by Pieri. In the odd model
$$
           \gamma'_i\ge \rho'_i-(k-1)
$$
since the active type has at most $k-1$ columns and is a summand in a tensor product of that many exterior powers. Use vertical Pieri for these factors. By (2), $\sum_{i\le c}\gamma'_i\ge cj-S$. Hence $\gamma$ has at most $S$ boxes past column $c$, and
$$
              \gamma_1\le c+S,\qquad k\ge T-S+1.                      \tag{4}
$$

Let $H$ comprise the first $q-1$ letters of $E$ and denote the last letter by $u$. No input of type $\rho'$ uses $u$. For each marker copy we will provide an invariant output in $\ker\partial_Z$ with exactly one symbol containing $u$, called the marked symbol. This will supply all positive-$j$ contributions by rank–nullity once their independence is proved.

## 3. A coefficient of an insertion

Fix $j$ and $\gamma$ as in (3)–(4). Use $j+1$ sites, indexed by $0,1,\ldots,j$, and put
$$
                l=q-j=k+c+1,\quad t=\gamma_j,\quad z=\gamma_1-t .
$$
We have $l>\gamma_1$ by the numerical estimate (8) below, and $l>c+1$ since $k\ge2$. In ordinary letters denote by $x$ the first row of site coordinates. Let $y_i$ be the column of the other $j$ letters at site $i$, $Y=(y_1,\ldots,y_j)$, and put
$$
       \Delta=\det\begin{pmatrix}x_0&x_1&\cdots&x_j\\y_0&y_1&\cdots&y_j\end{pmatrix}.
$$
The ordinary insertions we allow are highest polynomials of type $(q,\gamma)$, with site character $\epsilon$, of the form
$$
                              \Delta^t G,                               \tag{5}
$$
where $G$ is invariant under simultaneous translation at all the sites. We retain the profile $(l,(c+1)^j)$, taking the large site at zero. All its sites survive the threshold $c+1$ cut.

Here is the coefficient test on the transposed maps. Split $E=L\oplus D$ with $\dim L=l$, $\dim D=j$, $u\in L$, $D\subset H$. Restrict the marker to $L$. Select the terms in which the large site is exactly the volume on $L$, and each other site contains one letter of $D$ and $c$ letters of $L$. Take the part transforming by $\det D$ in those single letters. The determinant twist in the input already forces this character. Remove both volume factors.

The result is a map from $\mathbf S_{\gamma'}L$ to the odd evaluation $B_j^{\rm odd}(L)$ of the low marker space. In fact the extra alternating determinant on the $j$ selected letters changes the site symmetry from that at size $c+1$ to that at size $c$. This is exactly the change in parity of a site when its size falls by one. The same multiplicity space occurs on replacing $L$ by $L\cap H$, because $\gamma_1<l$.

**Coefficient lemma.** As (5) varies, these coefficients give the entire space
$$
               \operatorname{Hom}_{GL(L)}
                  (\mathbf S_{\gamma'}L,B_j^{\rm odd}(L)).             \tag{6}
$$

We prove the lemma in Sections 4 and 5. The point of using the whole space in (6) is that, after choosing marker copies in (3), the coefficients can be chosen to give the identity on those copies. They work for every splitting with the indicated dimensions, by equivariance. The coefficient is only a restriction and does not prescribe the entire leading profile.

## 4. The adjoint of the test

Use invariant Hermitian pairings for the compact unitary groups. On ordinary site polynomials we use the factorial monomial pairing. All identifications of irreducible multiplicity spaces here can be made isometrically up to common nonzero scalars. In particular the sign twist in tensor positions of OE Section C is unitary. We detail the adjoint to keep track of the distinguished column.

Take an ordinary highest polynomial $f(Y)$ in the $j$ low sites of degree $c$ each, type $\gamma$ and site character $\epsilon$. In ordinary letters the adjoint of the coefficient test, before projecting to the allowed insertions, has image given by
$$
          R_f=x_0^l \left(\prod_{i=1}^j x_i\right)
                        f\big((y_i-x_i y_0/x_0)_{i=1}^j\big).          \tag{7}
$$
The distinguished site is still zero. A change of basis on the space of $f$ is immaterial for this image statement.

To verify (7), first keep the two alphabets separate.

1. On $L$ the adjoint puts all $l$ letters at the large site. The remaining symbols on $L$ give the old marker, so the type is $\det L\otimes\mathbf S_{\gamma'} L$. In ordinary letters this selects type $(l,\gamma)$ in $S^l V\otimes B_j$. The full multiplicity space of this type is obtained from the polynomials
   $$
                     x_0^l f\big((y_i-x_i y_0/x_0)_{i=1}^j\big).
   $$
   Indeed a highest polynomial is determined on the slice $y_0=0$ by adding multiples of the first row to the others. On this slice all $l$ copies of $x$ lie at zero. Conversely the displayed expression extends any such $f$ and is highest. Its denominator is cleared since the degree of $f$ along a rank-one direction in its letter matrix is at most $\gamma_1$. This follows by changing rows to a single varying row, whose degree on the Schur module is at most the first part.
2. On $D$ the volume with one letter at each old site transposes to a $j$th symmetric power with highest polynomial $\prod_{i=1}^j z_i$ in a separate row. In merging the alphabets, take the component of type $(q,\gamma)$ in the product of $(l,\gamma)$ with $(j)$. This is their highest-weight sum, so the highest polynomial is obtained by setting $z=x$. The resulting product is (7). The type has multiplicity one in this tensor product. Equivalently, on the odd side the restriction to $L\oplus D$ of $\det E\otimes\mathbf S_{\gamma'}E$ contains $(\det L\otimes\mathbf S_{\gamma'} L)\boxtimes\det D$ exactly once, by taking the whole marker in $L$.

For more detail on the second step, selecting $c$ letters of the first alphabet and one of the second at each old site uses the exterior coproduct, whose adjoint is exterior multiplication. These maps on labelled tensor positions transpose to the symmetric coproduct and product, up to the fixed factorials and order signs. One may first separate the alphabets on the tensor positions, reorder by site, then symmetrize within each site. Twisting by the sign of permutations replaces each antisymmetrizer by the symmetrizer. The reordering is fixed once the sizes are fixed. The projection on the merged Schur label uses the unique Pieri map just described. More explicitly, first take both ordinary alphabets in stable rank, as two copies of a common space. The sign character on the merged tensor positions restricts to the product of the two signs. The adjoint on the resulting two-alphabet block includes the separate factors and projects to the merged label. To realize the projection, identify the two copies by the sum map on their direct sum. The product of the two highest vectors has the diagonal highest weight $(q,\gamma)$, so every other merged label maps to zero on this product. The fold acts on the indicated branch by a fixed scalar since the branching multiplicity is one and the fold is natural on each copy of the Schur functor. That scalar is nonzero by the product (7). This proves the image assertion under transposition, including the order of the two operations. In particular the shift by $x_i y_0/x_0$ takes place **before** identifying the extra row with $x$.

It remains to project onto (5). Write $f(Y)=(\det Y)^t f_0(Y)$ by rectangular removal in the $j$ by $j$ matrix. The polynomial $f_0$ has multidegrees $c-t$ and highest weight $\gamma-(t^j)$, so it uses only the first $j-1$ rows. The determinant of the shifted columns is $\Delta/x_0$. Consequently
$$
 R_f=\Delta^t R_0,\qquad
 R_0=x_0^{l-t}\left(\prod_{i=1}^j x_i\right)
                       f_0\big((y_i-x_i y_0/x_0)_{i=1}^j\big).
$$
On the full highest space multiplication by $\Delta^t$ identifies the two site modules up to a determinant twist and scales their inner product by a positive constant. This follows from matrix Cauchy in $j+1$ rows and columns and irreducibility for the site unitary group. The site character becomes $\epsilon'=\epsilon\operatorname{sgn}^t$.

The orthogonal projection to centered polynomials substitutes the site vectors minus their mean. Indeed use orthonormal coordinates with one axis along the all-ones vector. This projection commutes with the projection to $\epsilon'$ on the sites, and both preserve highest vectors. The adjoint also projects to the required character over all positions of the distinguished site. It therefore suffices to show that for every $f_0\ne0$ the $\epsilon'$-symmetrization of $R_0$ is nonzero on the sum-zero hyperplane. This is injectivity of the adjoint, equivalent to the surjectivity in (6).

## 5. Separation on the sum-zero hyperplane

Put $d=c-t$ and $E_0=\gamma_1-c$. Thus $z=d+E_0$. For $j=1$ we have $t=c$, $f_0$ constant and $\epsilon'=\operatorname{sgn}^b$. The two terms $x_0^{b-1}x_1$ and $(-1)^b x_1^{b-1}x_0$ agree at $x_1=-x_0$ and give a nonzero sum.

Suppose $j\ge2$. The key inequality is
$$
                       N=l-t-1-z=k-E_0\ge2 .                           \tag{8}
$$
To see this, write $r=\gamma'_{c+1}$. If $E_0>0$ the boxes of $\gamma$ past column $c$ include the $E_0$ boxes in its first row and at least one box in each of $r-1$ other rows. Since $k\ge T-r+1$, we obtain $N\ge T-S\ge c+1\ge2$. If $E_0=0$ use $k\ge2$ directly.

In particular every term is divisible by $\prod_{i=0}^j x_i$. Divide this factor out before specializing the $x$ variables. The sum-zero coordinate ring is a domain and the product is nonzero there. The symmetrization may now be taken as the sum over the identity and the transpositions $(0,h)$ for $1\le h\le j$, weighted by $\epsilon'$. The old sites already have this character. By the rank-one degree bound on $f_0$, the term with distinguished site $h$ is divisible by $x_h^N$.

Choose $Y$ with $\sum_{i=1}^j y_i=0$ and $f_0(Y)\ne0$. This is possible since $f_0$ uses at most $j-1$ rows and is homogeneous in each column. A generic tuple of $j$ vectors in dimension $j-1$ has a dependence with all coefficients nonzero. Rescale the columns by those coefficients. Take $y_0=0$.

For any two distinct old indices $i,h$ put
$$
          x_0=1,\qquad x_i=\tau,\qquad x_h=-1-\tau
$$
with all other old $x$ coordinates zero. Only the terms at zero and $h$ can contribute through first order in $\tau$, by (8). The term at zero is $f_0(Y)$. The term at $h$ is
$$
      (-1)^{j+1}(1+\tau)^k\,
          f_0\left(Y\ \text{with}\ y_i\mapsto y_i+
                                   \frac{\tau}{1+\tau}y_h\right).
$$
Indeed the column replacing $y_h$ is $y_h/(1+\tau)$, giving $(1+\tau)^{-d}$ by homogeneity. The exponent before this adjustment is $l-t-1=k+d$. The sign includes both $(-1)^{k+d}$ and $\epsilon'(0,h)=(-1)^{q+t}$.

For odd $j$ the constant terms add. For even $j$, vanishing through first order for every $h\ne i$ would imply
$$
              k f_0(Y)+(y_h\cdot\partial_{y_i}) f_0(Y)=0 .
$$
Fix $i$ and sum over $h\ne i$. Since the columns sum to zero we get $((j-1)k-d)f_0(Y)=0$. But $d\le(j-1)E_0$ because the other $j-1$ parts of $\gamma$ sum to $c(j-1)+d$ and each is at most $c+E_0$. This contradicts (8). Thus the adjoint is injective, proving the coefficient lemma. $\square$

## 6. Producing invariant outputs

Choose (5) for each copy of the marker so that its tested coefficient is the specified copy in (6). In the original letters put $\Delta_0$ equal to $\Delta$ with the last letter row replaced by ones. For $0\le r\le t$ use the chain
$$
                  P_r=\Delta^r\Delta_0^{t-r}G .
$$
Each element has the site character $\epsilon$ and highest weight $(q,\gamma_1,\ldots,\gamma_{j-1},r)$, since $G$ is highest of weight $(q-t,\gamma_1-t,\ldots,\gamma_{j-1}-t,0)$. The collected derivatives of $P_r$ for $r>0$ lie in the tensor product of a single letter with the copy generated by $P_{r-1}$. In fact they are divisible by $\Delta^{r-1}$ with centered quotient. Removing that determinant factor, all remaining labels have length at most $j$ because there are $j+1$ sites and they are centered. Only removing the last-row box is compatible with this condition. The simultaneous derivative in the last letter is $rP_{r-1}$, which fixes the multiplicity line by Pieri. This calculation in $j+1$ letter rows suffices since the labels have at most $j+1$ parts. At $r=0$ all derivatives vanish.

Transpose as in OE Section C and project to threshold $c+1$. With the determinant twist understood, the resulting maps $T_r$ on the transposed markers satisfy
$$
                 D_i T_r=T_{r-1}\delta_{r,i},\qquad D_i T_0=0 .
$$
Here the $\delta_{r,i}$ are the marker maps from the collected derivatives, including normalization signs. Consecutive maps anticommute in the letter indices. Indeed this follows before threshold projection from anticommutation of contractions and injectivity on each nonzero Schur copy. Every unprojected $P_r$ is nonzero, and each transpose fits in $E$ because the first part is $q$. The identities thus hold also if a later threshold projection is zero.

Let $v_t$ be a highest input of total type $\rho'$ in the given marker copy tensored with the transposed active kernel in (3). Choose successively
$$
                      D_i v_{r-1}=\delta_{r,i}v_r\quad(r=t,\ldots,1),
$$
where $D_i$ acts on the active factor. Each cochain is closed, initially by invariance and subsequently by anticommutation of the marker maps in their indices. Its total active letter degree including the cochain marker is at least $kc+e+1>k(c+1)+1$, so first cohomology vanishes by OE Section B. Use complete reducibility to choose linear highest solutions. None uses the last letter $u$.

Write $T_r[v_r]$ for application to the marker with active coefficients multiplied on the right. The output
$$
        \sum_{r=0}^t a_r T_r[v_r],\quad
        a_t=1,\qquad a_{r-1}=-(-1)^{|T_{r-1}|}a_r
$$
is invariant by the signed product rule, with $|T_r|$ the parity of the template. It has the required shifted highest type and uses $k+j+1=b$ sites. Exactly one site contains $u$. Its size is at most
$$
                q+cj-(t-r)-j(c+1)=l-(t-r),
$$
so the total output belongs to $\ker\partial_Z$. At the largest possible marked size $l$, only $T_t$ contributes and all its other sites have size $c+1$.

## 7. Independence

Take a relation and the least $j$ having nonzero input. Read size $q-j$ at the marked site. Every other family has smaller maximum size. Separate each monomial of the active sites of size greater than $c+1$. This leaves a coefficient tensor $F$ in the product of the marker space $B_j^{\rm odd}(H)$ with the space of $p$ active symbols of size $c+1$ on $H$, where $0\le p\le k$. The tensor space is taken before multiplication. The $k-p$ larger sites are now fixed.

Split $H=U\oplus D$ with $\dim D=j$, and take $L=U\oplus\mathbb C u$. Among the retained output factors, require the large symbol to be the volume on $L$, and among all $j+p$ smaller symbols require $j$ to contain one $D$ letter each and $p$ to be wholly in $U$. Take the determinant in the $D$ letters. No occurrence from $D$ is possible in $F$ under this test. Indeed the output uses exactly $j$ letters from $D$, already required by the determinant twist. Thus we see just the projection $F_U$ to $U$ in both tensor factors. The fixed larger symbols play no role in this count, even if they use $D$.

The $p$ active symbols are now wholly in $U$ and all $j$ symbols contributed by the insertion have exactly one $D$ letter. Multiplication identifies these two types of factors with their separate tensor product by freeness of the site algebra. The test is therefore the coefficient of Section 3 on the marker, tensored with the identity on the active factors, up to a nonzero normalization. The choices of Section 6 give the identity on all the original marker copies. Hence $F_U=0$ for every quotient of $H$ of dimension $k+c=l-1$.

Only Schur constituents of length at least $k+c+1$ can remain. In fact the common kernel is a submodule, and any highest vector of shorter length survives projection to the first $k+c$ letters. Each constituent has size $cj+(c+1)p$. Its first $c+1$ parts therefore sum to at most
$$
                         cj+(c+1)p-k .
$$
The same bound holds for the number of occurrences of the first $c+1$ letters in any weight of the constituent, by weight dominance. Adding back the $k-p$ larger sites increases this by at most $(c+1)(k-p)$. Thus the entire input has at most
$$
                  cj+(c+1)p-k+(c+1)(k-p)=ca
$$
occurrences of those letters. But (2) gives $c(a-1)-S+T>ca$ under (1). This rules out every nonzero coefficient of $F$, contradicting the choice of $j$. This proves independence and the proposed theorem. $\square$

## 8. Consequences for the complementary range

For each fixed positive integer $S_0$ the ordinary comparison at full height and adjacent powers follows for all sufficiently large $a$ whenever
$$
              \lambda_2>b,\qquad \sum_{i=2}^a(\lambda_i-b)_+\le S_0 .
$$
Indeed put $r=2S_0+1$. If (1) fails then $T<r$, so $\lambda_{a-r}\ge b$ once $a>r$. Apply the [fixed-distance adjacent comparison](../odd-descent/Proof.md) and [its even counterpart](../adjacent-descent/Proof.md) at this fixed $r$ for sufficiently large $b$. This last consequence has no explicit onset here. The condition (1) itself can be used with growing values of $S$ and $c$.

## 9. Checks

The scripts give finite cross-checks. The proof of (1) has no computational exceptions.

**Test and adjoint.** [adjoint.py](adjoint.py) builds highest marker polynomials as products of initial-row minors. Their shifted versions in (7) use bordered minors divided by the appropriate power of $x_0$. On the ordinary side it takes factorial pairings with (7). On the exterior side it directly sends a monomial to a wedge tensor. For each row of degree $v$, use the first $v$ basis indices, distributing them in all orders with the exterior signs and the prescribed site counts. Then regroup by site with the shuffle sign and alternate within each site. Permutations within a fixed row-site intersection give its factorial. The script fixes the $j$ external letters in order, one per old site, and pairs the remaining letters with the separately transposed marker. By the determinant character this fixed order reads the coefficient up to a common scalar. The two lists of pairings are proportional with nonzero scalar at each fixed type, also against profile vectors with unequal old $x$ degrees. See [the counts](adjoint.txt).

**Centering.** [center.py](center.py) projects products of initial-row minors onto the required site character. After determinant removal it evaluates the full symmetrization of (7) divided by $\prod x_i$ at centered tuples. Ranks modulo $1009$ are lower bounds over the rationals. Weyl alternation of the independently enumerated symmetric or exterior low-site weights supplies the expected dimensions. The [test](center.txt) reaches all of them on the listed inputs, including multiplicity spaces larger than one.

**Parameters.** [parameters.py](parameters.py) enumerates the strict range at $\lambda_a=1$ and $a\le9$. It tests the numerical implications at every trial marker label satisfying the necessary coordinate bounds of Section 2. The [output](parameters.txt) counts parameter checks only.

**Original multiplicities.** [ordinary.py](ordinary.py) checks [four examples](ordinary.txt) both before and after complementation. To explain the recurrence, in the original problem a site has a prescribed degree. In the complement it has degree at least the given threshold. Use Newton sums on the symmetric or exterior powers of these single-site characters, with the factor $(-1)^{i-1}$ in step $i$ only for the exterior case. The coefficient for multiplication by $h_r(x_1^i,\ldots,x_n^i)$ from $s_\mu$ to $s_\lambda$ in $n$ letters is zero unless $|\lambda|-|\mu|=ir$. At that size it is
$$
      \det\big(\mathbf1_{\lambda_v+n-v-(\mu_w+n-w)\in i\mathbb Z_{\ge0}}\big)_{v,w=1}^n .
$$
This follows by multiplying the alternating numerator of $s_\mu$ by the complete homogeneous polynomial and extracting the strictly decreasing exponent list of $\lambda$. Within each residue class the matrix has nested rows. Its determinant is nonzero precisely when each shifted entry of $\lambda$ is lowered in multiples of $i$ to a nonnegative number strictly above the next entry of that same residue, using $-1$ as the final lower bound. The sign is the sign of sorting these choices. This gives the recurrence without expanding the site characters at all weights.

For the complement, the joint-kernel character in rank below the number of sites is obtained by multiplying by $\prod(1-x_i)$ and using the relevant total degree. Indeed the only possible higher cohomology in OE Section B requires an exterior cochain degree larger than the number of sites in its final column, impossible in that rank. The script uses vertical-strip removal for this last factor.
