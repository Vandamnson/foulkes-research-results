# The third part from the end at adjacent powers

Research draft of 29 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. Independent mathematical review and formal verification are pending, including for the earlier inputs.

## 1. Statement

For $b=a+1$ and $\lambda\vdash ab$ write
$$
                 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
Use $a$ parts, padding by zeros. Longer labels have zero source multiplicity by Pieri.

**Theorem 1.** There are absolute constants $A,L$ such that
$$
                  a\ge A,\qquad \lambda_{a-2}\ge L
                      \quad\Longrightarrow\quad S\le T .
$$
There is no restriction on parity or the first row. The constants are nonexplicit. This leaves the adjacent case with bounded $\lambda_{a-2}$ unresolved in general.

The [preceding argument](../isolated-edges/Proof.md#1-the-comparison) gives a large group of slots on which a derivative has bounded first part. The group may omit some fixed labels. We prove that only boundedly many additional brackets can meet those labels. At a maximal product, a determinant identity forces a bound on the **last two** parts on the large group as well. Together these restrictions force one row length to occur with boundedly many exceptions.

## 2. Set-up and earlier inputs

Suppose to the contrary that there is a sequence of failures with $a\to\infty$ and $\lambda_{a-2}\to\infty$. Take a nonzero letter highest vector $F$ of type $\lambda$ in the kernel of
$$
          M=\operatorname{Av}_{a+1}\prod_{j=1}^a E_{uj},\qquad
          E_{ij}=z_i\cdot\partial_{z_j},
$$
on symmetric polynomials of degree $b$ in each of $a$ vector arguments, with $u$ a new argument. The letter dimension is $a$. Such a vector exists by equivariance and $S>T$. We use three consequences of earlier drafts.

* Eventually $b$ is even by the [parity restriction](../isolated-edges/Proof.md#1-the-comparison).
* The total letter degree in the final two coordinates is $\lambda_{a-1}+\lambda_a\le19$ eventually by the [penultimate-row](../singleton-zeros/Proof.md#1-the-comparison) and [last-row](../four-slot-transfer/Four.md#1-statements) comparisons.
* No row length can occur with boundedly many exceptions along a subsequence by the [bounded-exception comparison](../reverse-growth/Theorem.md#1-statement).

Use $n=a-2$. Write $[ij]$ for the determinant differential using the first $n$ letter coordinates and all slots except $i,j$, signed by the list $i,j$ followed by the remaining slots in increasing order. The binary bracket identities hold by exterior duality. These operators commute. A product of $k$ brackets with graph degrees $v_i$ gives old slot degrees $D+v_i$ for $D=b-k$. Permuting slots permutes the oriented edges with an overall twist by $\operatorname{sgn}^k$.

We recall the ingredients from [Sections 2–5 of the preceding argument](../isolated-edges/Proof.md#2-conventions-for-the-graph-calculation).

1. A fixed product is persistent if, after adjoining any fixed number of doubled edges on disjoint fresh pairs, it acts nontrivially on $F$ infinitely often. The empty product is persistent by the [double matching theorem](../double-matchings/Proof.md#1-statement). A factor of a persistent product is persistent. A fixed expansion of a persistent product has a persistent summand.
2. Choose the maximum number $p\le2$ of factors of the two forms
$$
              T_0(i,j,k)=[ij][jk][ki],\qquad
              W(i,j,k,l)=[ij]^2[kl]^2-[ik]^2[jl]^2
$$
on mutually disjoint labels whose product $P$ is persistent. Among all such choices take the largest $m\le3$ such that adjoining $m$ factors $A(c,d,x)=[cd]^2[cx]$ on disjoint fresh labels preserves persistence. We can use the extended form
$$
                   R(c,d,h,y)=[cd]^2[ch][hy]
$$
for each of these $m$ factors. Write $B$ for the full product, $C$ for its support and $s=|C|$. With all factors extended the bracket count of $B$ is $s\le20$. We allow all maximizing choices.
3. On labels disjoint from $B$, the relations $T_0=W=0$ hold, and any graph having a vertex of degree at least three gives zero, by [Lemma 2](../isolated-edges/Proof.md#5-a-six-triple-test). These are exclusions from persistence with $B$. They hold also with the short forms $A$.

We explain two conventions in using these assertions. All labels in a single factor are distinct except for the displayed repetitions. A nonpersistent product vanishes eventually after some fixed number of fresh doubled pairs. Its further commuting multiples then vanish as well. Thus any finite list of exclusions can be imposed by a sufficiently large fixed reserve of disjoint pairs. Permutations of labels require no further reserve by the symmetry of $F$. We always fix the test and reserve before going far out in the sequence.

Also, the degree-three exclusion applies at any vertex $x$ outside $C$ even if some of the three **other** ends belong to $C$. More generally, given $q$ additional edges $[xt_i]$ at any label $x$, adjoin $q$ fresh doubled pairs and use once per edge
$$
           [xt_i][vw]=[xv][t_i w]-[xw][t_i v] .                         \tag{1}
$$
In each term keep just $B$ and the $q$ edges from $x$ to distinct fresh labels. Thus persistence implies persistence of the resulting simple star with $B$. For $x\notin C$ and $q=3$ this is impossible. Here $t_i$ denotes the old other end of the edge and $v,w$ on the left of (1) denote its two fresh labels.

## 3. Receivers and six doubled edges

We use the [output rule](../common-receiver/Proof.md#2-the-output-rule-as-a-coefficient-calculation) on $MF=0$. A ternary bracket denotes one determinant on the output omitting its three labels. For a receiver $r$, delete $r$ in each triple containing it. In every other triple mark and remove one label, all marks distinct. Use the alternating signs in
$$
                    [ijk]=X_i[jk]-X_j[ik]+X_k[ij].
$$
Thus one can set $X_r=1$, make the binary column at $r$ zero and use $X_i^2=0$ elsewhere. At fixed receiver and mark set, first sum the old binary products, then transfer once from every unmarked old label into $r$. A common sign at each receiver is harmless since all linear combinations have fixed multidegree and we isolate one receiver. All tests are applied to the original equation.

Use the [private blocks](../isolated-edges/Proof.md#4-choosing-further-factors-and-lifting-them) for $B$ in extended form. Each block has as many triples as labels. Each factor of $P$ or each $R$ comes with an extra doubled pair in its block. Further blocks supply three pairs each. All blocks are disjoint. We share just one label $t$ of $P$ with triples outside the blocks.

* If a receiver misses a block, all its labels must be marked inside that block. The block supplies its prescribed coefficient. In particular $t$ cannot be marked elsewhere if its block is missed.
* For a receiver inside a block, keep its internal set of marks fixed. The [replacement calculation](../large-stars/Proof.md#2-a-block-supplying-a-doubled-edge) for $P$ writes the internal products as sums of multiples of a replacement $T_0$ or $W$, allowing a fixed number of additional pairs. For a hit block of $R$, the preceding private block argument supplies a replacement $A$ or gives zero. A hit pure padding block gives zero. The other blocks are intact.

These are identities or exclusions on the internal old products **before** other multipliers and transfers. This is why sharing $t$ is allowed. If the hit block contains $t$, a replacement may or may not use $t$. It uses none of the fresh labels in the outside triples. If the receiver is $t$ itself, it is absent from all the old products. With any replacement we may apply the fresh degree exclusion of Section 2. Reserve enough pairs for each of these finite types of calculation and the possible loss of one block.

**Lemma 2.** For $t$ in $P$ one cannot adjoin six doubled edges at $t$ on distinct fresh neighbors to $B$ and preserve persistence.

Take the six labels $x_i,y_i$ for $1\le i\le3$. Use the blocks just described, and the additional triples
$$
              [t x_i y_i]^2 [t x_i u][t y_i z_i]\qquad(1\le i\le3),
$$
with $z_i$ distinct old labels outside the blocks and the six neighbors. This adapts the [seven-edge test](../cycle-bound/Proof.md#3-seven-doubled-edges).

For $r=t$, the old degree in brackets at $u$ is three, excluded after the replacement. For $r\ne t,u$ missing the block of $t$, at least two of the three groups are untouched. The doubled triple in each must mark $x_i,y_i$, forcing two different triples to mark $u$. If $r\ne t$ is in the block of $t$, all three groups are untouched and at most one can mark $t$, with the same impossibility in the other two.

At $r=u$ the doubled triples mark the six neighbors, and each triple through $z_i$ marks $z_i$. The old coefficient is a nonzero scalar times the required six doubled edges together with the prescribed block products. Call the full derivative without the scalar $g$. Let $k$ be the total number of triples, $D=b-k$, and $Z$ the old labels outside the blocks and the six neighbors. There are twelve additional triples, so $|Z|=D+5$. The derivative is independent of the three $z_i$. Writing $T_J=\prod_{j\in J}E_{uj}$, we get
$$
                  T_Jg=0\qquad(J\subset Z,\ |J|=D+2).                  \tag{2}
$$

Here is the transfer argument in this setting. After $D+1$ transfers from $Z$ the four remaining positions there and $u$ have only types of first part at most $D+1$. Indeed every further transfer into $u$ vanishes by (2), and taking highest vectors for those four positions in this common kernel gives highest vectors with $u$ first. Thus $E_{pq}^2$ kills the result for distinct remaining $p,q$, since the new degree at $p$ would be $D+2$. For $i,j,p,q$ distinct in $Z$, choose $D$ common donors avoiding these four. Use either $i$ or $j$ for transfer number $D+1$ and commute $E_{pq}^2$ back. On the result of the common transfers on $E_{pq}^2g$ both next transfers vanish at equal degrees. By adjunction their reverses vanish too. Commuting gives $E_{ij}$, and cancelling the $D$ strict transfers gives
$$
                           E_{ij}E_{pq}^2g=0 .
$$
A transfer is strict when the donor degree is larger than the receiver degree, hence injective by the factorial inner product and the commutator.

On a pair in $Z$ the swap character is $(-1)^k$. In the two-row types $(2D-l,l)$ the degree-$(D,D)$ line has swap $(-1)^l$. Thus $D-l$ is even since $b$ is even. A squared transfer vanishing here implies that the first transfer vanishes as well. Consequently either $g$ or some nonzero $E_{ij}g$ transforms by $\det^D$ on at least $|Z|-2$ slots if $g\ne0$. All cofactors use all those slots, so $F$ has a component there of type $\det^b$. Interlacing forces all but boundedly many rows of $\lambda$ to equal $b$. This contradicts persistence by Section 2 and proves the lemma. $\square$

## 4. Seven triples sharing a block label

Use $0=t$, $1=u$, four further labels $2,3,4,5$ and three leaves $6,7,8$. Except for $0$, these labels are outside the blocks. Write $ijk$ for $[ijk]$ with the indicated orientation. Take the following sum of products, summed further over **all permutations of $2,3,4,5$ and independently all permutations of $6,7,8$**.
$$
\begin{array}{r|rrrrrrr}
 -4&013&014&025&135&246&247&358\\
  2&012&024&034&135&136&257&458\\
 -1&012&023&024&135&136&457&458\\
  3&014&014&025&135&236&237&458
\end{array}                                                            \tag{3}
$$
The multidegree is $(3,3,3,3,3,3,1,1,1)$.

**Coefficient identity.** For each possible receiver inside or outside these nine labels, collect the binary products by their set of marks within (3). Omit choices marking $0$ when the receiver is one of $1,\ldots,8$, since the block of $t$ already marks it. Discard old products of degree at least three on any label of $1,\ldots,8$. In particular receiver $0$ leaves just four marks for five labels of degree three and contributes nothing.

Use only $T_0,W$ avoiding $0$, with the following additional rule in two cases.

* For a receiver in $1,\ldots,8$, or for an outside receiver with $0$ marked in (3), multiply the entire coefficient by $[09]$ on a further label $9$. In these cases one may also set $[0x]^2=0$ for $x$ among the other old labels of (3).
* For an outside receiver with $0$ unmarked in (3), use the original coefficient and only $T_0,W$ avoiding $0$.

All resulting coefficients vanish except at receiver $1$ with marks $2,3,4,5$. There the result, **including** the extra factor, is
$$
                      288[09][06][07][08][23]^2[45]^2 .                \tag{4}
$$

For a finite rational certificate see [seven.py](seven.py). The script expands the $576$ products with signs, keeping separately every receiver and set of marks. There are three lists to check with no additional rule and fourteen with the extra factor. Subtract (4) in its one position. For each multidegree, take the permitted relations times bracket monomials of the remaining multidegree, using two-row tableaux with weak rows and strict columns. Only membership in their span matters. Substitute $(1,0)$ at label $0$ and $(t_i,1)$ elsewhere and perform elimination over $\mathbb Q$. All remainders are zero. This substitution suffices because on a dense open set a common binary change of basis followed by separate column scalings achieves this form, and all identities have fixed bracket count and multidegree. No division by a bracket is used in the operator calculation.

## 5. Bounding all edges at a fixed label

**Proposition 3.** The number of edges in an additional monomial $G$, each edge meeting $C$, for which $BG$ is persistent is bounded along the chosen sequence. The bound is uniform over the maximizing choices of $B$ in extended form.

By (1) and $s\le20$, it suffices to exclude arbitrarily many simple edges at a single $t\in C$ to distinct fresh leaves. If $t$ belongs to an $R$ factor, keep $P$, this factor and the simple edges. The component of $t$ contains a cycle, so the [bound on trees attached to cycles](../rooted-trees/Proof.md#1-a-total-bound) already bounds its degree.

Suppose, then, that arbitrarily many such leaves are possible at $t$ in $P$. Maximize $h$ such that with $B$ and $t$ of this kind we may have $h$ doubled edges from $t$ to distinct fresh neighbors together with arbitrarily many ordinary simple edges to other distinct fresh leaves. Take the union over all maximizing choices of $B$ and $t$. By Lemma 2 we have $0\le h\le5$. We may allow short forms $A$ among the fixed factors as well. They can be extended with further pairs by the [Plücker expansion](../isolated-edges/Proof.md#4-choosing-further-factors-and-lifting-them), disjoint from the edges at $t$.

There is thus an integer $H$ such that **with $h$ such doubled edges and at least $H$ simple leaves, one more doubled edge at $t$ on a new fresh label is excluded**. This exclusion holds also after replacement of a factor when $t$ belongs to the replacement $P$. If $t$ is absent from that $P$ after a hit of its block, $t$ is fresh relative to the new fixed factors, so even three ordinary additional leaves there are excluded by Section 2.

Choose a persistent product with $h$ doubled edges and $\ell$ ordinary leaves $I$ where
$$
                       \ell-4\ge\max(H,3),\qquad
                       \ell-h-3\ \text{is positive and even}.
$$
Dropping some ordinary leaves permits the parity choice. Keep these numbers fixed. Reserve three arbitrary members $U$ of $I$ for (3). In addition to the blocks and (3), use the following triples, which we call the passive groups.

* At the $h$ doubled neighbors $x_i$ use distinct ordinary leaves $y_i$ of $I\setminus U$ and distinct zero positions $z_i$ outside the support of the desired derivative. Take
$$
                       [t x_i y_i]^2[t x_i z_i].
$$
* Pair the remaining $\ell-h-3$ leaves. Use $[t v w]^2$ for each pair $v,w$.

When the receiver misses these groups and $t$ is unavailable as a mark, they give, up to nonzero constants, $[tx_i]^2[t y_i]$ and $[tv][tw]$ respectively. Indeed the doubled triple must mark both entries other than $t$, and the further triple must mark $z_i$. All positions in the groups other than $t$ are then marked.

We check the use of (3) for every receiver. Work at fixed marks in each part of the product, so that distinctness of marks between parts is imposed. After any block replacement the fresh relations and degree cap of Section 2 are available. If $0$ is unmarked in (3) at an outside receiver, these suffice, regardless of what happens in the passive groups. For a receiver in $1,\ldots,8$ the block of $t$ is intact. For an outside receiver marking $0$ in (3), the receiver has to be in the block of $t$ since otherwise that block consumes $0$. Thus in both cases needing the extra rule the passive groups are intact and $t$ is unavailable in them. They supply the $h$ doubled edges and $\ell-3$ ordinary leaves. Take one of the latter as $9$ in (4). The remaining $\ell-4$ ordinary leaves suffice for the exclusion of $[0x]^2$ by maximality, or for the fresh degree cap if $t$ is no longer in $P$. All other multipliers can be dropped in testing this exclusion. This justifies every rule for (3), including when the receiver hits a block.

Consequently only $u$ contributes. Denote by $g$ the desired derivative with $B$, the fixed doubled neighbors and simple leaves, and all added pairs, including $[23]^2[45]^2$. Absorb all nonzero scalars. The factor $[09]$ in (4) was borrowed from the passive groups, so it is counted only once. The derivative is independent of $U$ and of the $z_i$. Fix a sufficiently large number of padding blocks. Persistence guarantees $g\ne0$ infinitely often.

Write $k$ for the bracket count, $D=b-k$, and $Z$ for the zero positions, namely the old labels of degree $D$. The block labels and the four labels $2,3,4,5$ contribute as many brackets as labels. The star contributes $\ell+2h$ brackets on $\ell+h$ further labels since its center is in a block. Thus $|Z|=D-1+h$. Varying $U$ and the $z_i$ gives
$$
              T_J T_U g=0\qquad
       (J\subset Z,\ |J|=D-1,\quad U\subset I,\ |U|=3).                  \tag{5}
$$
For distinct $i,j\in I$ transfer from $J$ and then two other leaves avoiding $i,j$. All $D+1$ steps are strict, using degree $D$ on $J$ and $D+1$ on $I$. Either $i$ or $j$ can now donate at equal degrees with zero result by (5). Reversing and commuting as in Section 3 gives $E_{ij}g=0$ after cancelling the common steps. Therefore $g$ transforms by $\det^{D+1}$ on $I$. But permutations there act by $\operatorname{sgn}^k$ since the simple leaves can be freely exchanged. Nonvanishing requires $k\equiv D+1\bmod 2$, or $b$ odd. This contradicts Section 2 and proves Proposition 3. $\square$

## 6. From a maximal product to short columns

Fix $B$ in extended form. Choose a monomial $G$ as in Proposition 3 with the largest possible number $l$ of additional edges meeting $C$. It exists because $B$ is persistent and the number is bounded. Write
$$
                J=[a]\setminus C,\qquad d=|J|=a-s.
$$
Adjoin $N$ disjoint fresh doubled pairs $Q$, where $N=p+m+4+3j$ for a sufficiently large fixed $j$. Put
$$
       g=BQF,\qquad f=Gg,\qquad k_0=s+2N,\qquad D=b-k_0.
$$
The [large group conclusion](../isolated-edges/Proof.md#7-highest-weights-and-the-ordinary-conclusion) for this $g$ gives
$$
      \text{every slot type on }J\text{ in }g\text{ has first part at most }D+2.        \tag{6}
$$
In that argument the group may also include some labels of $C$. Restriction to $J$ preserves the bound by interlacing.

Every $n$-minor of the first $n$ derivative rows missing any label of $C$ kills $f$. Indeed such a minor is up to sign a bracket $[tx]$ with $t\in C$, so adjoining it to $BG$ violates maximality. There are finitely many possibilities up to relabeling outside the fixed support. If $x$ lies on a pair of $Q$, put that pair aside when counting the available reserve, then apply it back. This imposes just a fixed lower bound on $N$.

Choose further old labels $v,w$ outside the support used so far. Then
$$
                              f'=[vw]f
$$
is nonzero infinitely often by persistence of $BG$ with $N+1$ pairs, dropping one copy of $[vw]$.

**Lemma 4.** Every minor of size $d-1$ on the first $n$ derivative rows and slots in $J$ kills $f'$.

For $s=0$ the size exceeds $n$ and there is nothing to prove. For $s\ge1$ set $q=d-1=n-s+1$. Work with the commuting derivative symbols. Let $A$ be the $n$-column matrix for $[vw]$ without the overall sign, and $Y$ any $q$ columns from $J$ in their chosen order. For any $q$ rows $I$,
$$
      \det A\,\det Y_{I,*}
         =\sum_{L\subset[n],\,|L|=q}
                   \det A_{I,L}\,\det(A[L\leftarrow Y]).                \tag{7}
$$
Replace the columns in $L$ in increasing order. For invertible $A$ this follows by Cauchy–Binet on $Y=A(A^{-1}Y)$ and the column replacement formula. It is a polynomial identity, including when $Y$ uses some columns of $A$. In each term just $s-1$ columns are left unchanged. The replacements come from $J$, so the determinant either vanishes or misses at least one member of $C$. Thus the right side kills $f$, proving the lemma. $\square$

## 7. Counting rows

Put $L_0=l+1$, $K=k_0+L_0$ and $c=b-K+2$. Choose an index with $f'\ne0$. For any slot type $\nu$ on $J$ occurring in $f'$, padded to $d$ parts, we have
$$
                   \nu_{d-1}+\nu_d\le19,\qquad
                   \sum_{i=1}^d(\nu_i-c)_+\le 2L_0 .                  \tag{8}
$$

To prove the first inequality, first act only on the first $n$ letter rows over $J$. By Lemma 4 only slot types of length at most $d-2$ can occur. Here is a direct justification. In the factorial inner product the joint kernel of the minor differentials is perpendicular to the ideal generated by the corresponding minors in the polynomial variables. By matrix Cauchy every type of length at least $d-1$ in those variables lies in the ideal. Its highest product of flag minors has a factor of order at least $d-1$, which expands along $d-1$ rows into the ideal, and the ideal is invariant under both groups. Other variables may be treated as coefficients. If $s=0$, the row count $n=d-2$ already gives the length bound. Now include the last two letter rows over $J$. They contribute at most 19 boxes by Section 2, proving the first inequality by Littlewood–Richardson.

For the second inequality, under the slot group on $J$ a single cofactor is in $\det_J^{-1}$ times a polynomial representation of degree at most two. Indeed it differentiates in all but at most two of the $J$ slots, and complementary exterior powers give this description, allowing a direct sum over the possible degrees. Thus each nonzero contribution to $\nu$ from applying $G[vw]$ to $g$ has a type $\mu$ in $g$ such that the diagram
$$
                        \nu+(L_0^d)
$$
is obtained from $\mu$ by adding at most $2L_0$ boxes. This uses equivariance of evaluation of the operators and Littlewood–Richardson. Since $\mu_1\le D+2=c+L_0$ by (6), the second inequality follows.

Every slot degree in $f'$ is at least $b-K=c-2$. Hence $|\nu|\ge d(c-2)$. The total deficit below $c$ is at most $2d+2L_0$ by (8). The last two parts alone account for at least $2c-19$. Therefore
$$
               \sum_{i=1}^{d-2}(c-\nu_i)_+
                  \le 2d+2L_0-2c+19
                  =2(k_0-s-3)+4L_0+19 .
$$
This is bounded independently of $a$, as is the excess in (8). All but boundedly many parts of $\nu$ equal $c$.

Apply the same exterior-power argument directly to the full $K$ cofactors on $F$. Some type $\eta$ of $F$ on $J$ is obtained from $\nu+(K^d)$ by removing at most $2K$ boxes. Thus all but boundedly many parts of $\eta$ equal $c+K=b+2$. The slot type of $F$ on all $a$ arguments is $\lambda$ by matrix Cauchy. Interlacing gives $\lambda_i\ge\eta_i\ge\lambda_{i+s}$, so the same bounded-exception property holds for $\lambda$. This contradicts Section 2 along the infinitely many nonzero indices.

This excludes any sequence of failures with $a,\lambda_{a-2}\to\infty$. If no simultaneous thresholds $A,L$ existed, taking both thresholds successively to infinity would give just such a sequence. This proves Theorem 1. $\square$
