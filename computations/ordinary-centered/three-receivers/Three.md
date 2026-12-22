# Eight full columns at gap three

Research draft of 22 December 2026. Work over $\mathbb C$. Independent review and formal verification are pending.

## 1. Statement

**Theorem 1.** Suppose $b=a+3$ and $\lambda\vdash ab$. For stable Schur multiplicities,
$$
      \boxed{\quad \lambda_a\ge8\quad\Longrightarrow\quad
         [S^a(S^b V)]_\lambda\le [S^b(S^a V)]_\lambda .\quad}       \tag{1}
$$
Here $S^n$ denotes the symmetric power. The [December 14 transfer](../disjoint-transfer/Transfers.md#6-small-gaps) uses thirteen full columns for its gap-three result outside a collection of shapes near the rectangle, with [a separate argument](../disjoint-transfer/Surplus.md) giving twenty-five columns for all shapes at this gap when $a\ge24$.

We select two old slots that the first two receivers have left unused. Varying the last donor for the third receiver forces invariance under shears between the two unused slots. At odd $b$ this contradicts the slot character unless the preceding transfer vanishes. At even $b$ it yields equations involving products of two disjoint root operators from the earlier work. We give a separate proof for the resulting family of shapes, using products of highest vectors on cubic forms.

More than $a$ rows give zero on the left of (1) by Pieri. For the transfer let $a\ge7$, use $a$ letters by stability and write
$$
                 d=b-8=a-5\ge2,\qquad m=d+1=a-4.
$$
With $X$ the matrix of $a$ old covector slots and $\Delta=\det X$, removing eight full columns writes the input as $\Delta^8 F$. The residual polynomial $F$ is symmetric of degree $d$ in each old slot. Indeed multiplication by $\Delta^8$ shifts both letter and slot labels by $(8^a)$ in matrix Cauchy and preserves the permutation character.

## 2. The two patterns

Use three empty receiver slots $u,v,w$ and set
$$
 E_{pq}=p\cdot\partial_q,\qquad
 D_{u,A}=\prod_{i\in A}E_{ui},\qquad
 G_{ABC}=D_{w,C}D_{v,B}D_{u,A}.
$$
Old slot indices also denote the slots themselves. Each of $A,B,C$ has size $m$. The following patterns and all their old relabellings will suffice.

**Different sets.** Partition the old slots into a set $I$ of size $d$ and five positions $x,y,j,k,l$. Choose $r,s$ distinct in $I$. Use
$$
       A=I\cup\{x\},\qquad B=I\cup\{y\},\qquad
       C=(I\setminus\{r,s\})\cup\{y,k,l\}.                         \tag{2}
$$

**Equal sets.** Partition the old slots into a set $I$ of size $d+1$ and four positions $j,k,l,h$. Choose $r,s,t$ distinct in $I$. Use
$$
             A=B=I,\qquad C=(I\setminus\{r,s,t\})\cup\{k,l,h\}.     \tag{3}
$$

**Lemma 2.** There is a single equivariant map from the indicated full-column part of the source into the ordinary target whose kernel consists of the inputs $\Delta^8 F$ for which $G_{ABC}F=0$ in both (2) and (3).

**Proof.** Use a matrix $P$ of three rows and $a$ columns with independent entries, so the substitution for the three receivers is $[u\ v\ w]=XP^{\mathsf T}$. Call a position $(u,i)$ missed when $i\notin A$, and likewise for $v,B$ and $w,C$. There are twelve missed entries. Cover eight of them by two disjoint two-by-two arrays of missed entries as follows.

| Pattern | First array, rows and columns | Second array, rows and columns |
| --- | --- | --- |
| (2) | $(u,v)$ and $(k,l)$ | $(v,w)$ and $(j,x)$ |
| (3) | $(u,v)$ and $(j,k)$ | $(u,v)$ and $(l,h)$ |

Let $Q(P)$ be one quarter of the product of the two squared minors on these arrays and the four individual remaining missed entries. This is a product of eight minors with a scalar. Modulo the squares of all entries of $P$, a squared two-by-two minor equals $-2$ times its four entries multiplied together. Consequently
$$
                 Q(P)\equiv \prod_{\mathrm{missed}\ (z,i)} P_{zi}
                        \pmod{(P_{zi}^2:\text{ all }z,i)}.         \tag{4}
$$
Lift each minor to the determinant of $X$ replacing its indicated columns by the corresponding receivers in the specified order. The resulting product $B_{ABC}$ including the scalar becomes $\Delta^8 Q(P)$ under substitution. At an old slot used $q$ times in the transfers its determinant degree is $8-(3-q)$. Its final degree is thus $d-q+8-3+q=a$. A receiver has determinant degree four and transfer degree $m$, again totaling $a$. The determinant twist is the required one.

Choose one representative of each pattern and sum
$$
           \mathcal T(\Delta^8 F)=
           \sum_{\text{two patterns}}
            \operatorname{Av}_{\mathfrak S_b}(B_{ABC}\,G_{ABC}F).
$$
After substitution divide by $\Delta^8$, retain old multidegree $(d^a)$, and take the coefficient of the product of all entries of $P$. Denote this recovery by $R$. For any permutation, factoring $X$ out of each determinant gives a polynomial in $P$ alone after division. A receiver role of $G_{ABC}F$ placed on an old slot already has degree $d+1$ there and is excluded. On the original placement (4) selects exactly the Taylor coefficient returning one letter from each receiver to each of its donors. Thus it gives the Fischer adjoint applied to $G_{ABC}F$, since all Taylor factorials are one. Permuting receivers permutes rows of $P$. Old permutations permute columns and old arguments, with positive sign from the eighth determinant power. Pairing with symmetric $F$ therefore gives
$$
      \langle F,R\mathcal T(\Delta^8 F)\rangle
         =\binom b3^{-1}\sum_{\text{two patterns}}\|G_{ABC}F\|^2 . \tag{5}
$$
Here monomials have squared norm the product of their exponent factorials. This is the [coefficient argument for overlapping sets](../disjoint-transfer/Transfers.md#3-lifting-and-taking-the-adjoint) specialized to two small products of minors. By the symmetry of $F$, both vanishings hold for every old relabelling. This proves the lemma. $\square$

## 3. Removing the third receiver

Suppose the two patterns vanish. Fix $A,B$ and set $H=D_{v,B}D_{u,A}F$. Choose any two distinct positions $j,k$ outside $A\cup B$. Put $C_0=C\setminus\{k\}$ in either description and write $M=D_{w,C_0}H$. Exchanging $j,k$ does not change $A,B,C_0$, so
$$
                         E_{wj}M=E_{wk}M=0.
$$
The degrees at $w,j,k$ are all $d$. The identity
$$
        \|E_{pq}L\|^2-\|E_{qp}L\|^2=(\deg_q-\deg_p)\|L\|^2
$$
follows by the Fischer adjoint and the commutator. It gives $E_{jw}M=0$, and hence $E_{jk}M=[E_{jw},E_{wk}]M=0$.

The $d$ steps in $D_{w,C_0}$ are strictly injective in this order. First use the $d-2$ common donors of current degree $d-2$, omitting this group if $d=2$. In (2) finish with $y$ of degree $d-1$ and $l$ of degree $d$. In (3) finish with $l,h$ of degree $d$ each. Neither $j$ nor $k$ is used in these steps. Commuting and cancelling therefore gives
$$
               0=E_{jk}H=D_{v,B}D_{u,A} E_{jk}F .                  \tag{6}
$$

At odd $b$, $d$ is odd and $d\ge3$ in our range. The first equality forces the swap of $j,k$ to act on $H$ by $(-1)^d$, since their equal degrees and the two shears give the determinant character. The swap fixes $H$ by symmetry, so $H=0$. In pattern (2) the $d+2$ slots of $A\cup B$ are symmetric and the two receivers omit different positions there. [Theorem 3 for different omissions](../distinct-omissions/Omissions.md#3-two-receivers-with-different-omissions) is injective on exactly this character since $d-1$ is even. Keeping the remaining three slots as coefficients gives $F=0$.

At even $b$, fix $j,k$ and any $d+2$ other old slots $L$. For every pair of $(d+1)$-subsets of $L$, (6) holds. Different subsets have pattern (2), and equal ones have pattern (3). In each case there are enough unused positions for the displayed $C_0$. The polynomial $E_{jk}F$ is symmetric of even degree $d$ at the slots of $L$. The common-kernel result in [the two-receiver proof, Sections 2 and 3](../two-receiver-lift/Two.md#3-one-unused-slot-for-even-a) implies that it is killed by every $E_{pq}$ with $p,q$ distinct in $L$. In that argument the conclusion about elementary shears comes before the specialization to a square determinant and holds in any letter dimension. Alternatively, restrict the $d+2$ slots to an arbitrary subspace of dimension $d+2$ and then vary the subspace. We have proved
$$
              E_{pq}E_{jk}F=0
          \quad\text{for all pairwise distinct }p,q,j,k .           \tag{7}
$$

## 4. The possible losses

For even $b$ write $r$ for the number of rows below $b$ and $s$ for the number above $b$. Apply [the disjoint root theorem](../disjoint-transfer/Matching.md#2-mixed-coordinates) with **two** pairs to (7). Indeed the slot weight becomes zero on twisting by $\det^{-d}$ and the slot type is the original type twisted by $\det^{-b}$. This twist fixes the permutation character since $b$ is even.

For clarity, the first bound gives $r,s\le2$. One sees it by choosing a nonzero $E_{jk}F$ if possible. Its other $a-2$ slots carry a determinant power by (7), so removing two variables gives the bound by interlacing. If all the roots kill $F$, only the rectangle occurs. In the nonrectangular case $a\ge7$ gives $a-4\ge r$. This is exactly condition (20) of that theorem when the number of pairs is two. Its support calculation leaves a single occupied position, whose positive and negative types each have at most one row. Thus $r=s=1$ and the shape is
$$
              (b+c,b^{a-2},b-c),\qquad 1\le c\le b-8 .             \tag{8}
$$

This argument locates the kernel of a particular map. For each shape in (8) we compare the **whole** source and target multiplicities separately, to avoid any requirement of independence from the image already constructed.

## 5. One excess and one deficit at gap three

**Proposition 3.** Let $b=a+3$ be even, $b\ge8$. At (8) the target multiplicity is at least the number of partitions of $c$ with no part one, which bounds the source from above.

**Proof.** The source bound is [the mixed model, equation (4)](../reserve/Reserve.md#1-models-for-the-two-multiplicities) with both partitions $(c)$. Each alphabet has dimension one, leaving at most one contribution for each profile with occupied degrees at least two. At $c=1$ this gives zero. For $c\ge2$ fix a partition of $c$ with multiplicities $m_h$ of parts $h\ge2$, write $l=\sum m_h$ and $m_0=b-l$. By [the first family of the profile bound](../reserve/Profiles.md) it suffices to find one copy of weight $(b,b,b,c)$ in
$$
              \bigotimes_{h\ge0} S^{m_h}(S^{h+3}\mathbb C^4),
                     \qquad m_1=0 .                              \tag{9}
$$
Indeed the negative alphabet has dimension one and the positive alphabet has dimension four. All profiles qualify together since $2\cdot4+2l-1\le7+c\le b$. The [restriction lemma](../reserve/Restriction.md) ensures that their contributions stay independent after imposing the incidence equations.

Call a degree-three factor a blank position. We combine smaller groups of positions by adding weights row by row, padding by zeros. Multiplication of highest vectors in the polynomial algebra $S(\bigoplus_{h\ge0} S^{h+3}\mathbb C^4)$ is nonzero, including when the groups use the same degrees. This justifies addition within (9).

Here are the elementary constituents used below. Each displayed multiplicity is one. The [weight calculation](blocks.py) uses $[s_\nu]h_m[h_q]=\sum_\sigma \operatorname{sgn}(\sigma)N(\nu+\delta-\sigma\delta)$, where $\delta=(n-1,\ldots,0)$ for $n$ letters and $N$ counts multisets of $m$ nonnegative $n$-tuples of sum $q$ with the requested total.

| $m$ | $q$ | Types in $S^m(S^q)$ used here |
| --- | --- | --- |
| 3 | 3 | $(4,4,1)$ |
| 4 | 3 | $(6,6)$, $(4,4,4)$, $(8,4)$ |
| 6 | 3 | $(6,6,6)$, $(8,8,2)$ |
| 4 | 5 | $(8,8,4)$ |

**Equal parts at least three.** For two parts $h,h$ with $h\ge3$, use $2h-2$ blanks as well. This group contributes the rectangle $((2h)^4)$. In fact $S^2(S^{h+3})$ contains $(2h,6)$ since the second row is even and $6\le h+3$. This is the symmetric square rule from Pieri with the swap sign of a two-row minor. Its complement in the rectangle is $(2h,2h,2h-6)$. The latter occurs in $S^{2h-2}(S^3)$ for $h=3,4$ by the table. Increasing $h$ by two adds $(4,4,4)$ on four blanks. Duality in four letters gives the desired rectangle.

**Parts equal to two.** Four such parts with four blanks give $(8^4)$ by the complementary pair $(8,8,4)$ and $(8,4)$ in the table. After grouping in fours, if two or three such parts are left, group two with four blanks to give $(6,6,6,4)$. Indeed $S^2(S^5)$ contains $(6,4)$, and the blanks supply $(6,6)$. In the skew diagram $(6,6,6,4)/(6,4)$ each column has two boxes. Put a one above a two in each column. The reading word is $11\,22\,1111\,2222$, a lattice word, and the rows are weakly increasing.

**Distinct remaining parts.** Remove the groups above, pairing equal parts at least three as far as possible. Write $h_1,\ldots,h_u$ for the remaining distinct parts, $C=\sum h_i$, and $B$ for the remaining position count. Each rectangle consumes as many positions as boxes contributed to row four. The one possible $(6,6,6,4)$ group consumes two more positions. Hence $B$ is even and $B-C\ge6$. In particular the required blank positions exist, since $B\ge u$.

First take weight $(B,B,B-3u)$ on $B-u$ blanks. For each pair among the $u$ indices take $(6,6)$ on four blanks and, if $u$ is odd, also take $(4,4,1)$ on three blanks. The remaining number of blanks is $R=B-3u-(u\bmod 2)$. It is even and at least four because $C\ge u(u+3)/2$ and $B-C\ge6$. Every even $R\ge4$ is a sum of fours and sixes. Use the corresponding cubic rectangles from the table, giving the claimed weight.

When $u=0$ this finishes the construction. Otherwise the skew shape
$$
                   (B,B,B,C)/(B,B,B-3u)
$$
has a row of length $3u$ at the right and a row of length $C$ at the left. They overlap in $v=\max(0,C+3u-B)$ columns. Fill with ones except for twos in the last $v$ boxes of the lower row. Since $v\le\min(C,3u)$ this is a Littlewood–Richardson filling of content $(C+3u-v,v)$. That partition dominates the decreasing rearrangement of $(h_i+3)_i$, because
$$
                  \max_i(h_i+3)\le C+3\le\min(C+3u,B)=C+3u-v .
$$
By Young's rule the remaining distinct symmetric powers supply this content. The filling gives the desired $(B,B,B,C)$, and restoring the groups proves (9). $\square$

## 6. The rectangle and small parameters

If $b$ is even, the source at $(b^a)$ has multiplicity one by the determinant model. For the target take the complement in the $b$ by $b$ rectangle. The weight $(a^b)$ becomes $(3^b)$ and the determinant twist by $b$ is trivial on permutations. Thus the required multiplicity is that of $(b,b,b)$ in $S^b(S^3)$ by matrix Cauchy. It is positive for every even $b\ge8$ by multiplication of the cubic rectangles in Section 5. This also covers $a=5$, where only the rectangle is relevant.

For $a=6$ we have $b=9$ and removing eight columns leaves $S^6(S^1)$, so only $\lambda=(14,8,8,8,8,8)$ has positive source, of multiplicity one. The [exact cycle-index calculation](endpoint.py) gives target multiplicity 20. A [separate calculation in the Schur basis](alternants.py) reproduces both multiplicities and the table in Section 5. For reproducibility, to count a weight $\gamma$ in $S^m(S^q)$ sum over cycle types $\alpha$ of $m$. With one row for each cycle, count matrices of nonnegative integers with each row of sum $q$ and weighted column sums $\gamma$, weighting row $i$ by its cycle length $\alpha_i$. Each count has factor $1/\prod_j j^{m_j(\alpha)}m_j(\alpha)!$ from the symmetric group average. This counts the monomial tensors fixed by the permutation. Apply the same signed Weyl sum as in Section 5. Parameters $a<5$ have no qualifying partitions with at most $a$ rows.

This completes (1). The construction gives a sufficient bound on the last row. Smaller last rows and the unrestricted ordinary conjecture remain open in this work.
