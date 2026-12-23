# A comparison for arbitrary lower rows in the ordinary Foulkes conjecture

Research draft of 23 December 2026. Work over $\mathbb C$. This proof and the input arguments await independent mathematical review.

## 1. Statement

Let $b>a$ and $\lambda=(A,B,\nu)\vdash ab$, with $4\le L=\ell(\lambda)\le a$, $q=\lambda_3\ge3$, $p=|\nu|$. Write
$$
               S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$

**Theorem 1.** We have
$$
                  \boxed{\qquad 2B\le L(L-2q)\quad\Longrightarrow\quad T\ge S.\qquad}       \tag{1}
$$
There is no assumption on the drops between rows, the number of distinct lengths, $b-a$ or $a-L$. The argument concerns ordinary multiplicities. It does not establish injectivity of the canonical map. The unrestricted ordinary conjecture remains open.

The [insertion argument for one shear degree](../binary-creation/Creation.md), denoted by J, handles at most two distinct lengths below row two. A polynomial there inserts a free binary argument and preserves cycles on a single row. The difficulty with several rows is that absorbing the inserted argument may give a coboundary whose choice of primitive affects a later differential.

We transfer the full differential to the shear cohomology spaces. We prove that every component of the resulting error of insertion vanishes by a binary weight bound. The number of opportunities to absorb an old argument increases as we pass to a lower row, and each such absorption makes one more bracket count towards the bound. We then use the initial components of cycles and boundaries in the filtration by the number of symmetric sites. At the incidence step we need only the initial components of the boundaries at total degree zero. The remaining terms can be compared at a common smaller site degree.

## 2. Reduction and notation

Assume the numerical hypothesis in (1), so $L\ge 2q+1$. Put $V=L-q$, $t_0=ab-p-2B$ and $U_c=\operatorname{Sym}^c\mathbb C^2$. We use the complexes of [the repeated-root calculation](../binary-veronese/Veronese.md#2-the-two-complexes), denoted by R, and [the tableau reduction](../binary-tableaux/Tableaux.md#4-reducing-the-obstruction-to-one-shear-degree), denoted by C.

At $m$ symmetric sites of degree $c$, take the Lie algebra cochains for the shears adding the first two letters to transverse letters in $\operatorname{Sym}^m(\operatorname{Sym}^c\mathbb C^L)$, extracting transverse type $\nu$. Quotient by the degree-zero invariant subcomplex. Take the good truncation through degree $V$, using the kernel there. Write $\mathcal A_m(c)$ for this complex with differential $\delta$. It has nonzero cohomology only at $1\le v\le V$. Let $N_m^v(c)=H^v(\mathcal A_m(c))$. At site count $s$ take the total complex
$$
            \mathcal T_s(c)=\bigoplus_{m+j=s}\mathcal A_m(c)\otimes
                                                   \bigwedge^j U_c,            \tag{2}
$$
with exterior degree $-j$. Its other differential $d$ multiplies one free binary site into the symmetric sites, with the usual exterior signs and the factor $(-1)^{\text{shear degree}}$. Thus $\delta d+d\delta=0$. The total degree at $(m,v)$ is $\ell=v-j$. Filter by $m$ at least a threshold. The first page is
$$
               E_m^\ell(s,c)=N_m^v(c)\otimes\bigwedge^j U_c,
                       \qquad j=s-m,\quad v=\ell+j .                          \tag{3}
$$
We take zero outside the indicated ranges. An interval $[a_0,b_0]$ of the filtration means the subquotient retaining just $a_0\le m\le b_0$. We use also intervals with no upper bound. The interval endpoints are independent of $s$.

By [J, Section 2](../binary-creation/Creation.md#2-the-module-at-a-single-shear-degree), for $c\ge L$ the terms in (3) have $m\ge L$. The offset filtration of $N_m^v(c)$ has factors
$$
 U_{mc-p-2d_0}\otimes W_{m,v,d_0},\qquad
          d_0=h-v,\qquad 1-v\le d_0\le q-1-v .                               \tag{4}
$$
In particular $p+2d_0\le Lq-2v-2$. The coefficient action on each factor is evaluation at $m$ copies of a cluster column $X$. Multiplication by any symmetric multilinear binary polynomial on $s$ sites raises $c$ by one. This action preserves the filtration of (2) and commutes with its differential. All coefficient and site operations used on the cochains commute with the shears, so descend through the quotient and truncation.

For $L\le s\le a$ take $u=a-s$, $k'=b-s$, $1\le i\le\min(s,k')$, $T_i=(u+i)(k'-i)$. Let $\mathcal I_i$ be the incidence complex of R (5) in nonnegative degrees and $\chi_i$ its Euler character. Its degree $i-l$ term on a coefficient module $N$ is $N(a+b-s-l)\otimes F_l$ with $F_l$ fixed. Use the functional
$$
 [U_{t_0}]\, Z\,\big(\operatorname{Sym}^{k'-i}U_{u+i}
                              -\operatorname{Sym}^{u-i}U_{k'+i}\big)
$$
on a binary character $Z$, interpreting a negative symmetric order as zero. This is nonnegative on genuine characters and only uses highest weights $w'$ with $|w'-t_0|\le T_i$, by [R, Section 7](../binary-veronese/Veronese.md#7-the-ordinary-inequality). For $a<s\le b$ omit incidence, take $c=a$ and use $[U_{t_0}]\,Z\operatorname{Sym}^{b-s}U_a$.

The sum of these functionals on
$$
                 \sum_{\ell<0}(-1)^{\ell+1}H^\ell(\mathcal I_i\mathcal T_s)    \tag{5}
$$
is a lower bound for $T-S$. Indeed C (11) gives this assertion before the good truncation. At shear degree $v>V$, a negative total degree requires $j\ge v+1$. By C (12) and the bound on the second offset $d_0\ge-v$ even for the higher degrees, the loss is at least
$$
                    j(j-1)-2v\ge v(v-1)\ge (L-q+1)(L-q)>2B.
$$
Thus the quotient above $V$ has zero strictly negative cohomology in the required interval. Inclusion of the truncation induces isomorphisms there by the long exact sequence. We have made no separation assumption among the remaining rows.

## 3. Initial components and transfer of the differential

For a fixed interval of (2) and a position $m$ in it, write $Z_m^\ell$ for the classes in (3) which are first components of cycles supported at positions at least $m$. Write $D_m^\ell$ for the classes which are first components of boundaries with all positions below $m$ zero. Their preimages may begin earlier in the interval. These spaces also have descriptions independent of any splitting. The first is the image of cohomology of the suffix starting at $m$ in (3). The second is the kernel of the map from (3) to cohomology of the prefix ending at $m$. In particular they are natural for filtered chain maps and $Z_m^\ell/D_m^\ell$ is the associated graded of total cohomology.

We give the transfer formulas to specify all uses of representatives. At each $m,c$ split the vertical complex $\mathcal A_m(c)$ into representatives for its cohomology and contractible pairs, equivariantly for the binary group. Use inclusion $i_0$, projection $p_0$ and homotopy $h_0$ of degree $-1$, so
$$
 p_0i_0=1,\qquad 1-i_0p_0=\delta h_0+h_0\delta,\qquad
 h_0^2=h_0i_0=p_0h_0=0.
$$
Use these maps independently of the exterior arguments. On (3) there is a differential $\mathsf d$ strictly increasing $m$, and chain maps in both directions between this complex and (2), given by
$$
 I=(1+h_0d)^{-1}i_0,\qquad
 P=p_0(1+dh_0)^{-1},\qquad \mathsf d=p_0dI=Pd i_0 .                            \tag{6}
$$
All expansions are finite since $d$ increases $m$. For instance, $I=i_0-h_0dI$ gives
$(1+h_0d)(\delta+d)I=i_0\mathsf d$ by the homotopy identity and anticommutation. The dual calculation gives $P(\delta+d)=\mathsf d P$. Also $PI=1$ by the side conditions. Thus $\mathsf d^2=0$, and these maps induce the identity on the first page. They give filtered quasi-isomorphisms on every interval by its finite filtration. In particular $Z_m^\ell,D_m^\ell$ can be computed simply as the leading terms for $\mathsf d$, which has no differential preserving $m$.

One consequence for any such finite filtration is the identity of characters
$$
 \sum_{\ell<0}(-1)^{\ell+1}H^\ell
    =\sum_{m,\,\ell<0}(-1)^{\ell+1} E_m^\ell-\sum_m D_m^0 .                   \tag{7}
$$
Indeed in (6) the ranks within the strictly negative part cancel. Only the rank from $-1$ to zero is subtracted. Its associated graded is the sum of the indicated boundary spaces. The same statement holds for a filtered complex with any finite-dimensional vertical terms by splitting those terms in the same manner.

## 4. The insertion across different shear degrees

Use the first-coordinate chart for each site and let $z_1,\ldots,z_s$ be its second coordinates. In the presence of transverse letters this notation means multiplication by the indicated binary coordinates at the sites. Define
$$
    P_{s,l}(Y)=\sum_{|J|=l}\prod_{\alpha\in J}(Y-z_\alpha),\qquad
                      J\subseteq\{1,\ldots,s\}.                               \tag{8}
$$
Use $l,b'\ge0$, $l\le s$, $l+b'\le c+1$. Append $Y$ as a new last exterior argument, multiply by $P_{s,l}(Y)Y^{b'}$, and alternate by summing over the $j+1$ possible placements with the sign of the move. Multiply the result at cochain degree $u'$ and exterior order $j$ by $(-1)^{u'+j}$. Homogeneously, pad each old slot to one extra degree by its first coordinate and use degree $c+1$ at $Y$. This gives an operator $A$ from (2) to the corresponding complex at $s+1,c+1$ of degree $-1$, preserving $m$. Primes below denote the latter complex.

Write
$$
       B_A=(\delta'+d')A+A(\delta+d).
$$
The vertical terms cancel. In the horizontal terms, absorbing any old argument cancels with doing so before insertion. This uses symmetry on all $s$ old sites in (8) and the change of sign at $j-1$. More precisely, in the convention in which exterior products are unnormalized alternating tensors, expansion of the exterior differential of an appended product has one new term with sign $(-1)^j$. Every other term has the old exterior sign. Thus $B_A$ just absorbs $Y$ with the indicated multiplier. It increases $m$ by one. These formulas hold on each interval.

**Lemma 2.** The operator $\mathsf A=P'AI$ on (3) has degree $-1$ and preserves the filtration. Its component at the same $m$ is the original insertion on vertical cohomology. At every input with $l\ge q+j$,
$$
                 \mathsf d'\mathsf A+\mathsf A\mathsf d=P' B_A I=0.           \tag{9}
$$

**Proof.** The first assertions and the identity follow from (6). We prove vanishing on each summand in its expansion. Suppose $i_1$ old arguments are absorbed before $B_A$ and $i_2$ afterwards. Put $r=i_1+i_2$. The output of this term is at
$$
              m'=m+r+1,\qquad v'=v-r,\qquad j'=j-r .
$$
We may restrict to nonzero first-page positions. In expanding the exterior differential fix the ordered choices of old arguments to be absorbed. This can be done on the alternating tensors, using labelled free arguments and leaving the final alternation implicit. The vertical homotopies act only on the symmetric cochains.

Fix the $j-r$ old arguments which remain free throughout. Expand in their coordinates, taking their input monomials separately. At $B_A$ there are $m+i_1$ symmetric slots and $i_2$ further old slots still to be absorbed. Among these two groups together, (8) uses at least
$$
                        e\ge l-(j-r)\ge q+r
$$
brackets with $Y$. To see the weight bound, fix the chosen subset of the $i_2$ labelled slots and of the surviving arguments, grouping the choices on the $m+i_1$ symmetric slots. The part multiplying the symmetric slots is a symmetric multilinear coefficient. Its binary module is $U_{m+i_1}$ by evaluation at equal columns. If $e_0$ such slots were chosen, evaluation gives the $e_0$th bracket power times first-coordinate padding and a binomial coefficient. Each chosen labelled slot still to be absorbed supplies another bracket. Factors from the surviving arguments can be expanded into coefficients of the remaining powers of $Y$.

Thus the multiplier on the nonsurviving slots and $Y$ belongs to the subspace of
$$
                  U_{m+i_1}\otimes U_1^{\otimes i_2}\otimes U_{c+1}
$$
divisible by the specified $e$ brackets. This subspace has highest weights at most $m+r+c+1-2e$, since the brackets are invariant. All maps on these slots and the original symmetric cochains, including every homotopy, are binary equivariant with the multiplier regarded as an input. The $r$ absorbed old arguments each supply $U_c$. An original string of offset $d_0$ in (4) can therefore reach only highest weights at most
$$
       mc-p-2d_0+rc+m+r+c+1-2e
                    =(m+r+1)(c+1)-p-2(d_0+e).
$$
But $d_0+e\ge1-v+q+r>q-1-(v-r)$. This excludes every output string in (4). The estimate holds before summing the choices and proves (9). $\square$

We emphasize why the $i_2$ slots were included. At the intermediate step a coboundary need not be zero as a cochain. The estimate uses all brackets available **at the eventual output**, even when some slots are absorbed after a homotopy.

**Corollary 3.** At fixed $m,v$ and fixed interval, vary $s=m+j$ and $\ell=v-j$. Leading cycles and boundaries are preserved by the insertion on (3) for $l\ge K+j$, where respectively
$$
        K_Z=q,\qquad
        K_D=q+\min(m-L,V-v+1).                                                 \tag{10}
$$
We only use $K_D$ for $m\ge L+1$, since at smaller $m$ all boundary spaces are zero.

**Proof.** A transferred cycle with first component at $m$ has no more than $j$ free arguments in any position. Apply (9) to the entire cycle on its suffix. For a boundary, work in the prefix ending at $m$ and take a transferred preimage of degree $\ell-1$. At position $m'\le m$ its exterior order is $j+m-m'$ and its vertical degree is $v-1+m-m'$. Nonzero terms require $m'\ge L$ and vertical degree at most $V$. This gives (10) and (9) now applies to the entire preimage. The leading term of its boundary transforms up to sign by ordinary insertion. $\square$

For either choice $K\le m$, $m-K\ge L-q$ and $K+v\le L+1$. For nonzero boundaries $K_D\ge q+1$. Coefficient multiplication, binary changes of variables and contraction in the last free argument preserve the appropriate leading spaces by naturality. For contraction this uses the same exterior convention as in J, up to the sign for a map of degree one. All these assertions use the same interval endpoints when the total number of sites changes.

## 5. Restriction to a bound on the free degrees

Take direct limits by multiplying by all first coordinates as $c$ increases. The first page embeds into its limit by (4), and the limit is exact, including for the constructions of $Z,D$ by the prefix and suffix maps. Write $\mathcal T_s$ for the limit of (2), $\mathcal N_m^v$ for the limits of the vertical cohomologies. The first page has terms
$$
                  \mathcal E_m^\ell=\mathcal N_m^v\otimes
                                                \bigwedge^j\mathbb C[y].
$$
On the associated graded of $\mathcal N_m^v$ we have $\mathbb C[x]\otimes W_{m,v,d_0}$ with initial second weight $d_0$ by (4). The binary raising operator becomes infinitesimal simultaneous translation $\partial$. On the polynomial factors it differentiates in all affine coordinates together.

Use $[c]$ for the cutoff at degree at most $c$ in each free argument, with the symmetric part unrestricted. For a subspace of $\mathcal E_m^\ell$ this means intersection. The cutoff is a subcomplex $\mathcal T_s[c]$ since the outer differential absorbs a free argument. It is different from the finite complex $\mathcal T_s(c)$. We will compare them in Section 6.

Write $\mathcal Z_m^\ell,\mathcal D_m^\ell$ for the unrestricted leading subspaces in $\mathcal E_m^\ell$. They are closed as families at fixed $m,v$ under the insertions of (10), contractions, translation and symmetric polynomial multiplication on all the sites. Indeed the leading operations of Corollary 3 agree on the affine chart at every sufficiently large twist. For polynomials use products of the elementary coefficients. No compatibility of the higher terms of $\mathsf A$ with the transition maps is needed.

Here are the two consequences from [J, Lemma 4 and Section 5](../binary-creation/Creation.md#4-the-highest-free-coefficient) used below. For either such family write $A_j$ for the leading space at $j$ and take its $K$ from (10).

1. Extraction $\iota_h$ in the last argument maps $A_{j+1}[h]$ **onto** $A_j[h-1]$ for $h\ge K+j$. Indeed use (8) with $l=K+j$, $b'=h-l$ followed by extraction. Up to an overall sign this is triangular with positive diagonal on the ambient cutoff, first by offset and cluster degree, then by dominance of the exterior exponent list. The diagonal contains $\binom{m+j}{l}>0$. Since the composite preserves $A_j[h-1]$ and is invertible in each finite second weight, its restriction is onto.
2. At $c\ge K+j-2$, the filtration of J on $A_j$ remains exact at cutoff $c$. First take offsets. On a graded piece start with cluster variable $x$, $j$ free variables, $k=t=\sigma=0$. At step $k<K+t$ divide by $(y_1-x)^k$ and set $y_1=x$, using zero when no free variables remain. The kernel increases $k$ by one. The image increases $k,t$ by one and adds the old $k$ to $\sigma$. The terminal factors at the cutoff are full alternating polynomials with constant multiplicity spaces, divisible by $\prod_{\alpha=1}^r(y_\alpha-x)^k$, where
$$
     M=m+t,\quad r=j-t,\quad k=K+t,\quad w=d_0+\sigma,\qquad
     \sigma=\text{sum of }t\text{ distinct members of }\{0,\ldots,K+t-1\}.     \tag{11}
$$
The initial second weight is $w$ and coefficients act at $M$ copies of $x$ and $r$ free arguments. The threshold plus the number of free arguments stays $K+j$. In particular the proof in J applies with either $K$ in (10). The kernel of each projection retains the insertion operation, so assertion 1 removes excess degree from a representative of a cutoff element of the image. At a terminal node contraction forces the coefficient values into the multiplicity space at order zero, and assertion 1 realizes every allowed highest free coefficient successively. The order-zero space is full over $\mathbb C[x]$ by translation and the first elementary coefficient $Mx$. In coordinates $x,y_\alpha-x$, translation differentiates in $x$ alone and is onto at each terminal cutoff. Hence $\partial$ is onto at each stage and the filtration stays exact on taking $\ker\partial$.

For $\ell\ge-1$, $j\le v+1$ so $K+j-2\le L$ in both cases. We must still show that intersections with the affine cutoff compute leading spaces of the **complex** with that cutoff.

**Lemma 4.** Fix $c\ge L$ and any interval.
* At $\ell\ge-1$ the leading cycles of $\mathcal T_s[c]$ are $\mathcal Z_m^\ell[c]$.
* At $\ell\ge0$ the leading boundaries of $\mathcal T_s[c]$ are $\mathcal D_m^\ell[c]$.
* For $\ell\ge0$ there are exact sequences
$$
 0\longrightarrow H^\ell(\mathcal T_s[c])\longrightarrow H^\ell(\mathcal T_s[c+1])
 \xrightarrow{\iota_{c+1}}H^{\ell+1}(\mathcal T_{s-1}[c])\longrightarrow0 .     \tag{12}
$$
Here and below a negative site count gives zero. Sequence (12) stays exact on taking $\ker\partial$.

**Proof.** Use (6) afresh on the affine complex, choosing second-weight graded splittings in the symmetric cochains, the same at every exterior order. These need not preserve translation. They preserve every free cutoff. The maps in (6) commute with last-argument contraction up to the degree signs, since the outer operation absorbs the first argument of an alternating tensor and the splittings leave all free arguments alone. Thus they compute leading spaces and cohomological contraction maps at the cutoff. In this proof work on the transferred complex.

We prove the first assertion together with surjectivity of contraction **on cycles** from cutoff $c+1$, degree $\ell$, to cutoff $c$, degree $\ell+1$, one site fewer, for $\ell\ge-1$. Induct on interval length simultaneously for all cutoffs and site counts. It suffices to use finite intervals, since $m\le s$ and we can truncate at an arbitrarily large common upper endpoint. The empty interval is immediate.

Given a cycle with prescribed leading term in cutoff $c$, let $h>c$ be its highest free degree, if any. Its $\iota_h$ is a cycle in cutoff $h-1$ by alternation and is supported in a strictly shorter suffix. By the second induction assertion on that suffix lift it to a cycle in cutoff $h$. Subtract this lift extended by zero to the original interval. This removes degree $h$ in every free argument, preserving the leading term. Repetition proves the first assertion for the interval.

For cycle surjectivity, take the first nonzero component of the desired cycle, at vertical degree $v$ and exterior order $j-1$, where $j=v-\ell$. It is in the unrestricted leading family at cutoff $c$. Use assertion 1 above on $\mathcal Z$ with $h=c+1\ge q+j-1$, and then the first assertion just proved to realize the lifted component by an actual cycle at cutoff $c+1$ in this suffix. Subtract its contraction and continue at the later positions. This completes the induction.

For the boundary assertion use the prefix ending at $m$. The given unrestricted boundary has only the component at $m$, in cutoff $c$. Take an unrestricted preimage of degree $\ell-1$. If it has highest free degree $h>c$, its $\iota_h$ is a cycle in cutoff $h-1$. Lift to a cycle in cutoff $h$ by the preceding surjectivity at degree $\ell-1\ge-1$ and subtract to lower the excess degree of the preimage. Iterating proves the assertion.

Finally the quotient of successive cutoff complexes is the complex with one less site, shifted by extraction of the largest free exponent. Cycle surjectivity at degrees $\ell-1,\ell$ kills both connecting maps around (12). Translation commutes with extraction here since the commutator involves only the coefficient at $c+2$. For every interval $\partial$ is onto on cutoff cohomology at $\ell\ge0$. Indeed the associated graded pieces are the quotients $\mathcal Z_m^\ell[c]/\mathcal D_m^\ell[c]$ with their natural translation action, and on the numerators surjectivity was proved in assertion 2. This argument uses the original filtered complex, independently of the affine splittings. Surjectivity on the left in (12) gives exactness on $\ker\partial$ by correcting lifts. $\square$

## 6. From the affine cutoff to finite degree

Call a vector primitive when it is killed by $\partial$. At finite twist these are binary highest vectors. For a binary string $U_{sc-p-2w}$ use the monomial $y^sx^w$ to record its site count and second weight. Write $b^\ell(c)$ for the resulting series on $H^\ell(\mathcal T_s(c))$ over all $s$. Negative powers of $x$ are allowed.

**Proposition 5.** For $c\ge L$ and $\ell\ge0$,
$$
               b^\ell(c+1)=b^\ell(c)+yx^{c+1}b^{\ell+1}(c).                  \tag{13}
$$
At fixed $s=m+v$, the finite leading boundaries $D_m^0$ as a coefficient module in $c\ge L$ have a filtration with constant multiplicities and factors
$$
       U_{Mc-p-2w-kr}\otimes\bigwedge^r U_{c-k},\qquad
       M=m+t,\quad r=v-t,\quad k=K_D+t,\quad w=d_0+\sigma,                    \tag{14}
$$
using (11) at $j=v$. Take the zeroth exterior power to be the trivial representation even if $k=c+1$. The coefficient action is multiplication at $M$ equal columns and the $r$ free columns before removing the brackets.

**Proof.** Dehomogenization maps the finite complex to the affine cutoff. For $\ell\ge-1$ it identifies the primitive vectors on the first pages. In fact, on each offset piece, an affine primitive polynomial depends only on the $j$ differences $y_i-x$ and has degree at most $jc$ in $x$. All such polynomials homogenize since
$$
 (m-j)c-p-2d_0\ge(L-j-q)L+2v+2\ge L-2q+2>0 .                                 \tag{15}
$$
Here $j\le v+1$ and $v\le L-q$, so the minimum on the right occurs at $v=L-q,j=v+1$. At finite twist the offset filtration is exact on primitive vectors by complete reducibility. At the affine cutoff the same follows from surjectivity of $\partial$ on each offset piece by integration in $x$.

For **every interval** dehomogenization identifies primitive vectors on cohomology in degrees $\ell\ge0$. Induct on interval length, taking the first position $m$ and the remaining suffix $J$. Suppress $s,c$ and write $H^\ell$ for the cohomology of the interval, $H^\ell_J$ for that of the suffix. Compare the exact sequences
$$
 E_m^{\ell-1}\longrightarrow H^\ell_J\longrightarrow H^\ell
                       \longrightarrow E_m^\ell\longrightarrow H^{\ell+1}_J
$$
at finite degree and affine cutoff. At finite degree passing to primitives is exact. For exactness at the three interior terms on the affine side it suffices that the kernels of the first three arrows have surjective $\partial$, since we can then correct lifts. The first kernel is the leading cycle space at $m$ in degree $\ell-1$, which has this property even at $-1$ by Lemma 4 and Section 5. The next two kernels are images of $E_m^{\ell-1}$ and $H^\ell_J$, respectively. Both sources have surjective $\partial$ by the offset calculation and Lemma 4. This proves exactness. The four outside vertical maps on primitives are isomorphisms by the first-page calculation and induction, hence so is the middle one.

Apply this to (12) at the full interval. The removed argument has second weight $c+1$, giving (13). Apply the comparison also to the prefix ending at $m$. Taking the kernel of $E_m^0\to H^0(\text{prefix})$ identifies the primitives of $D_m^0$ with those of $\mathcal D_m^0[c]$ by Lemma 4. This last step only needs the stated comparison at degree zero.

To obtain (14), carry out the offset and bracket projections of Section 5 on these finite boundary spaces. They are binary equivariant, using division by an invariant bracket and restriction to equal columns. Vanishing and divisibility are detected on the first-coordinate chart by homogeneity. As in [J, Proposition 5](../binary-creation/Creation.md#6-returning-to-finite-site-degrees), the primitive identification passes to successive images and kernels. Indeed primitive lifts exist by exactness of the filtrations on primitives on both sides, and testing whether the projection of a lift vanishes gives the same answer on the chart.

At a terminal factor the cluster degree before removing the brackets is sufficient, since
$$
             (M-r)c-p-2w=(m-v)c-p-2d_0+2tc-2\sigma\ge0.
$$
Use (15) and $K_D+t-1\le L$, so $\sigma\le tL$. If $r>0$, then $k+r-1\le L$, allowing the brackets and alternation at the free sites. The full homogeneous space with the multiplicities of (11) therefore has exactly the primitives obtained above. Complete reducibility gives the full factor. Removing the brackets now gives (14). Multiplicities are constant by the unrestricted affine construction, and coefficient multiplication passes to each factor by evaluation. $\square$

## 7. The boundary after incidence

Let $L\le s\le a$ and take the parameters of Section 2. All incidence claims in this section are on the binary highest weights $|w'-t_0|\le T_i$. This restriction is exact by complete reducibility. Let $H_i^d$ denote incidence cohomology on coefficient modules.

**Lemma 6.** Positive incidence cohomology vanishes on every $E_m^\ell$ and on $D_m^0$.

**Proof.** The first assertion follows as in [J, Lemma 6](../binary-creation/Creation.md#7-incidence-at-the-boundary). At any offset in (4), the word estimate gives a loss from $ab-p$ in $w'+T_i$ at least
$$
      2d_0+j(j-1)+3m^2/2-2mq+2 > L(L-2q).
$$
Indeed $m\ge L\ge2q+1\ge7$ and $d_0\ge1-v$.

For the boundary it suffices to prove the vanishing on (14). We use the [simultaneous incidence calculation](../binary-incidence/Incidence.md#3-eliminating-the-free-factor), denoted by I, with its bounds checked for (10). Put $K=K_D$, $P=p+2w$. Thus $M=m+t$, $k=K+t$, $s=M+r$. The section degrees after removing brackets and the Vandermonde are $Mc-P-kr,c+1-r-k$, nonnegative at all required $c\ge s$ by Section 6. In the resolution I (6), the line degree at order zero is at least
$$
 \begin{aligned}
 M(r+k-1)-P-kr&\ge M(k-1)-P\\
      &\ge m(K-1)-Lq+2v+2+t(m-K)>0.
 \end{aligned}
$$
Here $m\ge L+1$, $K\ge q+1$, and $2\sigma\le 2t(K-1)+t(t+1)$. At resolution order $z\le M$ the middle projective twist is $a+b-s+1-r-k-z\ge i+1-k\ge -(s-i)$. As in I (7), positive degree can now arise only from top cohomology on the last projective space, with
$$
          y_0=M-z\le k-2,\qquad i\ge z\ge M-k+2=m-K+2\ge L-q+2 .
$$
The signed loss in I (8) is
$$
      2w+(s-y_0)^2+z+r(2k-1)+F,\qquad F=i(2u+i-2k+3+2y_0).
$$
We have $F\ge z(M+y_0-2k+3)$, since the quadratic increases on $i\ge z$ by $2(M-k)+3>0$. For nonnegative line degree this gives loss at least
$$
                2(1-v)+2z(M-k+2)>L(L-2q).
$$
Line degree $-1$ gives no cohomology. For degree at most $-2$ the corrected loss by I (8) is
$$
         -2(p+w)+(s-y_0)^2+z-r+2(r+1)y_0+2+F+2M(k-2).
$$
Here $F+2M(k-2)\ge M^2-M+y_0(2k-3-y_0)\ge M^2-M$. Also
$(s-y_0)^2+z-r\ge z^2+z>M$, since $M=m+t\le z+2L$ and $z\ge L-q+2>L/2+2$. The corrected loss is greater than $M^2-2(p+w)\ge L(L-2q)$ by $p+w\le Lq+tL$. This proves the lemma. $\square$

**Controlling the rank.** Filter the total complex $\mathcal I_i\mathcal T_s$ by $m$. At fixed $m$, taking vertical shear cohomology first leaves incidence on (3), which by Lemma 6 has only degree zero on the interval. The first page for the filtration by $m$ is therefore $H_i^0(E_m^\ell)$. Projection of the whole complex to the degree-zero term of incidence is a filtered chain map. On this first page it gives the inclusion
$$
       H_i^0(E_m^\ell)\ \hookrightarrow\ \mathcal I_i^0(E_m^\ell).
$$
Indeed there is only the degree-zero column left in the spectral sequence at fixed $m$, and the map there is inclusion of the kernel in the initial incidence term.

The leading boundary at total degree zero after incidence maps injectively to $\mathcal I_i^0(D_m^0)$ by this inclusion and naturality of the prefix kernel. The degree-zero term functor consists of evaluation at a fixed twist and tensoring, so commutes with taking that kernel. The image is also killed by the incidence differential in $\mathcal I_i^0(E_m^0)$. Since $D_m^0\subseteq E_m^0$ is a coefficient submodule, this puts the image in $H_i^0(D_m^0)$. In particular its character is bounded above by $\chi_i(D_m^0)$ by Lemma 6. No assertion that every such boundary lifts through incidence is needed.

Define the virtual character
$$
       R_s(c)=\sum_{m,\,\ell<0}(-1)^{\ell+1}E_m^\ell(s,c)-\sum_m D_m^0(s,c)
$$
for the full interval. Apply (7) after incidence. The first-page terms are their incidence Euler characters on the relevant interval. The rank bound gives (5) at least $\chi_i(R_s)$ there. For $a<s\le b$ (7) gives $R_s(a)$ exactly. The common-root identity [R (6)](../binary-veronese/Veronese.md#2-the-two-complexes) applies to $R_s$ by additivity on (4) tensored with the exterior powers and on (14). Indeed the former have section degrees $mc-p-2d_0,c+1-j$ after removing the Vandermonde, and the latter were checked above, always for $c\ge s$. The $i=0$ terms cancel by binary reciprocity. Consequently the nonnegative functionals of Section 2 give
$$
 \begin{aligned}
 P(n,c)&=[U_{nc-p-2B}]\sum_{s\le n}R_s(c)\operatorname{Sym}^{n-s}U_c,\\
                    T-S&\ge P(b,a)-P(a,b).                                   \tag{16}
 \end{aligned}
$$

## 8. The ordinary comparison

Use the series encoding of Section 6 for $N_m^v(c)$, writing $N^v$ for the sum over $m$. It is independent of $c$ by (4). Set
$$
       G_c=\prod_{l=0}^c(1-yx^l)^{-1},\qquad
       \mathcal P_c=-\sum_{v=1}^V(-1)^v N^v+
                         G_c\sum_{\ell=0}^V(-1)^\ell b^\ell(c).
$$
For $n,c\ge L$ we have
$$
                       P(n,c)=[y^nx^B]\mathcal P_c.                           \tag{17}
$$
Indeed (7) expresses $R_s$ by the negative cohomologies. Subtracting the Euler character of the entire complex and restoring the nonnegative part gives the displayed signs. At the character level the alternating exterior powers cancel the symmetric series, leaving the first sum. To use the encoding in the second sum, any string in $H^\ell$ comes from (3) and starts at some offset $w\le q-1-v+jc$ by (4) and binary tensor products. Its other endpoint after first differences occurs only at
$$
                 sc-p-w+1\ge Lc-p-q+v+2>B .
$$
Thus only its first endpoint contributes when multiplying by the symmetric series, whose weights count multisets with parts $0,\ldots,c$. The requested highest weight is nonnegative by (1) and $p\le(L-2)q$.

**The fixed degree.** At $c=L$, we claim $P(n+1,L)\ge P(n,L)$ for $n\ge L$. Over $R_L=\operatorname{Sym}(U_L)$ take the complex $\bigoplus_m\mathcal A_m(L)$, with the action by pure sites. It has zero cohomology in degrees $\le0$ by construction. There is a binary equivariant free complex representing it whose free generators in degree $\ell$ and site count $s$ are $H^\ell(\mathcal T_s(L))$. For clarity, use the construction of [the free complex in the syzygy calculation](../binary-syzygies/Syzygies.md#5-a-free-complex-on-the-remaining-variables). Take the tensor product with $R_L$ and the exterior algebra on its linear generators, with Koszul differential on the differences between multiplication in $R_L$ and pure-site action, together with the shear differential. This resolves the complex since translating the polynomial variables by the commuting pure-site actions identifies the horizontal calculation with ordinary polynomial Koszul exactness. Modulo the variables it gives (2) up to exterior signs. Split the reduction equivariantly by site count into cohomology and contractible pairs. Lift the first members of the pairs and the cohomology generators equivariantly and use the actual differentials of the lifted first members as second members. This is a free basis since the nonconstant corrections lower generator site count. Quotient by the contractible summands, giving the asserted free complex. All constructions are finite at each site count.

Its negative terms resolve the image in degree zero. By (7) this image has the character in (16) before highest-weight extraction, since the free generators in negative degrees give exactly the signed sum there. Multiplication by the highest binary variable is injective on this submodule of a free module. It takes a highest vector to one of the required next weight. This proves the claim.

**Changing the degree.** Let $E=G_c/G_L$ and $e_t$ be elementary symmetric in $yx^{L+1},\ldots,yx^c$. Iteration of (13), with $b^\ell=0$ for $\ell>V$, gives
$$
 \begin{aligned}
 b^\ell(c)&=\sum_{t\ge0}e_t b^{\ell+t}(L),\\
 \mathcal P_c-\mathcal P_L
       &=\sum_{\ell=0}^V b^\ell(L)G_L\,(-1)^\ell
                             \left(E\sum_{t=0}^{\ell}(-1)^t e_t-1\right).
 \end{aligned}                                                                 \tag{18}
$$
At a multiset of parts $0,\ldots,c$ let $z$ count the distinct sizes $>L$. After removing $b^\ell(L)$ its contribution is zero if $z=0$, and otherwise
$$
                   (-1)^\ell\sum_{t=0}^\ell(-1)^t\binom zt=\binom{z-1}\ell .
$$
This counts choices in $e_t$ by deleting a copy of each chosen size. Thus the coefficient at height $H$ of that factor is the [marked rectangle polynomial](../binary-jets/Jets.md#1-the-comparison) $F_{\ell+1,L+1}(H,c)$.

Write $b_s^\ell(x)=[y^s]b^\ell(L)$. By (16)–(18) and the fixed-degree injection,
$$
 T-S\ \ge\
 [x^B]\sum_{\ell=0}^V\sum_{s=L}^b b_s^\ell(x)
       \big(F_{\ell+1,L+1}(b-s,a)-F_{\ell+1,L+1}(a-s,b)\big)\ \ge\ 0 .         \tag{19}
$$
The last inequality uses the marked rectangle theorem with $W-H=s\ge L$ for $s\le a$. At $s>a$ the subtracted term is zero. This proves Theorem 1. $\square$

## 9. Consequences and scope

As an example take $(a,b)=(19,20)$ and $\lambda=(306,36,7,3,2^{14})$. Here $L=18$ and $2B=L(L-2q)=72$. The first drop has four possible $h$ values, and the second gives a different shear degree. Thus neither the [consecutive-drop test](../binary-ties/Ties.md#1-statement) nor the single-degree condition of J applies. The [ordinary calculation](ordinary.txt) gives $S=32661767$ and $T=311970440$. It also checks positive multiplicities of the transverse types at both shear degrees at $L+1$ sites.

For unbounded examples use $\nu=(q,q-4,q-8,\ldots,6,2^{L-2-N})$, $q=4N+2$, with the first $N$ entries ending at six and $N\ge2$. Take $L=3q$, $a=2L$, $b>a$, $B=L$ and $A=ab-p-B$. The first $N$ drops have size four. At each the associated $\rho$ in J contains at least $L-1$ parts of size at least two and has no ones. At least the first two indices meet the cost bound of J, and the four offsets at the first drop violate the preceding limit of three. Theorem 1 applies for all $N$. We make no strictness claim for this family.

**Corollary 7.** For fixed $\epsilon,\delta>0$ and sufficiently large $a$, the comparison holds for every $b>a$ with $L\ge\epsilon a$ and $3\le q\le(1/2-\delta)L$.

**Proof.** We may take $L\le a$ by Pieri. If (1) fails, then $B>\delta L^2\ge\delta\epsilon^2a^2$. Apply [the quadratic second-row comparison](../quadratic-second/Second.md#1-result-and-outline). $\square$

This corollary inherits an unspecified onset. In contrast (1) is a finite criterion. In particular it allows $L$ substantially smaller than $a$. It leaves open the range in which $2B>L(L-2q)$, including shapes with $q\ge L/2$, except where separate results apply.
