# Simultaneous powers in the scalar coefficients

This is a proposed dimension argument for the obstruction to centered restriction. We use the [height proof](../staircase-contractions/Height.md), the [first power bound](Defect.md), and two [support lemmas](Support.md). The distinction between a containment of spaces and a dimension bound is important in Section 5.

## 1. Statement and notation

Consider the boundary
$$
          a=q+k,\quad n=b=a+1,\quad B=a+k,\quad p=B-q=2k,
          \qquad 3\le l=\ell(\nu)\le k-1,\quad q=\nu_1\ge1 .
$$
Write $K=k-1$ and $\rho=(B,\nu)$. Let $c$ be the codimension of the image of the centered restriction in the unrestricted space on $a$ sites of type $\rho$, imposing cap $a$ on the $n$ sites before restriction. Let $V_a$ denote the sum-zero subspace of the coordinate space on $a$ labels. Write $J_d\subset\operatorname{Sym}V_a^*$ for the ideal of $d$th powers of the coordinate covectors, and $(J_d)_t$ for its part of degree $t$.

In $S_\nu V_a^*$ let $F_e$ be the image of the tensors on the full coordinate space supported on at most $e$ labels. Equivalently use the exterior powers of degrees $\nu'_1,\ldots,\nu'_q$, then project to the Cartan summand. This projection preserves every coordinate multidegree and commutes with restriction. Indeed the Cartan projection and inclusion in the tensor product of exterior powers are natural, obtained from the symmetries of tensor positions in characteristic zero. Set $F_e=0$ for $e<l$ by the first exterior slot of degree $l$, and write $G_e=F_e/F_{e-1}$.

**Theorem.** Under these assumptions,
$$
  c\ \le\
  \sum_{t=0}^{K}\ \sum_{e=l}^{K}
     \dim\left((J_{K-t+e+1})_t\otimes G_e\right)^{\mathfrak S_a}.       \tag{1}
$$
In particular $c=0$ when $l=K$. The shift by one in the subscript of the ideal comes from treating together every label at the same scalar exponent.

Let $\Omega$ be the set of $n$ labels. Use $V=V_n$, $v_i=e_i-\mathbf1/n$, $\ell_i$ the coordinate on $V$, $H_z=\ker\ell_z$, and $c_j=1+\nu'_j$. By [the first power bound, Section 1](Defect.md#1-the-coefficient-of-largest-residual-degree), a nonzero class in degree $t$ of the filtered dual cokernel gives, for each $z\in\Omega$, a tensor $R_z$ in
$$
          \left(\operatorname{Sym}^t H_z^*\otimes S_\nu H_z^*
                   \right)^{\mathfrak S_{\Omega\setminus\{z\}}}.
$$
The $H_z$ are copies of $V_a$. The family is equivariant and any one $z$ determines it. The long-column arguments lie in the exterior powers of $V$ of degrees $c_j$ and are passed to $R_z$ by contraction with $\ell_z$ in each slot. We absorb the fixed normalization of these contractions into $R_z$. For a tuple $D=(D_1,\ldots,D_q)$ of coordinate sets of sizes $c_j$, write $R_z(D)$ for this evaluation on $\bigotimes_j v_{D_j}$, where $v_D$ is the ordered wedge of the $v_i$ with $i\in D$. The support of the tuple is the union of its sets. In particular if $z$ is absent, each contraction gives $-1/n$ times a wedge of differences on the indicated set, up to the ordering sign.

## 2. The covering equations

Put $u=K-t$. By [the first power bound, Section 2](Defect.md#2-near-a-second-site),
$$
                            R_z\in (J_{u+l})_t\otimes F_K .
$$
Here membership in $F_K$ follows from the [support lemma](Support.md) and the upper union bound in the height proof, since $k+q=a$. If $t<u+l$ the class is zero. Henceforth let
$$
                 u+l\le d\le t,\qquad e=d-u,\qquad
                 Q=q+e,\qquad L=n-Q .
$$
Thus $l\le e\le K$ and $d\ge3$.

For any tuple $D$ with support of size at least $Q$, take $L$ distinct short inputs $v_j$ whose labels in a set $M$ complete the support to all $n$ labels. The covering test makes the remaining short polynomial zero. In terms of the diagonal short variable $y\in V$, the resulting relation after division by a common nonzero falling factorial is
$$
   \sum_{z\in\Omega}\ell_z(y)^d T_z(y)=0,\qquad
   T_z|_{H_z}=\epsilon_z R_z(D),\qquad
                 \epsilon_z=\prod_{j\in M}\ell_z(v_j).                 \tag{2}
$$
Indeed $p-t-L=d$. In the expansion (4) of the height proof only the top coefficient with every derivative on its pure power survives the restriction after removing $\ell_z^d$. Each $T_z$ has degree $t$.

We also use the same calculation with $Q+1,L-1,d+1$ when the tuple has support of size at least $Q+1$. The binary string argument of the first power bound gives $R_z(D)\in (J_{d+1})_t$ in that case. It applies because $2t+d+1\le(n-1)d$ for $d\ge3$, $t\le k-1$, $n-1\ge k+1$. Thus
$$
               R_z\bmod (J_{d+1})_t\quad\text{has transverse part in } F_e .
                                                                         \tag{3}
$$
Indeed apply the dual support lemma on $\Omega\setminus\{z\}$ with $e+1+q\le a$ to the tuples avoiding $z$.

## 3. Extracting all labels at exponent $d$

Filter the possible top coefficients first by the nested ideals $J_d$. Inside $(J_d/J_{d+1})_t$ use the descending filtration by at least $m$ distinct $d$th powers as factors. Thus the $m$th space is the sum of multiples of $\prod_{i\in I}\ell_i^d$ with $|I|=m$, taken modulo $J_{d+1}$. We take $1\le m\le\lfloor t/d\rfloor$. In this filtration, the quotient at $m$ is a direct sum over these $I\subset\Omega\setminus\{z\}$, with the summand
$$
         U_O=\left(\mathbb C[X_i:i\in O]\big/
                   (X_i^d:i\in O,\ \sum_{i\in O}X_i)\right)_{t-md},
\quad
       S=I\cup\{z\},\quad O=\Omega\setminus S.                       \tag{4}
$$
The ideal notation in (4) imposes the listed powers and the one linear relation. The map multiplies a representative by the product of the $d$th powers in $I$. Terms containing any of the labels in $I$ are killed after multiplication, so the linear relation among the other coordinates is respected. A further $d$th power belongs to the next filtration space. These maps together are onto.

For injectivity reduce modulo powers $d+1$ on $I$ and $d$ on $O$, in the coordinate ring of $H_z$. Only the chosen subset survives. In the resulting ring multiplication by the product of the $m$ powers embeds (4). We need the same assertion on $V$ with the $m+1$ powers in $S$ instead of those in $I$. Here is a proof of both.

Write $f=t-md$, $o=|O|=n-1-m$. Before imposing the linear relation, the outside truncated ring splits into binary strings for multiplication by $T=\sum_{i\in O}X_i$ as in the first power bound. Its degree-$f$ quotient by $T$ is the sum of the initial vectors of strings starting in that degree. Their length in lowering steps is $o(d-1)-2f$, which satisfies
$$
                    o(d-1)-2f\ \ge\ (m+1)d .
$$
In fact the difference is $(n-1)(d-1)-2t-d+m\ge0$. Tensor a string with $m$ or $m+1$ new variables each truncated at exponent $d+1$ and impose $T$ equal to minus their sum. For a string of this length the resulting power relation on the sum vanishes already. Hence the product of the $d$th powers times its initial vector survives, independently in each string. This proves injectivity.

On the associated quotient let $C_z$ be the coefficient in $U_O\otimes F_e$ corresponding to $I=S\setminus\{z\}$, using (3). It is invariant under permutations of $I$ and of $O$ acting simultaneously on the factors. For $w\in S$ the coefficient with distinguished label $w$ is $C_w=(wz)C_z$. The permutation fixes $U_O$ pointwise. The long-slot evaluation convention for $C_z(D)$ includes contraction by $\ell_z$ in every slot as for $R_z(D)$.

Reduce (2) modulo powers $d+1$ on $S$ and $d$ on $O$. Only the indices in $S$ survive. In the term indexed by $z\in S$, after taking out $\ell_z^d$, the remaining coefficient may be restricted to $H_z$. Only the summand involving the other $m$ labels in $S$ survives there. Higher scalar filtration terms vanish. The common product $\prod_{w\in S}\ell_w^d$ can be canceled by the string calculation. For a tuple of support exactly $Q$, the set $M$ is the complement of this support. Since $\ell_z(v_j)=\mathbf1_{z=j}-1/n$, the result is
$$
             \sum_{w\in S} C_w(D)=
                       n\sum_{w\in S\setminus\cup_jD_j}C_w(D).        \tag{5}
$$
We will use $Q\le o$. Indeed $m\le K/e$ and $(e-1)(K-e)\ge0$ give $m+e\le K+1=k$.

## 4. A finite symmetrization operator

For $h\ge1$, fix $q$ exterior degrees $r_1,\ldots,r_q\ge0$. In the tensor product of these exterior powers on $h$ variables, take the subspace invariant under permutations of the variables and supported on all $h$ labels. All calculations may also be made with additional coefficients on which the permutations act trivially. For a tensor $f$ on this subspace, in each of the $h$ substitutions replace the variable of one label by minus the sum of all $h$ variables in every slot. Define $Jf$ to be $f$ plus the sum of the resulting tensors, retaining only the part supported on all $h$ labels.

**Lemma.** Every eigenvalue of $J$ belongs to
$$
                          \{0,\ 1-h,\ h+1\}.                        \tag{6}
$$

To prove this put $H=h+1$. On $H$ variables impose that their sum is zero, with this relation in every exterior slot. Map $f$ to the symmetric tensor on these variables obtained by summing $f$ over the $H$ choices of the omitted label. Denote this map by $A$. Let $B$ eliminate the last variable by the sum relation and then keep only the part supported on all the others. Thus $J=BA$. For nonzero eigenvalues it suffices to examine $AB$.

By inclusion and exclusion, $AB$ on the invariant tensors is
$$
             \sum_{i=1}^H\ \sum_{T\subseteq[H]\setminus\{i\}}
                       (-1)^{|T|} M_{i,T}.
$$
Here $M_{i,T}$ sets the variables in $T$ to zero, adds their sum to the variable at $i$, and leaves the others unchanged. This is the effect of eliminating label $i$ before setting the variables in $T$ to zero. The dual of the quotient by the sum relation is the sum-zero subspace. On this dual the transposed map is the simultaneous substitution in all exterior powers sending each basis vector labeled in $T$ to the one at $i$, and fixing the rest. It preserves the sum-zero subspace. We can bound its summed spectrum on the entire invariant tensor product before restricting to that subspace.

These replacements never increase the size of the support. Consider the quotient at a fixed support size. On an input pure coordinate tensor of support at most $H-2$, for each $i$ there is an unused label other than $i$. Toggling it in $T$ cancels the terms in pairs. At support $H-1$ only the missing label $i$ contributes. The empty $T$ gives the identity, and each singleton $T$ is the transposition of its element with $i$ on this tensor, with a minus sign. Larger $T$ decrease support or give zero. On an orbit sum, the singleton replacements together give $H-1$ times that sum before the sign, since each tensor with one missing label has $H-1$ such preimages. Equivalently apply the replacements to a permutation average of a pure tensor. Thus the diagonal scalar is $2-H$. At support $H$ only the empty $T$ contributes to the same support for each $i$, giving $H$. This proves (6). The same bound holds on the dual of the full-support subspace for the transposed operator. $\square$

## 5. Bounding the multiplicity at one set of powers

We show that the coefficient space allowed by (5) has dimension at most
$$
                 \dim (U_O\otimes F_{e-1})^{\mathfrak S_I\times\mathfrak S_O}.
                                                                         \tag{7}
$$
Use a descending filtration of the transverse space $F_e$. A raw tensor means a tensor of covectors in the $q$ exterior powers on $\Omega\setminus\{z\}$ before imposing the sum relation, supported on at most $e$ labels. Slot degrees are $c_j-1$. For a basis monomial count the total number $r$ of occurrences of labels from $I$, with repetitions in different slots, and the number $h$ of distinct such labels. Order $(r,h)$ lexicographically. Filter by the images of the spans for which this pair is at least a chosen pair. Projection to the Cartan summand preserves these counts. For tensor products with $U_O$ the filtration is on the transverse factor only.

Give $F_e/F_{e-1}$ the quotient filtration. Choose an $\mathfrak S_I\times\mathfrak S_O$-equivariant section of this quotient respecting the filtrations. One can split each step of the finite filtration successively by complete reducibility. In the resulting complement, a nonzero element can be represented by raw tensors with minimum pair $(r,h)$ equal to the largest filtration index in which its quotient class lies. Such a representative can be chosen invariant by averaging whenever the element is invariant. In particular one cannot increase its minimum pair even by changing the representative modulo tensors of support at most $e-1$. Apply the Cartan projection to the raw representative before evaluation. This preserves the minimum pair by its choice and makes the centered image in the product of exterior powers equal to the given coefficient.

It suffices to show that a $C_z$ satisfying (5) and lying in $U_O$ tensored with this complement is zero. Indeed projection along the complement to the right side of (7) is then injective on the possible coefficients. This argument leaves the lower support contributions in the dimension bound. They need not vanish on a tuple involving the distinguished label.

Assume such a coefficient is nonzero. Choose a representative as above and its minimum pair $(r,h)$. In the part at this pair fix the counts $r_j$ from $I$ in each slot, so $\sum_j r_j=r$. Fix $h$ labels $I_0\subseteq I$. For each ordered tuple of subsets $T_j\subseteq I_0$ of size $r_j$ and union $I_0$, let $f_T$ be the raw coefficient on the outside exterior powers after taking these label wedges first in each slot. Its support on $O$ is at most $e-h$. Choose outside sets $D'_j\subseteq O$ of sizes $c_j-r_j\ge1$ and total union $Q-h$. Define
$$
         f(T)= f_T\left(\bigotimes_j\Delta_{D'_j}\right)\ \in U_O .
$$
Here a difference wedge on one point is the scalar one. Use a common orientation convention in each slot, namely $\Delta_{D'}$ is contraction of its coordinate wedge by the all-ones covector. The array $f$ is invariant under permutations of $I_0$, alternating within each slot.

Put $D_j=T_j\sqcup D'_j$, in that order. In evaluating $C_z(D)$ each column determinant has row covectors $\ell_z$ followed by the covectors of a raw term. The matrix consists of coordinate equalities minus $1/n$. Since $z$ is absent, the remaining row labels must all belong to $D_j$ for a nonzero determinant. They can contain at most $r_j$ labels from $I$. Minimality forces equality in each slot. Therefore $C_z(D)$ is $f(T)$ times a fixed nonzero factor, the product of $(-1/n)(-1)^{r_j}$ over the slots. All $w\in S$ absent from $D$ give this same value for $C_w(D)$.

For $w\in I_0$, evaluate $C_w(D)=C_z((wz)D)$. In a slot containing $w$, the input now contains $z$ instead. A nonzero determinant allows at most one row label absent from the input, because two missing rows would coincide. Thus there are again at most $r_j$ row labels from $I$, and equality is forced in all slots. Every such slot uses $T_j\setminus\{w\}$ and one new label from $I$, distinct from the retained labels. In the original position of $w$ this extra row takes the common value $-1/n$ and the row of $z$ uses its coordinate equality. This contributes one minus sign relative to the unswapped expansion, accounting for the interchange of the two rows. Consequently in each occurrence the label $w$ is replaced by minus the sum of the labels in $I$, independently between the slots. Repeated labels within a slot give zero.

Among these replacements, fewer than $h$ distinct labels from $I$ are excluded by the minimal pair. More than $h$ leave fewer than $e-h$ outside labels in the raw coefficient. They give zero, since a product of $q$ differences on a union of $Q-h$ labels tests only support at least $Q-h-q=e-h$. Hence exactly one label outside $I_0\setminus\{w\}$ must occur among the replacements. There are $|S|-h$ choices, all giving the same expression by symmetry, one of them the original $w$. After removing this common factor the operation is replacement by minus the sum on $I_0$, retaining full support $h$.

Divide (5) by the common nonzero determinant factor and by $|S|-h$. When $h=0$ the equation is $f=nf$. For $h>0$ it is
$$
                                  J^* f=nf .
$$
Indeed the replaced objects in the evaluation are the arguments of $f$. This is precisely the transpose of the substitution operator of Section 4, with projection to full support on both sides. As $h+1\le m+1<n$, (6) forces $f=0$ in all cases.

It follows that each $f_T$ vanishes on the indicated outside difference tuples. Larger unions already give zero by the support bound. Apply [the relations with a support bound](Support.md#relations-with-a-support-bound) on $O$ at $s=e-h$, using $s+q\le o$. Modulo support at most $e-h-1$, each outside tensor is a sum of terms obtained by wedging the outside all-ones covector into tensors supported on at most $e-h-1$ labels. In $H_z^*$ this covector is minus the sum on $I$. After restoring the $T_j$ factors the lower support terms use at most $e-1$ labels, and each wedge term has support at most $e$ and strictly more than $r$ occurrences from $I$. This change can be performed for every choice of $I_0$, slot counts and subsets at the minimum pair. If needed apply the Cartan projection at the end, preserving all the counts. This increases the minimum pair modulo $F_{e-1}$, a contradiction to the choice of representative. This proves (7).

## 6. Summation

At fixed $z,t,d,m$, all coefficient sets $I$ form one orbit. The space on the right side of (7) is the invariant dimension for the entire scalar quotient of Section 3 tensored with $F_{d-u-1}$, by the direct sum description (4). Summing over $m$ thus gives the upper bound
$$
       \dim\left((J_d/J_{d+1})_t\otimes F_{d-u-1}\right)^{\mathfrak S_a}.
$$
Here and in summing the transverse filtration we use exactness of finite-group invariants. Sum over $u+l\le d\le t$, expand $F_{d-u-1}$ in its successive quotients $G_e$, and collect a given $G_e$ for all $d\ge u+e+1$. This telescopes to $(J_{u+e+1})_t$ since $(J_{t+1})_t=0$. Summing over $t$ proves (1). $\square$
