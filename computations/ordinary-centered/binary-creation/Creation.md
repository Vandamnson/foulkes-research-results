# Adding a free binary argument in the ordinary Foulkes comparison

Research draft of 23 December 2026. Work over $\mathbb C$. Independent mathematical review of the proof and its inputs is pending.

## 1. Two distinct lengths below row two

Write $\lambda=(A,B,\nu)\vdash ab$, $b>a$, $4\le L=\ell(\lambda)\le a$, $p=|\nu|$, $q=\nu_1\ge3$ and
$$
               S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
Assume throughout that
$$
                            2B\le L(L-2q).                                     \tag{1}
$$

**Theorem 1.** If the rows below row two have at most two distinct lengths, then $T\ge S$. In particular this covers
$$
                  \nu=(q^v,r^{L-2-v}),\qquad
                        1\le r<q,\qquad 1\le v\le L-3 .
$$

Both the difference of lengths and the number of occurrences of each are free subject to the hypotheses. The [first-relations argument](../binary-boundary/Boundary.md), denoted by F, treats $v=1$ for arbitrary $q-r$. We now control all exterior orders needed at any one shear degree. The new ingredient is an alternating operation inserting a free binary argument. Its highest coefficient after contraction gives an invertible triangular map, including when the input is a cycle.

Here is the version for a single contributing shear degree. Use the internal pairs of [the tableau calculation](../binary-tableaux/Tableaux.md#2-the-precise-test-and-lower-bound), denoted by C. These are $1\le u<L-2$ and $\nu_{u+1}\le h<\nu_u$ satisfying
$$
 \begin{gathered}
 \rho_{u,h}=(\nu_1-1,\ldots,\nu_u-1,h,\nu_{u+1},\ldots,\nu_{L-2}),\\
 |\rho_{u,h}|\ge 2(L-1)+\#\{i:(\rho_{u,h})_i=1\}.
 \end{gathered}
$$

**Theorem 2.** Suppose the internal pairs with $u(u-1)+2h\le2B$ are empty or all have the same $u=v$. In the latter case assume also that every internal pair with $u<v$ satisfies $u(u-3)+2h>2B$. Then $T\ge S$.

An internal drop is necessary for a pair. Thus Theorem 2 implies Theorem 1. If the set is empty, the weight estimate C (12) excludes all negative degrees in C (11), giving the comparison. Otherwise
$$
                           v\le L-q,                                          \tag{2}
$$
since $(L-q+1)(L-q)> L(L-2q)$. We will keep the **whole** shear row at $v$.

There is a truncation issue in identifying that row. Earlier degrees must be excluded also at the interface between degrees $-1$ and zero. We first include the good truncation through degree $v$ and then address the earlier degrees separately. The quotient above $v$ has no strictly negative cohomology at the needed weights by C (12), also for the degrees at least $L-2$ since $(L-2)(L-3)>L(L-2q)$. Within the truncation, the subcomplex given by good truncation through $v-1$ also has no strictly negative cohomology. To project onto row $v$ without changing degree $-1$, we will require vanishing of its degree zero as well. At degree zero one needs $j\ge u$, so C (12) gives the sufficient condition $u(u-3)+2h>2B$ imposed above. This condition is automatic when there are no earlier internal pairs, in particular for Theorem 1. The long exact sequences now give the desired negative cohomology identification. The single remaining shear degree is obtained by the natural quasi-isomorphism onto its cohomology row.

## 2. The module at a single shear degree

Use $U_c=\operatorname{Sym}^c\mathbb C^2$. At $m$ symmetric sites let $N_m(c)$ be the transverse multiplicity space for $\nu$ in degree $v$ cohomology of the shears adding the two binary letters to transverse letters in $\operatorname{Sym}^m(\operatorname{Sym}^c\mathbb C^L)$. Use all $c\ge L$. At fixed $c$ the pure binary sites make $N(c)=\bigoplus_m N_m(c)$ a graded module over $\operatorname{Sym}(U_c)$. Write
$$
 \begin{gathered}
   C_{m,j}(c)=N_m(c)\otimes\bigwedge^j U_c,\qquad s=m+j,\\
   d:C_{m,j}\longrightarrow C_{m+1,j-1},\qquad
   Z_{m,j}=\ker d,\qquad D_{m,j}=\operatorname{im}(C_{m-1,j+1}\to C_{m,j}).
 \end{gathered}                                                               \tag{3}
$$
Here $d$ is the outer Koszul differential. The cohomological degree is $v-j$. Symmetric multilinear coefficient multiplication on all $s$ sites raises $c$ and commutes with $d$. Identify an exterior product with the unnormalized alternating tensor and use deletion of the last argument by a functional on $U_c$ for contraction. Signs in identities with $d$ will not affect kernels, images or surjectivity.

By [C, Lemma 4](../binary-tableaux/Tableaux.md#5-outer-cohomology-of-the-retained-term) applied to each offset, $N_m=0$ for $m<L$. For $m\ge L$ there is a filtration by binary second offsets at least $d_0$, with factors
$$
             U_{mc-p-2d_0}\otimes V_{m,d_0},
             \qquad d_0=h-v,\qquad 1-v\le d_0\le q-1-v .                      \tag{4}
$$
The constant multiplicity space has dimension $\dim(\mathbf S_{\rho_{v,h}}E_m)^{\mathfrak S_m}$ with $E_m$ the sum-zero permutation representation, using zero for absent pairs. On each factor the coefficient action is multiplication at $m$ copies of one binary column $X$. These facts follow from [the shear formula V (13)–(14)](../binary-veronese/Veronese.md#4-how-negative-degrees-arise) and the maximal first-letter slice in C. The lower twist $L$ is allowed since $L\ge2q+1$, the site degree exceeds every tail part and the tail size is at most $(L-1)q$.

Pass to the direct limit in $c$ by the product of the first coordinates. This amounts to using the chart $(1,x)$ for a binary column, and the one-step maps are injective by (4). Denote the limit of $N_m$ by $\mathcal N_m$. Its filtration factors are $\mathbb C[x]\otimes V_{m,d_0}$ with initial second weight $d_0$. All elements are finite sums of homogeneous terms. Translation of every affine coordinate has infinitesimal operator $\partial$ lowering the second weight by one, acting as differentiation on these factors. It is the binary raising operator before passage to the limit. Symmetric polynomials on the sites act on this limit, since the elementary symmetric polynomials are the symmetric multilinear coefficients on the chart. Adding a site $y^i$ is defined by taking a sufficiently large common twist and using the pure site monomial with second exponent $i$. The transition on the added site is its first coordinate, so the operation is well defined.

The affine complex has terms
$$
               \mathcal C_{m,j}=\mathcal N_m\otimes\bigwedge^j\mathbb C[y].
$$
For a subspace $A$ of such a term write $A[c]$ for intersection with the condition of degree at most $c$ in each free variable. This affine cutoff places **no** bound on $\mathcal N_m$. The differential preserves it. We will return to the finite spaces in Section 6.

## 3. A polynomial which inserts a free argument

Set $K=q+1$. At $s=m+j$ write $z_1,\ldots,z_s$ for the site coordinates, the first $m$ acting by coefficients and the last $j$ being the free arguments. For $K+j\le l\le s$ use
$$
      P_{s,l}(Y)=\sum_{\substack{I\subseteq\{1,\ldots,s\}\\ |I|=l}}
                              \prod_{i\in I}(Y-z_i) .                          \tag{5}
$$
Multiply by $P_{s,l}(Y)Y^b$, $b\ge0$, and alternate $Y$ as a new last argument. We sum over the $j+1$ placements with the sign of the move. Denote the operation by $A_{l,b}$. Every old free degree increases by at most one, and the new argument has degree at most $l+b$.

**Lemma 3.** In the affine complex both cycles and boundaries at fixed $m$, considered over all $j$, are preserved by coefficient multiplication, last-argument contraction and the insertions (5).

**Proof.** For the first two operations this follows from (3). In applying $d$ after insertion, the terms absorbing an old free argument agree with insertion after $d$ up to the exterior convention, since (5) is symmetric on the whole old list and its coefficient action commutes with $d$. When applying this statement to a boundary from $m-1,j+1$, the same argument for a *new* argument at that source requires one more factor. In fact the vanishing below holds with the weaker threshold $l\ge q+j$ at $m,j$.

To prove the vanishing, expand according to the old free arguments chosen in (5). At least $l-j\ge q$ factors use the $m$ symmetric sites. For a term using $e$ such factors, group over their choices. In a sufficiently large homogeneous twist $c$ this coefficient on the old symmetric sites, together with the new site of degree $c+1$, is an element of $U_m\otimes U_{c+1}$. In its two-column realization it is divisible by the $e$th power of the bracket. Indeed evaluation at $m$ equal columns gives exactly that factor times the binomial coefficient and the first-coordinate padding on the old sites. Each choice of powers from the old free sites and the factor $Y^b$ can be homogenized in the remaining degree of the new site.

The action absorbing this new site is binary equivariant from $N_m(c)\otimes U_m\otimes U_{c+1}$ to $N_{m+1}(c+1)$. On the bracket-divisible input the last two factors have highest weight at most $m+c+1-2e$. Hence an input at offset $d_0$ of (4) can reach only offsets at least $d_0+e>q-1-v$. This term vanishes. At the source of a boundary we still have $l-(j+1)\ge q$, as needed. The same insertion index is available there since the total $s$ is unchanged. In the identity on a boundary one uses the formula (5) at this source with $l$ one below the usual threshold if necessary. The formula still defines the operation, and the weaker vanishing just proved applies. $\square$

## 4. The highest free coefficient

Let $\iota_h$ extract the coefficient of $Y^h$ in the last free argument. Alternation makes $\iota_h$ land in cutoff $h-1$ when applied at cutoff $h$. The following argument also applies with the cluster size $m$ replaced by $M$ and threshold $K$ by $k_0\le M$, in a single graded space of the form $\mathbb C[x]\otimes V$ with coefficient action at $M$ copies of $x$.

**Lemma 4.** Let a family of graded subspaces $A_j\subseteq\mathcal C_{m,j}$ be preserved by contractions and by insertions for $l\ge K+j$. For $h\ge K+j$,
$$
       \iota_h:A_{j+1}[h]\longrightarrow A_j[h-1]\quad\text{is onto}.          \tag{6}
$$

**Proof.** Use $l=K+j$, $b=h-l$. On the ambient space at exterior order $j$ with cutoff $h-1$ the composite $\iota_h A_{l,b}$ preserves second weight. It preserves the offset filtration (4). On a graded piece it preserves the filtration by powers of $x$. On this last diagonal we may set all $m$ cluster coordinates in the multiplier to zero. With $y_1,\ldots,y_j$ the old free arguments and $e_t$ their elementary functions, the multiplier becomes
$$
                  \sum_{t=0}^j(-1)^t\binom{s-t}{l-t}e_t(y)Y^{h-t}.            \tag{7}
$$
Use the determinant basis of increasing exponent lists $b_1<\cdots<b_j<h$. For the summand at $t$ choose $t$ of the old exponents to raise by one, and append $h-t$ before sorting. These are exactly the terms in the exterior expansion, since the elementary polynomial commutes with antisymmetrization. Repeated exponents vanish. Keep only lists containing $h$, which is then deleted.

Every resulting sorted list before deletion is dominated by the original list with $h$ appended. Indeed any sum of the $r$ largest entries that includes the new entry gains at most $t$ from the old entries and loses $t$ on the new one. If it omits the new entry, the largest old $r$ entries gain at most $r$, while replacing the smallest of these by $h$ would gain at least $r$. The partial-sum argument applies also when the new entry moves past some of the old ones. Deleting $h$ preserves dominance.

To recover the original list, either $t=0$, or the last $t$ old exponents must be $h-t,\ldots,h-1$ and precisely these must be raised. Indeed the missing $h$ first forces a raise at $h-1$, and then each missing entry forces the next raise down to $h-t$. The sorting sign is $(-1)^t$, cancelling the sign in (7). Thus every diagonal entry is positive, with at least $\binom{s}{l}$ from $t=0$. The resulting triangular operator is invertible. All filtrations and matrices are finite at fixed second weight.

The composite carries $A_j[h-1]$ to itself and is injective there. Weightwise finite dimensionality makes the restriction surjective. This proves (6). $\square$

We record two consequences.

1. Write $\mathcal Z,\mathcal D$ for the unrestricted affine cycles and boundaries. The image in the cutoff complex at $j$ equals $\mathcal D_{m,j}[c]$ if $c\ge K+j-1$. Indeed for a preimage of larger free degree $h>c$, its $\iota_h$ is a cycle at the source, of cutoff at most $h-1$ and exterior order $j$. Lift it by (6) on cycles at that source. Subtract the lift from the preimage. This kills the top coefficient in every free argument by alternation. Iteration gives the desired preimage. The zero source needs no lifting.
2. For the affine homology $H_{m,j}[c]$ of the cutoff complex, there is an exact sequence whenever $c\ge K+j-1$,
$$
 0\to H_{m,j}[c]\longrightarrow H_{m,j}[c+1]
                 \xrightarrow{\iota_{c+1}} H_{m,j-1}[c]\to0 .                 \tag{8}
$$
The last map lowers second weight by $c+1$ and the last term is zero for $j=0$. This follows from the short exact sequence of complexes for adding the exponent $c+1$, in which the quotient is the shifted preceding exterior complex with one site removed. The relevant two connecting maps vanish by (6) on cycles at exterior orders $j$ and $j-1$. The contraction formula holds with the conventional degree signs. The notation $H[c]$ refers to homology formed at the cutoff, while $\mathcal D[c]$ refers to intersection.

## 5. A filtration on the affine chart

We need to understand both cycles and boundaries at finite twist. We give the details of the passage from (6) to a filtration. For fixed $m$ use either $\mathcal Z_{m,j}$ or $\mathcal D_{m,j}$ for all $j$. Filter by (4), with the induced filtration from the ambient space. On the associated graded family at $d_0$ we have a subspace of
$$
       \mathbb C[x]\otimes V_{m,d_0}\otimes\bigwedge^j\mathbb C[y]
$$
with the coefficient action at $m$ copies of $x$ and the free variables. It is closed under contractions, insertions (5), translation and coefficients. These statements follow by passing the operations of Lemma 3 to the graded pieces. In particular, no surjectivity on an offset piece of the original differential is assumed.

We use the following recursive procedure on this graded family. At a node write
$$
       M=m+t,\quad w=d_0+\sigma,\quad r=j-t,\quad k_0=K+t,\quad 0\le k\le k_0 .
$$
The ambient polynomials have the cluster variable $x$ and $r$ free arguments. They are alternating and divisible by $\prod_{a=1}^r(y_a-x)^k$. Their second weight is total affine degree plus $w$. The coefficient action is at $M$ copies of $x$ and the free arguments. The family is closed under contractions and insertions for $l\ge k_0+r=K+j$. Initially $t=k=\sigma=0$. If $k<k_0$, divide by $(y_1-x)^k$ and set $y_1=x$, taking zero if $r=0$. This has two effects.

* Its kernel raises $k$ to $k+1$.
* Its image raises $k$ to $k+1$, $t$ to $t+1$ and $\sigma$ to $\sigma+k$. Indeed alternation supplies one extra bracket in every remaining argument after evaluation and the coefficient list acquires one more $x$.

Both families inherit the stated operations. For insertion, in a coefficient list with $r$ free arguments the multiplier (5) contains at least $l-r\ge k_0$ factors $Y-x$. This preserves the kernel step. In projecting to the image, the placement where the newly inserted variable is the restricted one disappears since $k_0>k$. The other placements give the same insertion at the new cluster size, up to an overall sign. The threshold $k_0+r$ is unchanged on this branch. Contraction in the last argument descends with the same convention as for [the bracket sequences](../binary-triples/Triples.md#2-families-of-binary-representations).

At fixed $j$ every branch terminates since at most $j$ image steps are possible and the order increases each time. At the terminal node $k=k_0=K+t$, the whole family is
$$
       W\otimes_{\mathbb C}
              \bigwedge^r_{\mathbb C[x]}\big((y-x)^k\mathbb C[x,y]\big),       \tag{9}
$$
where $W$ is the constant multiplicity space and the zeroth exterior power is $\mathbb C[x]$. More explicitly this is the space of all $W$-valued polynomials with the indicated divisibility and alternation. To see this, the $r=0$ subspace is $\mathbb C[x]\otimes W$ since it is graded, stable under differentiation and under multiplication by $Mx$ from the first elementary coefficient. At higher orders contraction by every coefficient forces the values to lie in $W$. Conversely use induction on $r$ and then on the free cutoff $h$. Below $k+r-1$ the full ambient space at $r>0$ is zero, by the bracket powers and the Vandermonde. For $h\ge k+r-1$, (6) supplies any required coefficient at exponent $h$ from the preceding order. Subtract the lift and use the smaller cutoff. This proves (9).

**Compatibility with the cutoff.** At exterior order $j$ the entire filtration just described is exact on intersections with the affine cutoff $c\ge K+j-2$. For an offset projection, a representative of free degree $h>c$ of an element of the projected cutoff has its top contraction in the kernel of the projection. This kernel, the intersection with the next offset step, is closed under insertions. Apply (6) on it to subtract a representative of its top contraction, exactly as after Lemma 4. At a bracket projection the same argument applies to its kernel, since the threshold plus the current number of free variables remains $K+j$. If there is no free argument there is no cutoff to impose. This proves the compatibility claim.

Each terminal factor at a cutoff has surjective $\partial$. Indeed in the coordinates $x,y_a-x$ the cutoff is still degree at most $c$ in each difference, and $\partial$ is ordinary differentiation in $x$. The operator preserves the filtrations and commutes with the projections. It is therefore surjective on each filtered stage and its subquotients in this construction. In particular taking $\partial$-kernels is exact along the filtration, since a lift of an element of the kernel can be corrected by an antiderivative in the preceding stage. These assertions also apply to the affine cycles and to boundaries at the cutoffs in Section 4.

## 6. Returning to finite site degrees

Write $\beta_j(s,c)=Z_{s-j,j}(c)/D_{s-j,j}(c)$ in (3). For a finite binary character at total site count $s$ encode a string $U_{sc-p-2w}$ by $x^w$, and use $y$ to mark $s$. Let $b_j(c)$ denote this polynomial series for $\beta_j$ summed over $s$. Laurent powers of $x$ are allowed.

**Proposition 5.** For $c\ge L$ and $0\le j\le v$,
$$
                     b_j(c+1)=b_j(c)+yx^{c+1}b_{j-1}(c),\qquad b_{-1}=0.     \tag{10}
$$
The coefficient module $D_{m,v}$ over $c\ge L$ has a filtration with constant multiplicities and factors of the form
$$
        U_{Mc-p-2w-kr}\otimes\bigwedge^r U_{c-k},\qquad
        M=m+t,\quad r=v-t,\quad k=K+t,\quad w=d_0+\sigma.                    \tag{11}
$$
Here $m\ge L+1$, $0\le t\le v$, and $\sigma$ is a sum of $t$ distinct integers from $0,\ldots,K+t-1$. Each factor has coefficient action by evaluation at $M$ copies of one column and the $r$ free columns before removing the brackets.

**Proof.** We call vectors killed by $\partial$ primitive. The finite terms of (3) embed into $\mathcal C_{m,j}[c]$ by dehomogenization. For $0\le j\le v+1$ this embedding identifies their primitive vectors. To verify this first work on a graded piece (4). On the affine chart primitive polynomials depend only on the differences $y_i-x$, so their degree in $x$ is at most $jc$. All of them homogenize since
$$
      (m-j)c-p-2d_0
          \ge (L-j-q)L+2v+2\ge0.                                              \tag{12}
$$
Indeed $j\le v+1$ and $v\le L-q$. As a function of $v$ the worst right hand side occurs at $v=L-q,j=v+1$ and is $L-2q+2>0$. At finite twist primitive vectors lift through the offset filtration by complete reducibility. At affine cutoff they lift by the same integration argument as for (9) on each offset piece. This proves the identification.

For cycles the statement follows directly by injectivity of the embedding on the next term. At a boundary in order $j\le v$, every affine primitive boundary at cutoff $c$ is in the image from the preceding cutoff term by Section 4, since $c\ge K+j-1$. A preimage can be made primitive by subtracting an element of the cycles at order $j+1$ with the same derivative. This is possible by Section 5 since $c\ge K+(j+1)-2$. The primitive preimage is finite by (12). Finally primitive vectors lift from the affine homology to cycles since the boundary space has surjective $\partial$. At finite twist primitive vectors of the homology lift by complete reducibility. Thus the encoding of the finite homology equals the second-weight series of primitive affine homology.

In (8) $\partial$ commutes with the last contraction on the indicated spaces because its commutator with $\iota_{c+1}$ is a multiple of $\iota_{c+2}$, zero at this cutoff. The operator $\partial$ is surjective on the leftmost term $H_{m,j}[c]$, as a quotient of the affine cycles. Taking primitive vectors is therefore exact. Accounting for the one removed site gives (10).

For (11), use the intersections and projections of Section 5 on the finite boundary spaces. They are binary equivariant since the finite operations are the offset filtration, division by invariant brackets with restriction to equal arguments, and the kernels of those restrictions. Each projection commutes with dehomogenization. On the affine side the filtration is exact at the cutoff, and also on primitive vectors. On the finite side it is exact on primitive vectors by complete reducibility. Starting with the identification for boundaries, it follows successively for the kernels and images of every projection. In detail, a primitive lift in the affine parent is already a finite primitive vector, and whether its projection is zero is detected on the chart.

At a terminal node, the affine factor (9) at cutoff $c$ is the full space with its chosen multiplicities. Its finite counterpart is contained in the corresponding homogenized space with those multiplicities. Its primitive vectors exhaust that space by the preceding paragraph. Explicitly the degree allowance in the cluster is sufficient even before removing the brackets, since
$$
   Mc-p-2w-rc
       =(m-v)c-p-2d_0+2tc-2\sigma\ge0 .
$$
Here (12) applies at $j=v$, and $K+t-1=q+t\le q+v\le L\le c$. Thus the full homogeneous space is obtained by binary equivariance. Removing the brackets gives (11), including the convention of the zeroth exterior power when $r=0$. The offsets and multiplicity spaces come from the same affine filtration at all twists. The coefficient action at each finite step follows by the offset rule (4) and by evaluation at the successive equal arguments. This proves the proposition. $\square$

## 7. Incidence at the boundary

Use the reduction and functionals of [F, Section 2](../binary-boundary/Boundary.md#2-the-shear-row-and-its-two-maps), with cohomological degrees $v-j$ in (3). The single-row reduction was justified in Section 1. Write $t_0=ab-p-2B$. We need the following vanishing for $s\le a$, $u=a-s$, $k'=b-s$, $1\le i\le\min(s,k')$, $T_i=(u+i)(k'-i)$. All statements are on highest weights $w'$ with $|w'-t_0|\le T_i$.

**Lemma 6.** The terms $C_{s-j,j}$ and the boundary $D_{s-v,v}$ have zero incidence cohomology in positive degrees on this interval.

**Proof.** For the terms, the word estimate of [F, Lemma 5](../binary-boundary/Boundary.md#4-bounding-the-rank-after-incidence) applies with $n=s-j\ge L$, $p+2d_0\le nq$. It gives, in positive degree, a loss from $ab-p$ in $w'+T_i$ of at least
$$
         2d_0+j(j-1)+3n^2/2-2nq+2>L(L-2q),
$$
since $d_0\ge1-v\ge-(L-2)$ and $L\ge2q+1\ge7$.

For (11) use the [simultaneous incidence resolution](../binary-incidence/Incidence.md#3-eliminating-the-free-factor), denoted by I. We check its estimates because here $k$ can exceed the range of I, Theorem 2. Write $P=p+2w$, $s=M+r$. After the brackets and Vandermonde are removed, the section degrees are $Mc-P-kr,c+1-r-k$. Both are nonnegative for $c\ge s$ by Section 6 and $M\ge k$. In I (6) the line degree at resolution order zero is
$$
          M(r+k-1)-P-kr\ \ge\ M(k-1)-P\ \ge0 .
$$
Indeed $2\sigma\le 2tq+t(t+1)$ and $M(k-1)=(m+t)(q+t)$, with $m\ge L+1$. At order $z\le M$, the middle projective twist is $a+b-s+1-r-k-z\ge i+1-k\ge -(s-i)$, so the middle space gives no positive cohomology. Consequently positive total degree requires top cohomology on the last projective space and
$$
                  y_0=M-z\le k-2,\qquad i\ge z\ge m-q+1 .
$$
The signed loss from $ab-p$ in $w'+T_i$ in I (8) is
$$
      2w+(s-y_0)^2+z+r(2k-1)+F',\qquad F'=i(2u+i-2k+3+2y_0).
$$
We have $F'\ge z(M+y_0-2k+3)$ even if the latter expression is negative, since the quadratic is increasing for $i\ge z$ by $2(M-k)+3>0$.

For nonnegative line degree the loss is thus at least
$$
           2(1-v)+2z(M-k+2)
              \ \ge\ 2(1-v)+2(L-q+1)^2>L(L-2q).
$$
At degree $-1$ there is no cohomology. For degree at most $-2$ the true loss, by the same substitution as [I, Section 4](../binary-incidence/Incidence.md#4-weight-exclusion), is
$$
       -2(p+w)+(s-y_0)^2+z-r+2(r+1)y_0+2+F'+2M(k-2).
$$
The last two terms involving $F'$ and $M$ together are at least $M^2-M+y_0(2k-3-y_0)\ge M^2-M$. Also $(s-y_0)^2+z-r\ge z^2+z>M$ since $z\ge m-q+1$, $m\ge L+1>2q$ and $M=m+t\le m+L$. This gives loss greater than $M^2-2(p+w)\ge L(L-2q)$, using $p+w\le Lq+tL$. This proves the exclusion in every case. The long exact sequences of the filtration prove the lemma. $\square$

As in [F, Section 4](../binary-boundary/Boundary.md#4-bounding-the-rank-after-incidence), define
$$
 R_s(c)=\sum_{j\ge v+1}(-1)^{j-v-1}C_{s-j,j}(c)-D_{s-v,v}(c).
$$
After taking incidence first, internal ranks in this alternating tail cancel. The only rank to subtract is the one out of order $v+1$, bounded by incidence degree zero of $D_{s-v,v}$. By Lemma 6 the latter equals its Euler character on the interval. Above $a$ sites the formula is exact without incidence. The [common-root identity V (6)](../binary-veronese/Veronese.md#2-the-two-complexes) applies to the filtered terms and to (11) with the section degrees just checked. Positivity of the functionals in F therefore gives
$$
 \begin{aligned}
 P(n,c)&=[U_{nc-p-2B}]\sum_{s\le n} R_s(c)\operatorname{Sym}^{n-s}U_c,\\
                  T-S&\ge P(b,a)-P(a,b).                                    \tag{13}
 \end{aligned}
$$

## 8. Changing the degree at every exterior order

Encode $N_s(c)$ as in Proposition 5 by $N(y,x)$, independent of $c$. Put
$$
       G_c=\prod_{l=0}^c(1-yx^l)^{-1},\qquad
       \mathcal P_c=(-1)^{v+1}
                     \left(N-G_c\sum_{j=0}^v(-1)^j b_j(c)\right).
$$
For $n,c\ge L$ we have
$$
                  P(n,c)=[y^n x^B]\mathcal P_c.                               \tag{14}
$$
Indeed the character $R_s$ equals the signed sum of the homology at $j>v$. The full Koszul Euler character convolved with the symmetric series gives $N_n(c)$. In the remaining terms each string at $s=m+j$ in $\beta_j$ starts at an offset $w\le q-1-v+jc$ by (4) and the tensor product rule. Hence its other endpoint in the binary first difference has second weight
$$
              sc-p-w+1\ge Lc-p-q+v+2>B
$$
by (1). Only the first endpoint contributes, as in [F (16)](../binary-boundary/Boundary.md#5-changing-the-degree-using-only-the-first-relations). The requested weight is nonnegative since $L^2\ge p+2B$.

At degree $L$ we have $P(n+1,L)\ge P(n,L)$ for $n\ge L$. In fact choose the first $v+1$ modules of an equivariant minimal free resolution of $N(L)$ over $\operatorname{Sym}(U_L)$. They are generated by the Koszul homologies at $j=0,\ldots,v$, by successive homogeneous lifts and the Koszul long exact sequence as in F, Lemma 7. The sign in (14) gives exactly the multiplicity of $U_{nL-p-2B}$ in the kernel in the last free module. Multiplication by the highest binary generator is injective on that kernel and takes highest vectors to highest vectors of the required next weight.

To pass from $L$ to $c$ put
$$
         E=G_c/G_L,\qquad e_t=e_t(yx^{L+1},\ldots,yx^c)
$$
with $e_t$ the elementary symmetric polynomial and $e_0=1$. Iterating (10) gives
$$
 b_j(c)=\sum_{t=0}^j b_{j-t}(L)e_t,\qquad
 \mathcal P_c-\mathcal P_L=
        \sum_{i=0}^v b_i(L)G_L\,(-1)^{v-i}
                          \left(E\sum_{t=0}^{v-i}(-1)^t e_t-1\right).           \tag{15}
$$
At a fixed multiset of parts from $0$ through $c$, with $z$ distinct sizes greater than $L$, the scalar after removing $b_i(L)$ is zero for $z=0$. For $z>0$ it is
$$
        (-1)^{v-i}\sum_{t=0}^{v-i}(-1)^t\binom zt=\binom{z-1}{v-i}.
$$
Indeed $e_t$ chooses the marked sizes by deleting a copy of each. Thus the coefficient at height $H$ of that factor is precisely the [marked partition polynomial](../binary-jets/Jets.md#1-the-comparison) $F_{v-i+1,L+1}(H,c)$.

**Conclusion.** Write $b_{i,s}(x)=[y^s]b_i(L)$ and
$$
             M_j(s)=F_{j,L+1}(b-s,a)-F_{j,L+1}(a-s,b).
$$
The [marked comparison](../binary-jets/Jets.md#5-the-alternating-sums-in-the-ordinary-comparison) gives $M_j(s)\succeq0$ coefficientwise for every $s\ge L$. Equations (13)–(15) and the fixed-degree injection prove
$$
             \boxed{\quad T-S\ge[x^B]\sum_{i=0}^v\sum_{s=L}^b
                              b_{i,s}(x)M_{v-i+1}(s)\ge0.\quad}                \tag{16}
$$
This proves Theorems 2 and 1. $\square$

The choice of the auxiliary degree $L$ keeps the highest-weight comparisons uniform. At $v=1$ the different argument in F permits smaller auxiliary degrees, which can improve the numerical lower bound.

The proof requires one shear cohomology row after truncation. The insertion in Lemma 3 kills the term in which the new site is absorbed on that row. With multiple rows it would also be necessary to control how that term acts on cochain representatives and their connecting maps. The unrestricted conjecture remains open.

## 9. A strict family with both parameters growing

**Corollary 7.** Take $q\ge7$ odd, $v\ge2$, $\nu=(q^v,2^{L-2-v})$ with $L\ge v(q-3)+2$ and $v\le L-3$. Let $H=a-L\ge v+1$ and
$$
              B=(v+1)L+H+\binom{v+1}{2}+2-v,\qquad A=ab-B-p.
$$
Assume (1). Then $T>S$ at every $b>a$. For example one may take $v=q$, $L=4q^2$, $H=L$. For these parameters (1) follows from $2B\le 8q^3+17q^2$ and $L(L-2q)=16q^4-8q^3$. The shape is a partition since $p+2B\le L^2<ab$.

**Proof.** Use $h=2$, $d_0=2-v$ and
$$
              \rho=((q-1)^v,2^{L-1-v}).
$$
This is an internal pair of cost at most $2B$. Its offset is minimal in (4). At $s=L+1$ the multiplicity of this offset among the generators is at least $I_{L+1}-I_L$, where $I_m=\dim(\mathbf S_\rho E_m)^{\mathfrak S_m}$. Indeed multiplication from $L$ sites can reach this offset only from the same offset, through a single binary top component.

Write $\alpha=((q-3)^v)$. At $L$ sites remove a determinant square from $\rho$, leaving $\alpha$. At $L+1$ sites pad by one zero and remove the same square, leaving the rational label $[\alpha,(2)]$. Both twists are trivial on permutations. As in the [stable centered calculation](../binary-interaction/Interaction.md#2-computing-the-stable-numbers), apply the [rational Cauchy identity](../mixed-center/Mixed.md#1-rational-cauchy-identity) with an alphabet $X$ of size $v$ and one letter $z$. We obtain $I_L$ and $I_{L+1}$ as the respective coefficients of $s_\alpha(X)$ at $z^0,z^2$ in
$$
                 \prod_{x\in X}(1-xz)
                     \prod_{\deg M\ge2}(1-M)^{-1},
$$
where $M$ runs over monomials in $X,z$. Indeed the degree is at most $|\alpha|+2\le L$, so products of site sums have independent leading terms on distinct sites. Centering removes the degree-one generators, and $E_m$ is self-dual.

The first product cancels just the generators $xz$. The generator $z^2$ already supplies $I_L$ at $z^2$. The generators of type $\operatorname{Sym}^2 X$ times $z^2$ give an additional copy of $\alpha$ together with pure quadratic generators in $X$. In detail, put $d=q-3$ even. The symmetric algebra of the pure quadratic generators contains the label $(d^{v-1},d-2)$, by multiplying the leading principal minor of size $v-1$ of a symmetric matrix by the $(d-2)/2$ power of its determinant. Tensoring with $\operatorname{Sym}^2 X$ gives $\alpha$ by Pieri. All remaining factors after cancellation form symmetric algebras of genuine representations. Hence $I_{L+1}-I_L\ge1$.

In (16) use $i=0,s=L+1$. The common rectangle cancels in $M_{v+1}(L+1)$. On the target side take the $v+1$ distinct sizes $L+1,\ldots,L+v+1$ and fill to height $H$ with ones. The width is at most $a$ and the area is $B-d_0$. Its weight is one. On the source side any extra diagram must have width at least $a+1$ and another $v$ distinct sizes at least $L+1$ to contribute. Its area is at least $B-d_0+1$. Thus the indicated term of (16) gives at least one. $\square$

For example, at $q=7$, $v=2$, $L=22$, $H=8$, $a=30$, $b=31$, we get $\lambda=(803,77,7,7,2^{18})$. The centered dimensions at $L,L+1$ are $4,19$, and the marked coefficient used in the proof is one. Thus this term gives a lower bound of $15$. The [ordinary calculation](ordinary.txt) gives $S=504582088743079010$, $T=823612303662841588$. Both multiplicities are changed by the finite site degree.
