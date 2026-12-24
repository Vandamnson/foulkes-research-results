# Reserving factors for an unmatched column

Research draft of 23 December 2026 in characteristic zero. This proof and the earlier drafts it uses await independent mathematical review.

## 1. Removing the balance condition

For $\lambda=(ab-B-p,B,\nu)\vdash ab$, put
$$
   p=|\nu|,\qquad h=\ell(\nu),\qquad v_j=\sum_{i=1}^j\nu'_i,\qquad
     S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
Use zero padding and natural logarithms. We call the first $j$ columns of $\nu$ the first $j$ columns below the second row.

**Theorem 1.** Fix $C\ge2$, $0<\epsilon<1/4$ and let $L=\lceil128(1+\log\log a)\rceil$. For all sufficiently large $a$ and all $b\ge a$,
$$
     \boxed{\quad p\le Ca,\qquad h\le(1-\epsilon)a,\qquad
                v_L\le(2-\epsilon)a\quad\Longrightarrow\quad S\le T .\quad}   \tag{1}
$$
The onset is unspecified. This extends [Long columns](../even-columns/Even.md), referred to below as E. Its two height alternatives are replaced by the single bound on $h$. In particular the first column can be far taller than the combined heights of the next $L-1$ columns.

**Proposition 2.** Set $\delta=\epsilon/64$ and suppose $a\to\infty$, $b>a$,
$$
 \begin{gathered}
      R=a^2/B\to\infty,\qquad R\le(\log a)^4,\qquad M=\log R,\qquad l=\lceil32M\rceil,\\
             a/2\le p\le Ca,\qquad h\le(1-\epsilon)a,\qquad v_l\le(2-\epsilon)a.
 \end{gathered}                                                               \tag{2}
$$
Then the [relative formula (13)](../slot-complex/Slots.md#8-the-relative-formula) holds with $J=\lfloor(1-\delta)a\rfloor$. In particular $T\ge S$ eventually.

The [reduction in E Section 1](../even-columns/Even.md#1-statements) gives Theorem 1 from Proposition 2. A sequence of failures must have $b>a$, $p\ge a/2$ eventually, $B=o(a^2)$ and $B+p>a^2/(10^7\log a)^2$ eventually, so $R\le(\log a)^4$ and $l\le L$ eventually.

### 1.1. The obstruction and the idea

Suppose the long columns have total height $V$ and tallest height $h$. When $2h>V$ one cannot pair up all the boxes using different columns for each pair. We reserve $g=2h-V$ factors to supply the missing places in the tallest column. Their other letters are needed for the residual representation. A Littlewood–Richardson identity restores the reserved letters while retaining the multiplicities from the residual calculation.

The reserved factors may use *any* single long column in the upper bound. We need this flexibility when the scalar budget is nearly exhausted. We exchange a small number of expensive factors for other factors that come in large groups. This also makes room for separate levels in the lower bound.

## 2. The counting problem and the scales

We prove [E Lemma 3](../even-columns/Even.md#2-counting-formulation) under (2). We recall its conventions. Write $V_i=\operatorname{Sym}^i X$ in sufficiently large dimension, $[F]_\mu$ for Schur multiplicity in a representation and $f^\mu$ for the standard tableau count. Put
$$
        R_*=\sqrt B/(\log\sqrt R)^{3/4},\qquad P=\lfloor a/R^4\rfloor.
$$
The input consists of retained pairs $(i,v)$ with $2\le i\le J$, $v\ge0$, giving $\operatorname{Sym}^{n_{iv}}V_i$, singleton levels $v\ge0$ giving one $V_{t_v}$ each when nonempty, and a list of $o(R_*)$ further individual rows. Let $n=\sum n_{iv}$, and $Q$ be the combined size of the singletons and further rows. The total size is $p$. We have
$$
        X_0+\sum v t_v+\sum v n_{iv}\le B+C_0a,\qquad X_0\ge0,\qquad
                  n+Q>J\ \text{or}\ Q\ge\delta a/2 .                           \tag{3}
$$
Both alternatives require the displayed scalar budget. The weights and labels are as in E Lemma 3. The goal is to bound the total weighted $\nu$ multiplicity by $e^{-cR_*}\mathcal B$ for some $c>0$. For the new parts of the argument the total input cost including all weights is $\exp(O_C(a/R^{1/3})+o(R_*))$ by E Section 2. For a lower bound on $\mathcal B$ we use one marked $V_2$ and unmarked symmetric groups at distinct pairs $(i,v)$ as in E (3), with
$$
    1\le i\le J,\quad v\ge\mathbf1_{i=1},\qquad
           1+\sum m_{iv}\le J,\qquad \sum v m_{iv}\le B-a-2 .                 \tag{4}
$$
Each such product contributes at least its multiplicity of $\nu$.

Use the scales in [E Section 3](../even-columns/Even.md#3-rows-columns-and-the-residual-diagram). Choose $Y=M^{2^j d_0}$, with $d_0=\lceil64C/\delta\rceil$ and $0\le j<d_0$, such that
$$
    \sum_{i\le r}\nu_i\log(4Ca/\nu_i)
       +\sum_{j\le s}b_j\log(4Ca/b_j)\le(\delta/8)a\log Y,                    \tag{5}
$$
where $r$ counts rows of $\nu$ longer than $a/Y$ and $s$ counts columns of $\nu$ taller than $a/Y+r$, of heights $b_j=\nu'_j$. Thus we select exactly the columns in E, but record their full heights including the first $r$ rows. The averaging proof of E (6) already uses these larger heights. We have $r,s\le CY$, $Y=R^{o(1)}$, $C\log M\le\delta\log Y/64$. Write
$$
        V=\sum_{j\le s} b_j,\qquad \beta_i=(\nu_i-s)_+,\qquad
        \ell(\beta)\le a/Y+r\le 2a/Y,\qquad I=\lceil4C/\delta\rceil .
$$

The area of the selected columns after first deleting $r$ rows is $V-rs$. Indeed every selected column has height greater than $r$. If $V\ge2h+\epsilon a$, this gives the conclusion of E (7) since $rs=o(a)$. If $V<(1-4\delta)a$, E only needs its cases (i) and (iv). For both ranges the proof of E Lemma 3 applies. The height alternatives there were used only for E (7) and $h\le(1-\epsilon)a$. In particular E Lemma 5 and the count (13) there use the latter bound and $v_l\le(2-\epsilon)a$. It remains to treat
$$
          (1-4\delta)a\le V<2h+\epsilon a\le (2-\epsilon)a .                  \tag{6}
$$
Here $s\ge1$ and $b_1=h$.

## 3. Column contractions and a restriction on monomials

The case $n\le(1-2\delta)a$ is handled as in [E Section 4](../even-columns/Even.md#4-projections-to-monomial-subspaces). In the other case take the highest space of weight $\nu$. Within retained pairs of size $i\le I$, call a generator pure if it uses only the first $r$ coordinates. For a monomial let $n_0$ count such generators. The projection to $n-n_0\le(1-2\delta)a$ is bounded by the pure polarization of E, case (i). This estimate takes place before any change of alphabet. Thus we need only bound the kernel $\mathcal K$ of that projection. Every monomial of a vector in $\mathcal K$ satisfies
$$
                    n-n_0>(1-2\delta)a.                                      \tag{7}
$$
We explain the use of this support condition in Section 5.

### 3.1. Removing columns before rows

Embed the input in $X^{\otimes p}$ by symmetric tensors, with individual blocks of sizes $i$, $t_v$ and the further row sizes. Use a separate set of $b_j$ positions for each $1\le j\le s$. In these positions apply the alternating covector on the first $b_j$ letters, leaving every other position unchanged.

**Lemma 3.** On highest vectors of weight $\nu$ these maps jointly have zero kernel, and their outputs are highest of weight $\beta$. Up to block permutations we need only record a subset $A\subseteq\{1,\ldots,s\}$ per block, of size at most its degree. Within a retained pair $(i,v)$ let $m$ be the number of blocks with a given subset $A$. The factor on the remaining positions of those blocks is
$$
 F(i,A,m)=
 \begin{cases}
        \operatorname{Sym}^m V_{i-|A|},& |A|\ \text{even},\\
        \bigwedge^m V_{i-|A|},& |A|\ \text{odd}.
 \end{cases}                                                                 \tag{8}
$$
A singleton or further row of size $i$ leaves one $V_{i-|A|}$. Here $V_0$ is trivial. A block with $A=\varnothing$ keeps all its original letters.

**Proof.** The residual weight is $\beta$. Raising from coordinate $j+1$ to $j$ annihilates the residual vector for $j<b_s$ because each alternating covector is invariant under this elementary unipotent subgroup and the original vector is highest. For $j\ge b_s$ the residual weight has zero in coordinate $j+1$.

In the full tensor power, permutations of the product of column determinants of $\nu$ span the highest space by Schur–Weyl duality. A highest vector killed by all the stated contractions has zero pairing with each such product under the usual Hermitian form, so is zero. This also holds on the embedded input.

Symmetry within a block prohibits two positions for the same column there. A subset records the assignment up to internal permutations and the order of each alternating set, the latter costing only a sign. Permuting equal blocks of a retained pair with identical subsets contributes the sign to the power $|A|$, giving (8). The underlying tensor calculation deletes only the chosen positions. This proves the last assertion as well. $\square$

For an ordered record of the subsets choose positions within blocks, then assign column names in at most $V!/\prod_{j\le s}b_j!$ ways. Thus by (5) the number of subset profiles per input is at most
$$
                            2^p\exp((\delta/8)a\log Y).                       \tag{9}
$$
There is no factorial for ordering the occurrences of one column.

### 3.2. A bound for a residual highest space

We give a common estimate. Suppose $F$ is a product of factors in (8) and residual rows, and $\gamma\subseteq\beta$. Remove the $r_\gamma$ initial rows of $\gamma$ longer than $a/Y$, leaving $\omega$, with $r_\gamma\le r$. Both sides of $\omega$ are at most $2a/Y$. Consider highest vectors of weight $\gamma$ in $F$ subject to either support condition below.

* In the first condition at least $\delta a$ blocks from groups of sizes $i\le I$ with $A=\varnothing$ use a letter outside the first $r$ coordinates in each monomial.
* In the second, at least $4\delta a$ blocks come from retained groups with $i\le I$ and $|A|=1$. No monomial condition is required.

In both cases the original groups are indexed by $(i,v,A)$ with their retained scalar costs bounded by (3). We allow a group count to be reduced. Then the specified highest space has dimension at most
$$
                     f^\omega\exp(-(\delta/4)a\log Y)                          \tag{10}
$$
eventually. Unless the space vanishes we have $|\omega|\ge\delta a/2$.

Indeed split off the first $r_\gamma$ coordinates. Each group splits further by prefix monomial, with the same outer symmetry as in (8). In the first condition the indicated blocks still have positive degree outside this shorter prefix. In the second condition the outer power is exterior, so groups with zero remaining degree have count at most one per prefix type and level. There are $O(\sqrt B)$ distinct levels present by (3) and $O_C((1+Y)^{2I})$ small types before including levels. Thus in either case at least $\delta a/2$ blocks of positive remaining degree occur in groups of multiplicity at least $Y$ eventually. This uses $Y^{2I+1}\sqrt B=o(a)$.

The [character estimate in E Section 4.3](../even-columns/Even.md#43-repetitions-in-the-small-diagram) applies at $\omega$ with ratio of side to size at most $4/(\delta Y)$. Either outer symmetry costs at most $(K_\delta/Y)^m$ for a kept group of multiplicity $m$ in the character majorant. Before counting assignments the bound is $f^\omega\exp(-(\delta/2)a\log Y+O(a))$. For assignments, specifying prefix positions costs at most $2^p$. Their weights cost at most $\exp((\delta/8)a\log Y)$ by (5), since $\gamma_i\le\nu_i$ and $x\log(4Ca/x)$ is increasing on this range. This proves (10).

Conversely, for such a $\gamma$ with $|\omega|\ge\delta a/2$, use [E (5)](../even-columns/Even.md#2-counting-formulation) with the mark at $\omega$. Restore its initial rows by Pieri, splitting any larger than $J$ into smaller pieces by the symmetric coproduct. This supplies a product on levels through $2P$ with the mark, of count at most $\delta a+o(a)$ and $\gamma$ multiplicity at least
$$
                     f^\omega\exp(-Ca\log M-O(a)).                            \tag{11}
$$
Here $O_C(r+1)=o(P)$ fresh levels suffice above $P$. We shall also apply this argument to diagrams enlarged by $o(a/M)$ boxes, after recording how the standard tableaux change.

## 4. Filtering a tensor product by one highest weight

In a column assignment let $n_A$ count retained blocks of size $i\le I$ whose subset is nonempty. We first treat
$$
                            n_A<(1-4\delta)a.                                 \tag{12}
$$
We will keep the original factors meeting the columns when constructing a lower bound. To do this we need a rank estimate before contracting them.

**Lemma 4.** Suppose $D,E_0$ are polynomial representations of $\operatorname{GL}(X)$, and $L$ is a linear map on $D$ with the property
$$
   (L\otimes1)\operatorname{HW}_\nu(D\otimes E_0)
        \ \subseteq\ \operatorname{HW}_\beta(D'\otimes E_0),
$$
where $D'$ is another polynomial representation and $\operatorname{HW}$ denotes a highest space. We allow a tuple of maps, with their targets combined in $D'$. Let $\mathcal L$ be a subspace of the image on the left. Assume $\mathcal L\subseteq D'\otimes U$ for a subspace $U\subseteq E_0$ spanned by weight vectors. Then
$$
       \dim\mathcal L\le
        \sum_{\gamma\subseteq\beta}\dim\big(U\cap\operatorname{HW}_\gamma(E_0)\big)
                           [D\otimes\mathbf S_\gamma X]_\nu .                 \tag{13}
$$

**Proof.** Order the weights on $E_0$ lexicographically. Filter by requiring all components above a given weight to vanish. For a highest vector its largest nonvanishing $E_0$ weight component is highest on $E_0$, since raising it there would produce a higher weight which cannot be canceled by raising on $D'$. The leading weight is thus a partition $\gamma$ and the component lies in $D'\otimes\operatorname{HW}_\gamma(E_0)$. Because that component has nonzero projection to the $\gamma$ isotypic part of $E_0$, the Littlewood–Richardson rule applied in the target requires $\gamma\subseteq\beta$.

Decompose $E_0$ into irreducibles with multiplicity spaces. For a fixed type $\gamma$ the ambient image from the left is a tensor product of its multiplicity space with the image of
$$
     \operatorname{HW}_\nu(D\otimes\mathbf S_\gamma X)
         \longrightarrow \operatorname{HW}_\beta(D'\otimes\mathbf S_\gamma X).
$$
This separation uses that $L$ acts only on $D$. Projecting the latter image onto the highest line on the second factor gives a space of dimension at most $[D\otimes\mathbf S_\gamma X]_\nu$. Thus the space of possible leading components in the filtration is bounded by this dimension times $\dim(U\cap\operatorname{HW}_\gamma(E_0))$, by intersection on the multiplicity factor. The successive leading components compute the dimension by rank and nullity. This proves (13). $\square$

## 5. Few blocks meeting the columns

For each profile under (12), record how many retained blocks of each small pair have $A=\varnothing$. Split those blocks into $E_0$ and put all the rest of the original input into $D$, including singleton and further rows. The split uses the symmetric coproduct, an equivariant inclusion up to nonzero scalars. Apply Lemma 3 on $D$ alone with the prescribed subsets. This gives exactly the contraction up to normalization, using fixed representatives of the blocks. In particular it gives a map $L$ as in Lemma 4. For a fixed assignment of empty counts use the tuple of all appropriate nonempty assignments on the remaining small blocks and all assignments on the other blocks.

Every monomial in the image of $\mathcal K$ has more than
$$
      (1-2\delta)a-(1-4\delta)a-\delta a/4=7\delta a/4
$$
blocks in $E_0$ that use a letter beyond the first $r$, by (7), (12) and $p/(I+1)\le\delta a/4$. No position in $E_0$ was contracted. Take $U$ to be the span of the monomials with this restriction. Lemma 4 and the first part of (10) bound the contribution for these empty counts by the sum over $\gamma\subseteq\beta$ with $|\omega|\ge\delta a/2$ of
$$
                    f^\omega e^{-(\delta/4)a\log Y}
                              [D\otimes\mathbf S_\gamma X]_\nu .               \tag{14}
$$
The tuple in Lemma 4 costs no additional dimension factor. The number of empty counts is bounded by (9) even if we count all subset assignments.

### 5.1. Reserving levels and incorporating individual rows

We spell out the changes needed in [E Section 8](../even-columns/Even.md#8-the-scalar-degree-and-the-last-comparison). The retained count in $D$ is below $(1-15\delta/4)a$. Its individual rows number $O(\sqrt B)$ as they are the original singleton and further rows. Use E Sections 8.1 and 8.2 without any shared powers. They use (3), $p\le Ca$ and the bound on the number of individual rows. They free the first $3P$ levels, leaving a product $D'$ of shifted pairs, a possible last removed factor on its own level and possibly new distinct pairs replacing a large individual list. There is a remaining product of rows $D_0$ of total size $t_0=O_C(a/R^{1/8})$. We obtain
$$
       [D\otimes\mathbf S_\gamma X]_\nu
           \le\sum_{\phi\subseteq\nu} m_\phi[D'\otimes\mathbf S_\phi X]_\nu,
                 \qquad m_\phi=[\mathbf S_\gamma X\otimes D_0]_\phi .
$$
The extra count in $D'$ above the retained count is $o(a)$. Its scalar cost is at most $B-2B/R^{1/6}+o(B/R^{1/6})$.

Remove the first $r_\gamma$ rows of $\phi$ to obtain $\omega'$. Its sides are bounded by $2a/Y+t_0=o(a/M)$ and $|\omega'|\ge|\omega|$. By embedding the rows in the tensor power and recording a path from $\gamma$ to $\phi$,
$$
       f^\omega m_\phi\le f^\omega f^{\phi/\gamma}
               \le (1+r_\gamma)^{t_0} f^\omega f^{\omega'/\omega}
               \le (1+r_\gamma)^{t_0} f^{\omega'} .
$$
For each move specify a row among the first $r_\gamma$, or that the move is below them. The lower moves form a skew tableau of $\omega'/\omega$. Apply (11) with this same split to $\phi$. The proof only needs the displayed side and area bounds and at most $r$ initial rows. The combined product meets (4) by the count and scalar margins and $aP=o(B/R^{1/6})$. Thus the expression (14) is bounded by
$$
             \exp\{- (\delta/4)a\log Y+Ca\log M+O(a)+o(a\log Y)\}\mathcal B
$$
including the partition count for $\phi$. By (5), (9) and the input bound this part costs at most $\exp(-(\delta/16)a\log Y)\mathcal B$ eventually, including the sum over $\gamma$.

## 6. Many blocks meeting the columns

We now take one subset assignment with $n_A\ge(1-4\delta)a$. Define
$$
                g=\max(2h-V,0),\qquad Z_0=B/R^{1/8}.
$$
At least $g$ blocks in the entire assignment have subset exactly $\{1\}$, since at most $V-h$ positions can accompany one of the $h$ entries of column one. Among small retained blocks there are at least $2n_A-V$ with a one-element subset, since each of the other nonempty ones costs at least two letters. In particular
$$
       2n_A-V-g\ge 2(1-4\delta)a-\max(V,2h)\ge 56\delta a                       \tag{15}
$$
by (6). We will reserve exactly $g$ retained blocks with one-element subsets. Their column names need not agree.

**Lemma 5.** The reserved blocks can be chosen and grouped within triples $(i,v,A)$ so that the resulting symmetric groups, each with its original block size, can be assigned to distinct pairs on levels greater than $4P$ at scalar cost at most $B-Z_0$. A triple may be split into separate groups.

**Proof.** Take up to $g$ retained blocks with $A=\{1\}$, allowing all sizes. Denote this initial choice by $G_0$, its count by $g_0$ and its scalar cost by $S_0$. We have $g-g_0=O(\sqrt B)$ since there are $O(\sqrt B)$ singleton and further rows. Use whole groups as far as possible, allowing a partial group. The chosen groups have distinct original pairs because their subset is fixed. By (15) there are at least $56\delta a$ small retained blocks with a one-element subset outside the choice. Keep these as the pool for any additions, even if we later decrease $G_0$.

Here is a useful estimate on that pool. There are at most $k_0=Is=R^{o(1)}$ types before specifying a level. If the pool has scalar cost $S_1$, its groups of count below $m$ contain at most
$$
                         O(k_0m+\sqrt{k_0m S_1})
$$
blocks. Indeed below level $u$ they contain at most $k_0mu$, and at or above level $u$ at most $S_1/u$. Take $u=\max(1,\lceil\sqrt{S_1/(k_0m)}\rceil)$.

* If $S_0\le B-2Z_0$, take the missing $g-g_0$ blocks from pool groups of multiplicity at least $m=R^{3/4}$. The smaller groups have $o(a)$ blocks by the estimate with $S_1\le B+C_0a$.
* If $S_0>B-2Z_0$, release the $\min(g_0,\lceil10a/R^{1/8}\rceil)$ blocks of largest level in $G_0$. The remaining cost is at most $B-2Z_0$ eventually. Indeed if any survive, the released average level is at least $S_0/g_0$, with $g_0\le a$ and $S_0\le B+C_0a$. Fill the shortage of $O(a/R^{1/8})$ blocks from pool groups of multiplicity at least $m=R^{1+1/16}$. The original pool has $S_1\le B+C_0a-S_0\le 3Z_0$. Thus the smaller groups still contain $o(a)$ blocks.

In both cases there are enough blocks. Take whole groups until a possible last partial one. If $d$ blocks are added this uses $q\le 1+d/m$ new groups. We have
$$
        q=O(1+\sqrt B/R^{3/4})\ \text{or}\
        q=O(1+a/R^{1+1/16+1/8}),\qquad a(q+4P)=o(Z_0).
$$
Place the additions at levels $4P+1,\ldots,4P+q$, and shift the remaining initial groups up by $4P+q+1$. All pairs are now distinct and the extra scalar cost is $o(Z_0)$. If a group is split we use its parts separately, by the corresponding tensor inclusion. In particular if two pieces with identical $(i,v,A)$ were selected, they may use separate levels. This is the interpretation of the selected groups in the statement. $\square$

## 7. Restoring the reserved column

Use the selection in Lemma 5. Split the corresponding residual factors (8) by the exterior coproduct when only part of a group is used. Let $G_-$ be the reserved residual product and $G_+$ the product at the assigned pairs. The factors for a selected group of size $i$ and multiplicity $m$ are respectively
$$
              \bigwedge^m V_{i-1},\qquad \operatorname{Sym}^m V_i .
$$
Write $F$ for the remaining residual product. The contraction rank for this assignment is bounded above by
$$
        [G_-\otimes F]_\beta
           =\sum_{\alpha,\gamma\subseteq\beta}
                    [G_-]_\alpha [F]_\gamma c^\beta_{\alpha,\gamma}.           \tag{16}
$$
The bound (10) applies to $[F]_\gamma$ by (15). The factor $G_-$ must be retained in this estimate, since its multiplicities could be large.

**Lemma 6.** For every $\alpha$ with $[G_-]_\alpha>0$, the list $(g,\alpha')$ is a partition up to zeros, and
$$
                          [G_+]_{(g,\alpha')'}=[G_-]_\alpha .                  \tag{17}
$$
Write $b^*=(h-g,b_2,\ldots,b_s)$. For $\alpha,\gamma$ contributing to (16) one has
$$
                       c^{\nu'}_{(g,\alpha'),\,(b^*,\gamma')}
                                  =c^\beta_{\alpha,\gamma},                   \tag{18}
$$
where adjoining lists means concatenation.

**Proof.** Each selected block after sign twist is an exterior power of degree $i$, and the outer power is symmetric for even $i$ and exterior for odd $i$, by [E (8)](../even-columns/Even.md#41-transposing-after-the-first-rows). The maximum possible exponent of the first variable is $g$. Its coefficient uses that variable exactly once in every block. The remaining representation is the sign twist of $G_-$, since twisting an exterior outer power with inner size $i-1$ gives the same choice of outer symmetry. Equivalently, the two signs on interchanging blocks are $(-1)^i$ and $-(-1)^{i-1}$.

By branching, among the Schur polynomials occurring, only those with first row of length $g$ can contribute to this coefficient, and each contributes its Schur polynomial with first row deleted. This proves (17), including the width restriction $\alpha'_1\le g$. For $g=0$ both products are trivial.

If $g>0$, the first entry of $b^*$ is the sum of the other entries. Otherwise $b^*$ is unchanged. It is decreasing in the weak sense, and $\gamma'_1\le\beta'_1\le b_s$. Under (6) and $h\le(1-\epsilon)a$ we have $V>h$, hence $s\ge2$. Thus $(b^*,\gamma')$ is a partition. Now $g+(h-g)=h$, the first row of $\nu'$. Delete the first row in all three arguments of the coefficient on the left of (18). This equality of first-row lengths gives equality of coefficients by taking the largest power of one variable in the Schur product. In the remaining skew diagram the rows $b_2,\ldots,b_s$ cancel, leaving a translated copy of $\beta'/\gamma'$. Its coefficient of $s_{\alpha'}$ is $c^\beta_{\alpha,\gamma}$ by conjugation. This proves (18). $\square$

### 7.1. The rest of the product

The list $b^*$ has sum $V-g$ and maximum at most half this sum. For odd sum delete one corner first. The same bound then holds since the original maximum was integral. Pair positions half a list apart as in [E Section 6.2](../even-columns/Even.md#62-filling-the-remaining-coordinates). This realizes the adjusted list as a sum of weights of two-element subsets. Group identical subsets, using a separate fresh level for each distinct one. By the rectangle and PRV argument there the transposed product of symmetric powers of $V_2$ contains this diagram. Restore the possible corner by one $V_1$ at a fresh level. This gives the shape $(b^*)'$ with at most $(V-g)/2+1$ factors. Use levels between $2P+1$ and $3P$ since at most $s^2+1=o(P)$ levels are needed.

Use (11) for $\gamma$ and multiply the two products. The constituent $(b^*,\gamma')'$ occurs with at least the multiplicity in (11), since this diagram is the rowwise sum of $(b^*)'$ and $\gamma$. Add $G_+$. The count fits (4) because
$$
          g+(V-g)/2=\max(h,V/2)\le(1-\epsilon/2)a,\qquad
                        \delta a+o(a)<\epsilon a/4
$$
eventually. The scalar cost fits as well by Lemma 5 and $O_C(aP)=o(Z_0)$. By (17), (18) and conjugation of Littlewood–Richardson coefficients, this proves
$$
        \mathcal B\ge [G_-]_\alpha c^\beta_{\alpha,\gamma}
                          f^\omega\exp(-Ca\log M-O(a))                         \tag{19}
$$
for every contributing pair in (16). In (18) and (19) only actual constituents and ordinary tensor products of the stated groups are used.

Combine (10), (16) and (19). The number of partitions labelling $\alpha,\gamma$ costs $\exp(O_C(\sqrt a))$. The cost (9) and the input bound in Section 2 give a total at most $\exp(-(\delta/16)a\log Y)\mathcal B$ eventually. Thus both ranges of $n_A$ give the required saving. The low original projection and the cases outside (6) were already handled in Sections 2 and 3. This completes the proof of E Lemma 3 under (2). Substitution in [E Section 9](../even-columns/Even.md#9-application-and-scope) gives Proposition 2 and Theorem 1, including the zero case of the relative formula. $\square$

## 8. An example and the remaining restrictions

Take $b=a+1$, $B=\lfloor a^2/(\log a)^2\rfloor$ and
$$
 \begin{gathered}
   H=\lfloor4a/5\rfloor,\qquad K=\lfloor3a/10\rfloor,\qquad
                  w=\lfloor\sqrt a\rfloor,\qquad m=\lfloor3a/w\rfloor,\\
                          \nu=(a,w^m,2^{K-m},1^{H-K}).
 \end{gathered}
$$
Set the first part by the total. We have $p/a\to5.1$, $h/a\to0.8$, $v_L/a\to1.1$. Thus $C=6$ and $\epsilon=1/10$ suffice. Neither height alternative of E Theorem 1 holds, and removing any fixed number of leading rows still leaves more than $2a$ boxes. The two long columns have $g/a\to0.5$.

The proof still requires a fixed margin below $a$ for the height and below $2a$ for the initial column area. These margins make room for additional factors in (4). The argument also fixes $C$ in advance. The unrestricted ordinary Foulkes conjecture remains open in this work.
