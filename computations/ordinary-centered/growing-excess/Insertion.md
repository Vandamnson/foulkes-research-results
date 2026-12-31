# A pair projection in the first determinant insertion

Research draft of 31 December 2026, developed with OpenAI Codex. We prove the finite insertion statement used in [the quantitative comparison](Proof.md), §3. We use [the exterior insertion argument](../exterior-promotion/Proof.md) (IT), [marker reduction](../fixed-excess-ties/Promotion.md) (MR), and [column substitution](../all-fixed-excess/Reassignment.md) (RA). The letters $d,u$ in the statement below denote degrees local to this note.

## 1. Insertion with one distinguished old site

**Lemma (proposed).** Let $B$ have dimension $q$. Write $U=\Lambda^d B$, $X=\Lambda^{d+1} B$, with opposite symbol parities, and $R_{j,p}=F^jU\otimes F_*^pX$ for the two supercommutative powers. The odd derivation $D_z$ sends $x\in U$ to $z\wedge x$ and kills $X$. Write $T_r$ for the alternating coefficient of $D_{z_r}\cdots D_{z_1}$ as in IT. Take an additional labelled factor $\Lambda^u B$. Assume
$$
 0\le L\le u\le q,\qquad j+p\le q-L,\qquad
 0\le r\le(j-d)_+,\qquad 0\le d<q .
$$
Twist $T_r$ by $\det B$ and carry the extra site unchanged. On the two indicated output factors project onto
$$
 \Lambda^{q-r} B\otimes\Lambda^u B
 \quad\longrightarrow\quad
 \bigoplus_{t\ge L}\mathbf S_{(2^t,1^{q-r+u-2t})}B ,
$$
where only summands present in the exterior Pieri product are included. The resulting map
$$
 \det B\otimes\Lambda^uB\otimes R_{j,p}
 \longrightarrow
 \left(\bigoplus_{t\ge L}\mathbf S_{(2^t,1^{q-r+u-2t})}B\right)
                         \otimes R_{j-r,p+r}
$$
is injective.

### Restricting the insertion letters

Write $B=B'\oplus E$, $\dim E=L$, $n'=\dim B'=q-L$. First the map $T_r$ remains injective if its $r$ arguments are restricted to $B'$, while both its site spaces still use all of $B$. The case $r=0$ is immediate. For a positive insertion it suffices by iteration to prove joint-kernel vanishing when $j\ge d+1$ and $j+p\le n'$. In particular $n'\ge d+1$.

Use the IT complex on the space of lines $\mathbb P(B')$, with terms
$$
 R_{j-i,p+i}\otimes\mathcal O(i),\qquad -p\le i\le j .
$$
All higher cohomology of its terms vanishes since $p\le n'-d-1<n'$. For $n'=1$ one necessarily has $p=0$. The degree-zero hypercohomology therefore computes the joint kernel. Write $Q'$ for the tautological quotient and $\mathcal L=\mathcal O(-1)$ for the tautological line. In each fibre $B/\mathcal L=Q'\oplus E$. For $d\ge1$ the marker kernel is $\mathcal L\otimes\Lambda^{d-1}(Q'\oplus E)$ and the untwisted receptor cokernel is $\Lambda^{d+1}(Q'\oplus E)$. As in IT, split locally into kernel, paired and cokernel summands. Reverse transfer contracts the positive-degree part on the paired summands. The surviving cohomology sheaf at degree $-v$, $0\le v\le p$, is therefore
$$
 F^{j+v}\big(\Lambda^{d-1}(Q'\oplus E)\big)
 \otimes F_*^{p-v}\big(\Lambda^{d+1}(Q'\oplus E)\big)
 \otimes\mathcal O(-j-2v).
$$
For $d=0$ the marker kernel is zero and $j+v>0$, so these sheaves vanish.

For $d\ge1$ each constituent $\mathbf S_\nu Q'$ in the two powers satisfies
$$
              |\nu|\le(d+1)(j+p)-2(j+v),
$$
since the copies of $E$ are constant. A contribution to total degree zero requires cohomology in degree $v$. By [the Grassmannian Borel–Weil–Bott formula, Theorem 3.1](https://arxiv.org/pdf/2511.03519#page=10), applied exactly as in IT with ambient dimension $n'$, the entry $j+2v$ must cross exactly $v$ entries in the list $\nu_1+n'-1,\ldots,\nu_{n'-1}+1$ without repetition. Since $p\le n'-2$, this forces $\nu_{n'-1-v}\ge j+v$. Hence
$$
              (n'+1-v)(j+v)\le(d+1)(j+p).
$$
The left side is concave on $[0,p]$. Its endpoint values are $(n'+1)j$ and $(n'+1-p)(j+p)$, both strictly larger than the right side. This proves the vanishing. Iteration applies because the marker count just before the last insertion is at least $d+1$, and the sum of the two counts never changes.

### Why the projected map detects every input

Take a nonzero input and a fixed basis of $B$. Choose an old-site exterior basis coefficient $e_I$ with nonzero vector coefficient $f_I$. Choose any $L$ basis elements of $I$ for $E$, and use the complementary basis for $B'$. Restricted insertion on $f_I$ has some nonzero coefficient at an $r$-subset $J$ of the basis of $B'$. After the determinant twist the corresponding pair basis vector is $\pm e_{[q]\setminus J}\otimes e_I$. Each of the $L$ chosen coordinates occurs twice in this pair.

The full pair weight space having those double occupations lies in the retained direct sum. Indeed a partition $(2^t,1^{q-r+u-2t})$ with $t<L$ has sum of its first $L$ parts strictly below $2L$ and cannot dominate the decreasing rearrangement of this weight. Thus the projection acts identically on this pair weight space, and the nonzero coefficient survives. This reasoning also covers $r=0$. No choice of a common $E$ working for all inputs is needed because the projected map itself is independent of $E$. $\square$

## 2. Sharpness of the dimension restriction

The dimension hypothesis can matter even when $q-r\ge L$. Take $q$ even, $1\le L<q$, $d=0$, $j=r=1$, $p=q-L$, $u=L$, and even marker parity. The receptors are exterior powers of $X=B$. Thus $j+p=q-L+1$. The old and receptor factors $\Lambda^L B\otimes\Lambda^{q-L} B$ contain the determinant via exterior coproduct. Including the insertion determinant, the input contains $(\det B)^2$.

On the pair $\Lambda^{q-1}B\otimes\Lambda^LB$ the retained part has only the type $(2^L,1^{q-1-L})$. Tensoring it with the remaining receptor $\Lambda^{q-L+1}B$ cannot give $(2^q)$ by vertical Pieri, since the last row would require two added boxes. Hence the indicated determinant-square input is killed. This is an obstruction to extending the insertion lemma beyond its hypotheses, without implying a failure of ordinary Foulkes.

## 3. Return to ordinary letters and the RA substitution

Transposition sends each pair label $(2^t,1^{D+u-2t})$ to $(D+u-t,t)$, where $D=q-r$. The isotypic selection on the pair is natural, for instance by the central idempotents on the polarized pair tensor positions. Its evaluation on odd letters gives exactly the exterior projection above. The retained ordinary summand is the part of $\operatorname{Sym}^D V\otimes\operatorname{Sym}^u V$ with second part at least $L$.

Realize the two factors as two matrix columns $x,y$, and let $I_2$ be the ideal of their $2$-by-$2$ minors. The retained summand is precisely the bidegree $(D,u)$ part of $I_2^L$. Indeed the highest lines for $t\ge L$ are spanned by
$$
      x_1^{D-t} y_1^{u-t}(x_1y_2-x_2y_1)^t
$$
and their entire row-group modules lie in this ideal. Conversely the generating products of $L$ minors all transform under the column $\operatorname{GL}_2$ by $\det^L$. Multiplying by arbitrary polynomials gives only column labels of second part at least $L$, so Cauchy gives the reverse containment. This description stays valid after adjoining all other columns.

The distinguished column eliminated in RA §2 is one of the new small columns, distinct from this pair. Substitution of a linear combination of all other columns fixes both pair columns and their minors. It therefore sends the ideal power into itself with the coefficient variables adjoined. Each coefficient separately is in the same ideal power, including when either or both of the pair receive increments. Extracting the core type and keeping the residual permutation characters commute with this constraint. In RA §3 choose a donor outside the pair. Then the horizontal-strip comparison and the replacement of the core by a lifted kernel tensor with the restricted pair throughout. The earlier degree filtration and the row-deletion comparison only tensor with the pair, and all further marker insertions leave the two labelled pair factors alone.

In particular, when MR §3 reaches the active low kernel, carrying this projection poses no extra condition on its individual degree counts. The projected pair is external and the contractions on that kernel act only on the active sites. As in MR one checks injection separately at every original count of the receptors, whose new counts are distinct. The anticommutator argument preserving joint kernels then applies to the entire low factor.
