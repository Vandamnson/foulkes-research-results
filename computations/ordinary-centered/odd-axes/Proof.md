# Odd $b$ and a first row of length $b+2$

Research draft of 31 December 2026, developed with OpenAI Codex. Independent mathematical review and formal verification are pending. We work over $\mathbb C$.

Let $b=a+g$ be odd, $a,g\ge1$, and let $\lambda\vdash ab$ have $\lambda_1=b+2$. Write
$$
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$

**Theorem (proposed).** The ordinary Foulkes comparison $S\le T$ holds whenever
$$
                      \boxed{a\ge16(g+1)}.                            \tag{1}
$$
At $g\notin\{4,6\}$ we can use $a\ge15(g+1)$. At $g=1,2$ the comparison holds for every $a$.

The proof counts highest vectors. It makes no claim about the rank of the canonical Foulkes–Howe map. The unrestricted comparison remains open here. The companion notes treat [odd gaps](Odd-gap.md), [the remaining odd gaps through height $g+1$](Additional-odd.md) and [even gaps](Even-gap.md) in additional ranges, including all $g\ge a$. The final section gives an independent calculation at gap two, also covered by [four full columns](../distinct-omissions/Omissions.md), Theorem 1.

**Idea.** Complementation gives a multiplicity-free source. Once an earlier transfer theorem has removed shapes with many full columns, the exterior monomial describing the source starts with one long hook. We use the remaining hooks to mark a small set of columns. Determinants on separate blocks turn the marked expression into a highest vector. Its average could vanish. To control the signs, we repeat selected coordinate vectors and compute the resulting average on alternating tensors of quadratic forms. The local operator in §4 is positive definite.

## 1. Reduction and numerical bounds

### 1.1. Two descriptions of the target

Assume $S>0$. Then $\ell(\lambda)\le a$ by Pieri. Pad with zeros, put $q=b+2$ and set
$$
                       \sigma=(q-\lambda_a,\ldots,q-\lambda_1).
$$
By [rectangle complementation](../full-determinant/First-rows.md), §1, the source and target are the respective multiplicities of
$$
    \sigma\text{ in }\Lambda^a\operatorname{Sym}^2,\qquad
    (q^g,\sigma)\text{ in }\Lambda^b\operatorname{Sym}^{g+2}.
$$
Indeed, on $N$ sites of degree $k$, matrix Cauchy selects the permutation invariants of weight $(k^N)$ in $\mathbf S_\lambda\mathbb C^N$. Dualizing and twisting by $\det^q$ takes the weight to $((q-k)^N)$ and the character to $\operatorname{sgn}^q$. Here $q$ is odd.

The [exterior quadratic identity](../paired-columns/Comparison.md), equation (33), gives $S=1$. The Frobenius coordinates of $\sigma$ are $(\alpha_i\mid\alpha_i-1)$ for a strict partition $\alpha$ of $a$. A highest vector is the wedge of the monomials $y_i y_j$ with $1\le i\le\ell(\alpha)$ and $i\le j<i+\alpha_i$. This set is closed under replacing a later index by an earlier one, and counting indices gives the stated weight. Write
$$
 h=\alpha_1,\quad w=a-h,\quad u=\alpha_2,\quad r=g+1,\quad c=b+1.
$$
Here $h=\ell(\sigma)\le a-1$ because $\sigma_a=0$. Thus $\alpha_2$ exists, $1\le u\le w$, $u<h$, and $\lambda_a=q-(h+1)=g+w+1$.

The main construction uses a second description. Delete the first row and column of $\sigma$ to get the label $\tau$ with strict parts $\alpha_2,\alpha_3,\ldots$, length $u$ and size $2w$. At the even reference width $c$, on $b$ padded rows the positive and negative labels are
$$
                     \gamma=(c^g,h,\tau), \qquad (1^w).
$$
Indeed, the first deficit on the original $a$ rows is $\sigma_1-1=h$, the remaining positive deficits are $\tau$, and the $w$ zeros of $\sigma$ give excesses of one.

Use column matrices $X,Y,Z$ of heights $r,u,w$, respectively, on $b$ sites. By the [mixed Cauchy quotient](../reserve/Reserve.md), §1, $T$ counts symmetric polynomials of positive degree minus negative degree $r=c-a$ per site, highest of type $\gamma$ in the positive rows $\left(\begin{smallmatrix}X\\Y\end{smallmatrix}\right)$ and $(1^w)$ in the negative rows $Z$, modulo the entries of $XZ^{\mathsf t},YZ^{\mathsf t}$. To see the change of reference width, the site representation in this quotient is $\det^c\otimes(\mathbf S_\lambda\mathbb C^b)^*$, so the required permutation character is trivial. The row lengths fit since $r+u+w\le b$. A polynomial with these symmetries nonzero somewhere on the two incidence equations suffices.

### 1.2. Removing shapes with many full columns

For $g=1$ the [first-row theorem](../full-determinant/First-rows.md) applies. At $g=2$ we have $\lambda_a\ge4$, so [four full columns](../distinct-omissions/Omissions.md), Theorem 1, applies. Section 7 gives another argument for $g=2$.

For $g=3$ put $n=7$. For $g\ge4$ take $n=3m$, with $m$ the least even integer at least $g$ for which either $m-1$ or $m+1$ is prime. By [three receivers](../three-receivers/Three.md), Theorem 1, and [coupled receivers](../coupled-receivers/Pairs.md), Theorem 1, it suffices to consider
$$
                              w\le W=n-g-1
$$
whenever $a\ge n$. In fact $w>W$ implies $\lambda_a\ge n+1$. We have $n<6g$ for $g\ge4$ by Bertrand's postulate, using the next prime minus one as a candidate for $m$. Thus the required $a\ge n$ follows under all stated linear bounds.

### 1.3. A sufficient condition before the transfer reduction

Suppose $g\ge3$, $g\ne4$. Write $w=2gB+v$ with $0\le v<2g$. Define
$$
 d=\begin{cases}
 (r-2)/2 & r\text{ even},\\
 \lfloor(r-\lceil\log_2 r\rceil-1)/2\rfloor & r\text{ odd},
 \end{cases}\qquad
 s_*=\lceil w/g\rceil=2B+\lceil v/g\rceil .
$$
Take $L=\lceil w/d\rceil$, rounded up to even when $r$ is odd. Put
$$
 M=\max\{0,\lceil(2s_*+1-L)/2\rceil\},\qquad H=h-rL-2rM.
$$
Sections 2–5 give the comparison if $H\ge4r$, without assuming $w\le W$ or (1). We also use the same construction when $g=6$, $w=11$ and $H\ge18$, checked separately in §2.1. The case $g=4$ uses §6.

### 1.4. Checking the linear constants

We have $L+2M\le\max(L,2s_*+2)$. For $g\ge25$, [Nagura's prime interval theorem, p. 177](https://www.jstage.jst.go.jp/article/pjab1945/28/4/28_4_177/_pdf#page=1) gives $n<18g/5$ by applying the theorem just above $g$ and taking the prime minus one. Thus $W<13g/5$. Also $d\ge19g/50$, since $\lceil\log_2(g+1)\rceil+1\le6g/25$. The latter inequality holds at $25$ and at the powers of two starting at $32$, with constant left side between jumps. Hence $s_*\le3$, $L\le8$ and
$$
                w+(4+L+2M)r<15r .
$$
For $7\le g\le24$ the values of $W$ in order are
$$
 16,15,20,19,24,23,28,27,32,31,36,35,40,39,44,43,48,47.
$$
Again $W<3r$, $s_*\le3$ and $L\le8$. The same three inequalities hold for $g=3,5$ with $W=3,12$, respectively.

For $g=6$ we have $r=7$, $W=11$ and $d=1$. At $w\le10$, $L\le10$ and $s_*\le2$, so $w+(4+L+2M)r\le108<16r$. At $w=11$, $L=12$, $M=0$ and $a$ is odd. Thus $a\ge16r$ implies $a\ge113$, giving $H=a-11-84\ge18$. Finally, $g=4$ gives $W=7$ and §6 requires at most $a\ge79$. This proves the numerical reductions. The [integer check](bounds.py) and [transcript](bounds.txt) include every finite case.

## 2. A highest polynomial on two kinds of columns

Let $p=r$ until §6. First build a highest polynomial $Q$ of type $((c-pL)^g,h-pL)$ in $X$ alone, separately symmetric on $w$ marked columns of degree $g$ and $h-pL+g$ ordinary columns of degree $r$. We will specify the marked columns as coordinate vectors among $e_1,\ldots,e_g$, with each used at most $s_*$ times. The result must remain nonzero with at least $2M$ ordinary columns set equal to each used vector.

We need three constructions. Multiplication in the symmetric algebra on forms of a fixed degree means concatenation and symmetrization of the columns. Thus products of nonzero factors are nonzero. Under this multiplication highest weights add. We may keep separate symmetric algebras for different kinds of columns.

1. **Two copies of each axis.** In degree $k$ per column the rectangle of width $2k$ at height $1\le j\le k$ occurs on $2j$ sites. Take two groups of $j$ sites and $k$ pairs of determinants on these groups, using the initial $j$ rows. Keep the first pair unchanged and in $j-1$ other pairs exchange one position in turn. Keep all remaining pairs unchanged. Evaluate the symmetrized product on two copies of each of the first $j$ coordinate vectors. Each group must be a permutation basis. The exchanged determinants force agreement of the two orders in $j-1$ positions, hence everywhere. All surviving products equal one. In particular at $j=k$ the restriction to the pure axis generators is a nonzero multiple of the monomial with two copies of each generator, by its row weight.
2. **Full height.** At height $k$, every even width at least $k$ occurs in degree $k$ per site by the [rectangle construction](../disjoint-transfer/Surplus.md), §1. For odd $k$ the label $((k+1)^{k-1},1)$ occurs on $k$ columns of degree $k$. Complementation at width $k+1$ gives the label $(k)$ on linear forms.
3. **Even rows.** On $n$ columns of even degree $k$, every partition of $nk$ with even parts and length at most $n$ occurs. For the partition divided by two choose a semistandard tableau of weight $((k/2)^n)$, possible by dominance. Each tableau column specifies a determinant on the indicated sites, using the initial rows of that height. Square these determinants, multiply and symmetrize. Generic real evaluation gives a positive value. More generally, if $n_j$ copies of each axis $j$ are prescribed and the half partition dominates the sorted weights $k n_j/2$, choose a tableau of that weight. Distribute the appearances of label $j$ across its $n_j$ distinct sites, $k/2$ appearances per site. Each determinant uses distinct axes. A generic common real change of basis makes every such determinant nonzero. Thus this construction is detected on the prescribed list of repeated axes after a common change of basis.

### 2.1. The remaining $v$ marked columns

Temporarily omit the factors counted by $B$ and $M$. Put $C=H+r+v=c-2gB-pL-2rM$, which is even. Seek type $(C^g,H)$ on $v$ marked and $H+g$ ordinary columns. It suffices to find a marked type $\mu$ and a partition $\rho$ obtained by adding to $\mu$ a horizontal strip of size $r+v$, with
$$
                     \nu=(C-\rho_r,\ldots,C-\rho_1)
$$
occurring on the ordinary columns. Indeed $\mathbf S_{(C^g,H)}=\det^C\otimes(\operatorname{Sym}^{r+v})^*$ in $r$ dimensions. By duality the desired Littlewood–Richardson multiplicity in $\mathbf S_\mu\otimes\mathbf S_\nu$ is the Pieri multiplicity of $\mathbf S_\rho$ in $\mathbf S_\mu\otimes\operatorname{Sym}^{r+v}$.

For $v=0$ take $\mu$ empty and $\rho=(r)$. At even $r$ the unmarked type has even parts. At odd $r$ it is the sum of $((r+1)^g,1)$ and the even rectangle $((H-1)^r)$.

Suppose first that $g$ is odd and $v>0$, so $r$ is even. For $v=2k$ use $\mu=((2g)^k)$ from construction 1 with two copies of each of $k$ axes. For $v=2k-1$ use $\mu=((2g)^{k-1},g)$, with two copies of each of the first $k-1$ axes and one of the $k$th. In the latter case take the same construction on two groups of sizes $k$ and $k-1$, with $g$ determinant pairs on their respective initial rows. Use the empty determinant $1$ for $k=1$. Swap the first $k-1$ positions singly as before. The first group must have all $k$ axes, the second the first $k-1$, and agreement in the first $k-1$ positions forces the $k$th axis to be last. The determinant signs cancel. Extend $\mu$ by adding one box in its sole odd row if present and putting the rest of the required strip in the first row. The resulting $\rho$ is even with width at most $C$. Thus $\nu$ is even and construction 3 applies.

Suppose next that $g$ is even and $v>0$, so $r$ is odd. Omit zero parts in this table.
$$
\begin{array}{c|c|c}
 \text{case}&\mu&\rho\\ \hline
 v=2k&((2r)^{k-1},2r-v)&(3r,(2r)^{k-1})\\
 v=2k-1\le r&((2r)^{k-1},r-v)&((2r)^k)\\
 v=2k+1>r&((2r)^{k-1},3r-v)&(4r,(2r)^{k-1})
\end{array}
$$
Each $\mu$ has even parts and size $gv$. Each displayed $\rho$ adds a horizontal strip of size $r+v$, as is seen by interlacing. Construction 3 detects $\mu$ on $\lceil v/2\rceil$ axes with at most two copies apiece. Indeed its first $k-1$ parts are $2r\ge2g$ and the first $k$ already give its entire size. In the three cases $\nu$ is the corresponding componentwise sum below.
$$
\begin{array}{l}
 ((C-3r-1)^r)+((r+1)^g,1)+((2r)^{r-k}),\\
 ((C-2r)^r)+((2r)^{r-k}),\\
 ((C-4r)^r)+((2r)^{r-k})+((2r)^g).
\end{array}
$$
The full-height widths are even and at least $r$ when $H\ge4r$. Constructions 1 and 2 give all factors. In the extra case $g=6$, $w=v=11$, only the third line is used, with $k=5$ and $C=H+18$. Thus $H\ge18$ gives $C-4r\ge8$, sufficient here. All other steps only require the displayed factors and the column counts.

**Specializing the marked vectors.** On the chosen marked irreducible, the common kernel of evaluations on all common linear changes of the specified list of marked vectors is an invariant subspace. It is proper by construction, hence zero. Therefore the joint highest polynomial remains nonzero for generic repeated vectors of the stated multiplicities and arbitrary ordinary columns.

When $v\le g$, we can split every repeated pair into two distinct vectors. Indeed the more general evaluation restricts to the nonzero one just obtained. In this case take $v$ generic marked vectors. When $v>g$, keep the specified multiplicities with at most $\lceil v/2\rceil\le g$ distinct vectors. In either case the first $g$ coordinates of the distinct vectors are generically independent. A row operation of the form
$$
                         \begin{pmatrix}A&0\\ z^{\mathsf t}&1\end{pmatrix}
$$
takes them to the prescribed first coordinate axes. This operation preserves the joint highest line because its first $g$ parts coincide and adding earlier rows to the last row fixes the highest polynomial. The ordinary columns can be transformed freely. Hence the desired specialization is nonzero with at most $\lceil v/g\rceil$ copies per axis.

### 2.2. Restoring the other factors

Multiply on the marked group by $B$ copies of the width $2g$ rectangle at height $g$ in degree $g$, and on the ordinary group by $M$ copies of the width $2r$ rectangle at height $r$ in degree $r$, both from construction 1. This gives precisely $Q$. On the pure marked axes $e_1,\ldots,e_g$ each new factor contributes just one monomial, so the coefficient detected above remains nonzero. Let $s_j$ count the resulting marked copies on each used axis. Then $1\le s_j\le s_*$ and $\sum_j s_j=w$.

Specialize the marks accordingly. Among the ordinary columns choose the lexicographically largest vector $(t_j)$ of counts of those same axes that still permits a nonzero value. Equivalently, take the lexicographically largest simultaneous exponent list of the pure generators $x_j^r$ of the symmetric algebra. Lexicographic degree adds under multiplication because the coefficient ring in the remaining generators is a domain. Each new ordinary rectangle admits two copies of every used axis simultaneously, and its row weight excludes more. Hence $t_j\ge2M$ for every $j$.

## 3. Restoring $L$ blocks and imposing shear invariance

Adjoin $L$ blocks of $r$ columns. At even $r$ use the $r$th power of the determinant on each block. At odd $r$ couple the blocks in pairs, with $r$ determinant pairs as in construction 1. Use $\lceil\log_2 r\rceil$ of the pairs for exchanges. Assign distinct binary codes of that length to the $r$ positions. In one determinant pair per bit exchange all positions with that bit equal to one. All other determinant pairs use the original blocks.

On two copies of every coordinate vector the unchanged determinants force permutation bases. Each exchanged pair requires the sets of axes in the swapped positions on both sides to agree. Thus the two occurrences of each axis have identical codes and occupy the same position. The fully symmetrized double block is nonzero on two copies of every axis. In either construction the combined row character is $\det^{rL}$ and the degree per site is $r$.

Take the exterior monomial $f$ of label $\tau$, polarized as a tensor on $w$ symmetric pairs of $Y$ arguments. Evaluate it on the marks and multiply by the determinant of their $Z$ columns, $Q$ and all block polynomials. Assign each pair to one block, at most $d$ pairs per block. Give each of its two arguments a different occurrence of the original block determinant, using distinct occurrences throughout. By the definition of $d$, in every block at least one original determinant remains untouched. For an argument on marked column $i$ assigned a determinant on ordered columns $J$, replace the argument by
$$
                              Y_i-Y_J X_J^{-1}X_i.
$$
The assigned determinant clears the denominator by the adjugate formula. This expression is invariant under $Y\mapsto Y+AX$ and equivariant under changes of $Y$ rows. The full polynomial therefore has the required highest weight. Each marked site has net degree $g+2-1=r$. The correction is unchanged by scaling any column of its block, so the block degrees remain $r$. The total number of columns is $w+h-pL+g+pL=b$. Sum over all permutations of these columns.

## 4. A local averaging lemma

Use $m$ column labels with vectors $y_i,z_i$ in a space of $Y$ arguments and in $\mathbb C^s$ respectively. Assume
$$
 \sum z_i=0,\qquad \sum z_i\otimes y_i=0,\qquad
                        D=\sum z_i\otimes y_i^{\otimes2}.
$$
Let $\mathcal L(F)$ denote summation of a tensor $F$ on $s$ pairs, evaluated on the repeated arguments $y_{a_i}$ in pair $i$ and weighted by $\det(z_{a_1},\ldots,z_{a_s})$, over all ordered $a_1,\ldots,a_s$. This is contraction against $s$ copies of $D$ with alternation on the $z$ indices.

Choose $L$ distinct anchor indices uniformly in order and then sum as above over ordered $a_i$ outside the anchor list. In either or both arguments of pair $i$ one may subtract the $y$ vector at one designated anchor, with the same anchor used whenever both arguments change. The pattern of designated anchors and choices of arguments is fixed, and anchors may be shared by different pairs. Assume $n=m-s\ge L$ and $n>s$. Then this average on $\Lambda^s\operatorname{Sym}^2$ equals a positive scalar times $\mathcal L(AF)$ for a self-adjoint positive definite operator $A$ on that space, independent of $y$ and $z$.

Indeed we can first sum over distinct marked indices and average a uniform ordered injection of the anchors outside them, introducing the constant factor $(m-s)_L/(m)_L$ with falling factorials. Expand all subtractions. The term with none gives $\mathcal L(F)$. Consider a nonempty selection of arguments using the anchor value, meeting $l$ distinct anchors and $z$-marked pairs indexed by a set $S$. We have $l\le |S|$ because each pair uses at most one anchor. The marginal on these anchors is the uniform injection normalized by $(m-s)_l$.

We explain the surviving terms when removing all distinctness constraints. Marked indices themselves can repeat without effect because their $z$ determinant vanishes in that case. For the $l$ active anchors use inclusion-exclusion on equalities with one another and on equalities with the marked indices. Any resulting component joining two marks gives zero by the determinant. A free anchor component with no mark contributes at least one $y$ letter outside the marked components. There are exactly $2s$ $y$ letters, and each of the $s$ marked components must receive at least two for a nonzero term, by the two zero moments and independent summation. Hence every active anchor must join a mark. Each mark in $S$ lost at least one $y$ letter and must receive at least one. Therefore $|S|=l$, and the only surviving constraints match the $l$ active anchors bijectively to the $l$ marks of $S$. Each such term has inclusion-exclusion coefficient $(-1)^l$, as each component is just one anchor and one mark. The arguments reassigned must supply exactly two $y$ letters at every mark, and hence give $\mathcal L$ on a permutation of the tensor positions. The orthogonal projection back to alternating symmetric pairs does not affect $\mathcal L$.

There is an exact positive formula for the resulting operator. Equip the tensor powers with the standard Hermitian metric. Let $P_k$ be the orthogonal compression back to alternating symmetric pairs of the normalized symmetrizer on one chosen leg in each of $k$ pairs. The choice of legs and pairs does not matter, since pair permutations and internal swaps act by scalars on the compressed space. Each $P_k$ is positive semidefinite, and $P_0=I$.

Let $c_i\in\{0,1,2\}$ be the number of positions in pair $i$ with a subtraction allowed in the pattern. Let $\mathcal S_k$ list the sets $S$ of $k$ such pairs with $c_i>0$ and pairwise distinct designated anchors. For such a set write $b_S$ for the number of indices outside $S$ with $c_i=2$ whose designated anchor is outside the anchors of $S$. We claim
$$
 A=\sum_{k=0}^s \frac{k!}{(n)_k}
       \sum_{S\in\mathcal S_k}\left(\prod_{i\in S} c_i\right)
                  \left(1-\frac{b_S}{n-k}\right)P_k.
$$
Indeed the surviving matchings must preserve the number of moved legs at each changed pair. If two or more pairs have both legs moved, summing those matchings gives zero because whole pair permutations contribute their alternating signs. Matchings of $k$ singly moved legs sum to $k!P_k$, with the expansion sign cancelled by the collision sign. One additional doubly moved pair gives the same sum with a minus sign from its collision, and one extra denominator $n-k$. This proves the formula. Since $b_S\le s-k<n-k$, the coefficient of the identity is positive and all others nonnegative. This proves the lemma. The [direct averaging test](averaging.py) compares the formula with sums over injections in 155 patterns, with [exact output](averaging.txt).

## 5. Testing nonvanishing on the incidence equations

For each used axis $j$ make a disjoint group of $m_j=s_j+t_j+L$ labels, all with $X=e_j$. In this group allow $Z$ entries only on a specified set of $s_j$ rows, partitioning all $w$ rows among the groups. Choose $Y$ and these $Z$ entries as in the local lemma with $s=s_j$ and $m=m_j$. There is room since $t_j+L\ge2M+L\ge2s_j+1$. Put $Y$ and $Z$ zero elsewhere, leaving $X$ arbitrary there. The two incidence equations hold by the local zero moments.

In every potentially surviving assignment the marked $Z$ determinant requires exactly $s_j$ marked roles from group $j$. Each block takes at most one label from each group. Indeed an untouched original determinant would contain equal columns. At least $t_j$ ordinary positions must therefore come from each group. The maximality of $(t_j)$ forces equality in all groups. In particular each block contains exactly one label of each group.

Each original block determinant is now generically nonzero. Every correction assigned to it at a mark from group $j$ subtracts the $Y$ column of the unique label from group $j$ in that block. This is because $X_i=e_j$ is itself a column of the original block. Thus the anchor pattern for a fixed assignment of groups to marked roles is independent of the positions occupied inside the blocks. It is also independent of the permutations of all columns outside the groups. The exchanged determinants are never used in the corrections.

Fix the assignment of groups to the marked roles. The ordinary factor specialized on the group labels in marked and ordinary roles is independent of the ordering in each kind of role by symmetry of $Q$. Within group $j$ sum over its actual labels in the marked and anchor roles. This is, up to a positive counting factor, the local lemma. The remaining $t_j$ copies on ordinary roles all have the same $X$. Rearranging marks into consecutive groups in both the $Z$ determinant and the polarized tensor $f$ cancels the two permutation signs. We obtain the tensor product of positive definite operators of §4 applied to $f$, viewed as a vector in
$$
               \bigotimes_j\Lambda^{s_j}\operatorname{Sym}^2\mathbb C^u.
$$
Each group operator is independent of the actual $y$ and $z$ specialization on that group.

For clarity, we may test a sum of specializations to show the resulting scalar is nonzero. Number the $w$ quadratic monomials of $f$ in its exterior order. Assign them bijectively to the $w$ rows of $Z$, with one such ordering fixed globally, and partition these rows into the several groups in **all** ways of the specified sizes. For every such partition use in group $j$ a $Y$ column at zero, one at each unit vector occurring in its assigned monomials, and one at $e_i+e_l$ for each assigned pair $(i,l)$. Put coefficient 1 at this last column of its $Z$ row, $-1$ at the indicated unit vectors (twice for a repeated unit) and 1 at the zero column. Leave the other entries zero. This satisfies the two moment equations and the corresponding row of $D$ in §4 is $e_i\otimes e_l+e_l\otimes e_i$. At most $1+3s_j$ columns are needed. Fill unused positions with zero $Y$ and $Z$.

The sum over all partitions makes the product of the determinant contractions of §4 a positive multiple of taking inner product with $f$. Indeed each ordering inside each group occurs with the sign of that permutation, and regrouping the rows of $Z$ contributes the sign of the shuffle between groups. This lists every ordering of the $w$ basis pairs with exactly its exterior sign. The positive scalar for the unnormalized symmetric pairs is the same for all orderings. The tested scalar is therefore strictly positive for every assignment of groups to marked roles by positive definiteness of the tensor product. This is the step that prevents cancellation between different assignments of the marks.

Finally distribute the group labels on the ordinary positions and within each block and symmetrize all remaining free $X$ columns. On the ordinary factor this leaves the nonzero specialization defining $(t_j)$. At even $r$ it leaves one specialized determinant power on each block, nonzero on completing the coordinate basis. At odd $r$ it leaves the specialization of the **symmetrized double block** at two copies of each used axis. Indeed, all assignments containing two copies of an axis in one block already vanish by its unchanged determinant. Among the others the two original blocks have one copy each, and the ordering within the blocks has no effect on the preceding anchor contraction. Thus all the terms of that symmetrized specialization occur with the same positive proportionality factor. It is nonzero by completing to two copies of every axis and using the binary-code test of §3. The free-column symmetrization is multiplication of these nonzero symmetric polynomials in the ground polynomial ring. Its product is nonzero.

The sum of restrictions of our polynomial to the incidence equations is therefore nonzero. This proves the claimed occurrence.

## 6. The small even gaps 2 and 4

Here $r$ is odd. Use only one axis, the last one. Redefine
$$
 p=r+1,\quad L=\lceil 2w/p\rceil,\quad M=\max(0,\lceil(w-L)/2\rceil),\quad
 H=h-gw-pL,\quad H_0=H-2rM.
$$
The sufficient condition here is $H_0\ge r+1$, or
$$
                    h\ge gw+pL+2rM+r+1.
$$
At $g=2$ the right side is at most 18 for $1\le w\le2$. At $g=4$ it is at most 72 for $1\le w\le7$. Thus $a\ge79$ suffices there.

Use constructions 1 and 2 to make a symmetric ground polynomial $P_0$ on $H+g(w+1)$ columns of degree $r$, of type
$$
                          ((H+r(w+1))^g,H).
$$
Indeed $H_0$ has parity $1-w$. For $w$ odd take the height $r$ rectangle of even width $H_0$ and $(w+1)/2$ copies at height $g$ of width $2r$. For $w$ even take the height $r$ rectangle of even width $H_0-1$, the label $((r+1)^g,1)$ and $w/2$ copies at height $g$ of width $2r$. To each product append $M$ copies at height $r$ of width $2r$. As in §2.2 the maximum number $t$ of ordinary columns specialized to the last axis $e_r$ without killing the result is at least $2M+1$. Indeed the original full-height rectangle of width $H_0$ or $H_0-1$ permits one copy of $e_r$. Its restriction to a generic nonzero first vector is nonzero, and the determinant character transports that vector to $e_r$. Lexicographic degree adds under multiplication. Thus $t+L\ge w+1$.

Combine $P_0$ with the component $\operatorname{Sym}^{gw}$ on $w$ marked columns, polarized with $g$ letters at each. Pieri gives a joint highest vector $Q$ of shape $((c-pL)^g,h-pL)$ since the added horizontal strip is just the last $gw$ boxes of the last row. Its evaluation with all marked columns equal to $e_r$ is a nonzero multiple of $P_0$. Indeed the component on the $P_0$ highest line is nonzero. At a maximal first-factor weight in the support of a joint highest vector every simple raising of the first factor must give zero, since a higher supporting weight is absent. The second factor at that weight is the pure weight $(0,\ldots,0,gw)$.

Adjoin $L$ blocks of $p$ columns. On each use the product of the $r+1$ determinants omitting one column in turn in inherited order. This product is symmetric because interchanging adjacent columns reverses $r-1$ determinants and exchanges the remaining two. It has row character $\det^p$ and degree $r$ per column. The total number of columns is $b$. Perform the substitution and symmetrization in §3, assigning the two legs of each pair to distinct occurrences **on the same block**, with at most $p/2$ pairs per block.

Set $m=w+t+L$ copies of $X$ equal to $e_r$ and use the $Y$ and $Z$ data in §5 on them. Only $1+u+w\le1+2w\le m$ sites are needed since there are $u$ distinct unit vectors. Every marked column must occur on this axis. A block cannot have two copies even after clearing the substitutions. Some determinant contains both copies. If assigned a leg, its cleared value is
$$
             \det(X_J)Y_i-Y_J\operatorname{adj}(X_J)X_i=0
$$
because $X_i=e_r$ already occurs as a column of the singular matrix $X_J$. Thus precisely one repeated-axis label occurs on each block and $t$ on the ordinary factor. When an assigned determinant omits that label, all its $Y$ columns are zero. Otherwise the correction uses that label as anchor. Section 4 applies with $s=w$, $n=t+L>w$, giving a positive inner product with $f$ for every pattern of anchor positions. Finally the remaining symmetrized $X$ factors are independent of those positions by block symmetry and nonzero by completion with generic columns. Their product is nonzero. This completes the proof.

## 7. A second proof at gap two

The preceding construction gives an exact all-parameter conclusion at gap two with a short finite base. The [earlier transfer threshold](../disjoint-transfer/Transfers.md), Theorem 1, reduces the case $a\ge5$ to $w\le2$. If $a=1$ the prescribed first part is impossible, and at $a=3$ only $(\alpha_1,\alpha_2)=(2,1)$ qualifies. For $a\ge20$ the condition of §6 holds. In the remaining range $3\le a\le19$ odd, the two possible strict partitions are $(a-1,1)$ and, when $a\ge5$, $(a-2,2)$. Their positive labels in §1 are
$$
          \gamma=(c,c,a-1,2)\quad\text{and}\quad
          \gamma=(c,c,a-2,3,1)
$$
respectively. The following finite calculation uses the mixed model directly.

In general the exact target multiplicity for the positive label $\gamma=((c^g,h),\tau)$ in §1 is
$$
 T=\sum_{k=0}^{w}(-1)^{w-k}
      [s_\gamma]\ h_{b-k}[h_r]\,e_k[h_{r+1}]\,h_{w-k}.                   \tag{2}
$$
Indeed put $d'=r+u$. In the mixed polynomial ring, the $d'w$ incidence equations form a regular sequence. At rank $t$ of $Z$ the zero set has dimension $t(b+w-t)+d'(b-t)$. Its maximum at $t=w$ follows from $b\ge d'+w$, giving the required codimension in a polynomial ring. The Koszul resolution contributes the alternating exterior character on the tensor product of the positive and negative row spaces, with trivial action on sites. To obtain a column of height $w$ in negative letters only column shapes can contribute in any factor, by Littlewood–Richardson. In the Koszul factor the negative column of height $w-k$ gives the positive row of size $w-k$ by exterior Cauchy. In the polynomial ring the negative column of height $k$ requires $k$ different sites of negative degree one, by Pieri. Alternation on these letters and total site symmetry yield $e_k[h_{r+1}]$ on the positive letters of those sites. The rest give $h_{b-k}[h_r]$, proving (2).

At $r=3$, $w\le2$, use $2e_2[h_4]=h_4^2-p_2[h_4]$. For each highest coefficient use the shifted alternant rule. To remove a factor $p_j[h_d]$ from a coefficient at shape $\gamma$ in $D$ variables, subtract $j\beta$ from $\gamma+(D-1,\dots,0)$ for each weak composition $\beta$ of $d$ into $D$ parts. Discard negative entries and ties. Sort in decreasing order, take the sign of this sorting, and remove the staircase. To handle the remaining $h_m[h_3]$ apply $m h_m[h_3]=\sum_{j=1}^m p_j[h_3]h_{m-j}[h_3]$ recursively down to $m=0$. All steps use integers. The accompanying [exact calculation](small_gap_two.py) implements this recursion, with raw values in [the transcript](small_gap_two.txt).
$$
\begin{array}{c|rrrrrrrrr}
a&3&5&7&9&11&13&15&17&19\\\hline
w=1&1&7&19&36&56&78&98&121&143\\
w=2&-&4&96&468&1256&2430&3898&5554&7295
\end{array}
$$
All admissible entries are positive. This proves the comparison at $b=a+2$ odd for every $a$.
