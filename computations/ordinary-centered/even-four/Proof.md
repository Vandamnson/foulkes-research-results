# One four followed by twos

Research draft, 28 December 2026. Work over $\mathbb C$, with the same Schur multiplicities in characteristic zero. Independent review is pending.

## 1. Ordinary comparison

**Theorem.** Let $1\le a\le b$, $w\ge1$ and $\lambda=(A,B,4,2^w)$ be a partition of $ab$. Then
$$
                  [s_\lambda]h_a[h_b]\ \le\ [s_\lambda]h_b[h_a].
$$
There is no extra condition on the height, the gap or the two leading parts. Together with the earlier [two-fours](../rank-compensation/Proof.md), [trailing-one](../single-four/Proof.md) and [threes-and-twos](../four-twos/Proof.md) drafts this leaves the tails $(4,3^v)$, $v\ge0$, in the investigation of third part four. The unrestricted conjecture remains open in this work.

Use the notation
$$
 \nu=(4,2^w),\quad m=w+1,\quad L=m+2,\quad M=m+3,\quad p=|\nu|=2M-4.
$$
As usual $U_j=\operatorname{Sym}^j\mathbb C^2$, $[j+1]=U_j$, $G(n,d)=\operatorname{Sym}^d U_n$, $E_i^n=G(i,n-i)=\bigwedge^i U_{n-1}$ with negative powers zero. Use $c_j$ for multiplicity at $U_j$ and $\succeq$ for comparison of all binary multiplicities. A character is genuine if it dominates zero.

Write
$$
  K_{n,c}=\sum_{A+B=nc-p,\ A\ge B\ge4}
                       [s_{(A,B,\nu)}]h_n[h_c]\,U_{A-B} .
$$
Use $n$ symmetric sites with $c$ letters per site, two binary letters and $m$ transverse letters. Take the shear complex for adding binary letters to transverse ones in type $\nu$. Then $K$ is the shear kernel since the remaining highest equations are just those for the two alphabets separately. Write $P_{s,c}$ for its image at $s$ sites when one discards monomials having a pure binary site. We use the [full and occupied complexes on products of lines](../four-splitting/Proof.md#2-geometry-and-the-section-range), including the symmetric group invariants and cohomological signs. Write $\mathcal E_{s,c}$ for the Euler characteristic of the occupied complex.

Our main comparison uses $\mathcal E$ at two successive site counts together. Each has an extra term at the second binary degree. The two terms have opposite signs. We show that retaining them together gives a binary comparison at every odd gap. For even gaps it is convenient to work directly with $P$.

## 2. The Euler comparison

For $c\ge3$ the [single-four calculation, Lemma 2](../single-four/Proof.md#3-the-positive-shear-terms) gives exactly one positive cohomology row in the full complex, at height one. It is $U_{nc-2M+2}$ starting at $n=M$. Both pure-site multiplication and the symmetric multilinear action are binary multiplication on this row. Taking Euler characteristics and separating the pure sites gives
$$
 K_{n,c}=\mathbf1_{n\ge M} U_{nc-2M+2}
          +\sum_{s=L}^{p} G(c,n-s)\mathcal E_{s,c}.                            \tag{1}
$$
Indeed one can resolve the occupied quotient by the Koszul complex on pure generators $U_c$ and invert its exterior series. Below $L$ the kernel vanishes by Pieri and the positive row has not begun. Above $p$ every occupied term is zero.

We prove the following description in Sections 3–5. For $c\ge3$,
$$
\begin{aligned}
 \mathcal E_{L,c}&= E_2^{L-1}G(L,c-4),\\
 \mathcal E_{M,c}&=[3]\big([M-1]G(M,c-3)-G(M,c-2)\big)
                   +\sum_{g=4}^{M}F_{M,g}G(M,c-g),\\
 \mathcal E_{s,c}&=\mathbf1_{s=M+1}[3]G(s,c-2)
                   +\sum_{g=3}^s F_{s,g}G(s,c-g) \qquad(s>M).
\end{aligned}                                                                \tag{2}
$$
All $F_{s,g}$ are genuine. The coefficient of $G(s,c-s+1)$ at $s\ge M$, with $j=2w+2-s$, is
$$
 F_{s,s-1}=
 \begin{cases}
      U_4+1 & j=1,\\
      U_6+U_4+U_2 & j=0,\\
      U_2 & j=-1,\\
      0 & \text{otherwise}.
 \end{cases}                                                                 \tag{3}
$$

At $s=L$, $\mathcal E_{L,c}=K_{L,c}=P_{L,c}$ by the outer Koszul resolution, since all earlier sites give zero cohomology. The first line follows from [the first-site identity (2)](../single-four/Proof.md#5-two-first-site-identities) at $r=1$. We give the two other lines in detail because the previous computation of the low twists assumed an odd part in the tail.

## 3. The two rows at binary degree two

At $c=2$ the full hypercohomology on $n$ sites has
$$
 \begin{array}{ll}
   \text{degree zero} &G(2,n-M-2),\\
   \text{degree one}  &\mathbf1_{n\ge M}G(2,n-M+1).
 \end{array}                                                                 \tag{4}
$$
As modules in the number of sites over $\operatorname{Sym} U_2$, these are the free module starting at $M+2$ and the positive-degree ideal with its grading increased by $M-1$.

To see this, use the two line cohomology rows in [the twist-two calculation](../four-splitting/Proof.md#4-twist-two). Row zero computes the shear cohomology for $\nu$ at $n$ sites. Row one computes it for $\nu^-=(2^w)$ at $n-1$ sites, with an extra site contributing $H^1(\mathcal O(-2))$ and the horizontal four-strip. In each row the irreducible diagrams have even parts with multiplicity one. For shear degree zero subtract four from the first two parts in the first row, and two in the second. This gives $G(2,n-M-2)$ and $G(2,n-M+1)$ before taking the differential.

Any positive shuffle fixing the first binary letter would require an odd second part in that row. If the first letter is displaced, row zero requires a rectangle of twos and row one requires the empty rectangle. By the shuffle rule, deleting the initial transverse letter and a part two from a rectangle in row zero gives a rectangle in row one and lowers the shear degree by two. Conversely a rectangle in row one gives the longer shuffle by reinserting these. Include the empty case in row one, and also its **degree-zero** shear class at $n=M-1$ with both binary parts two.

The differential on each pair is an isomorphism by the [two-chart calculation](../four-splitting/Proof.md#4-twist-two). In that verification the coefficient of the squared first transverse letter on the extra site in the longer squared determinant is the shorter squared determinant. The paired wedge adds the two replacements of that first transverse letter. The argument also applies to a shorter representative with no wedge, including the empty determinant. This removes the initial scalar from the shorter kernel and gives (4). The pure-site action on each surviving row is ordinary multiplication by the pure generators. Indeed on the full kernel before the row cancellation, multiplication out of its first scalar is injective by the domain property of the symmetric algebra on the symmetric square and is surjective by characters. The identifications of the surviving subspaces respect that multiplication.

At $n=M$ the degree-one term of (4) is $U_2$. Multiplication by the binary highest symmetric multilinear takes its highest line nontrivially to the corresponding class at $c=3$. The [lifting proof across the divisor](../single-four/Proof.md#lifting-the-highest-classes) applies here at shear degree one. In that proof the restriction of the degree-three highest cocycle to the union of the divisors $X_i=0$ has a primitive on each component divisible by $\prod_{j\ne i} X_j$, and these extend by zero to the other components. Thus the cocycle lifts through multiplication by $\prod X_i$. The proof uses only the degree-three representative and the source row just identified, so the additional degree-zero modules in (4) cause no change. This gives the top multiplication action in all degrees at $n=M$.

### Removing pure sites

The outer Koszul resolution on $U_2$ computes the occupied hypercohomology also at this twist, by [the argument of Lemma 4](../four-splitting/Proof.md#4-twist-two). From (4), the kernel row leaves a single scalar at $s=M+2$ in exterior index zero. At $s=M+J$ the second row leaves $\bigwedge^{J+1}U_2$ at exterior index $J$, $0\le J\le2$, by the resolution of the positive-degree ideal. At $J=2$ the scalar in total degree $-1$ has to map isomorphically to the kernel-row scalar. Indeed it cannot survive by nonnegativity of the occupied complex and there is no other possible differential. Thus the occupied hypercohomology at $c=2$ is precisely
$$
               U_2\ \text{in degree one at }M,\qquad
               U_2\ \text{in degree zero at }M+1 .                            \tag{5}
$$

For $c\ge3$ the positive full row has exterior homology at $s=M+J$ only at exterior index $J$, with value
$$
                      G(J,c-J)\,U_{M(c-2)+2-J}                               \tag{6}
$$
when $0\le J\le c$ and zero otherwise. This is the [line evaluation calculation](../single-four/Proof.md#the-occupied-calculation). Both the initial and final line twists are nonnegative when the term occurs. Multiplication in binary degree on (6) is by restriction of the coefficients to forms $x^M W$ with $x$ linear and $W$ of degree $J$.

The kernel row is supported in nonpositive total degrees with degree-zero image $P_{s,c}$ in the occupied complex. The quotient by that row, using canonical truncation, has (6) in total degree $1-J$. Hence at $s=M$ there is $P_{M,c}$ in degree zero and (6) in degree one. At $s=M+1$ there is a degree-zero extension with submodule $P_{M+1,c}$ and quotient (6). At larger $s$ there is only $P_{s,c}$ in degree zero. The calculation at $s=M$ is compatible with the multiplication out of degree two above since the positive full row there has no contribution from fewer sites.

## 4. The numerator in binary degree

Fix $s\ge M$. Let $R_s=\operatorname{Sym} U_s$ act in binary degree by symmetric multilinear coefficients. For a module with characters $A_c$ at $c\ge2$, use zero in earlier degrees and call
$$
 \left(\sum_{j=0}^{s+1}(-1)^j E_j^{s+1}T^j\right)\sum_c A_c T^c
$$
its numerator. A coefficient at $T^g$ then multiplies $G(s,c-g)$.

At twist one the occupied hypercohomology vanishes since $s\ge5$ and $\nu'=(m,m,1,1)$, by [the low-twist argument](../single-four/Proof.md#low-twists-and-the-inner-koszul-complex) at $v=0$. At twist zero it vanishes termwise since first line cohomology would require transverse degree at least two at every site and $2s>p$. At negative twists all rows are at height at least $s$.

The Koszul complex of the binary coefficients on the product of lines is acyclic by base-point freeness. At internal degree $g$, after taking hypercohomology first, column $-j$ uses twist $g-j$, $0\le j\le s+1$. At heights zero and one we obtain the Tor of the two occupied cohomology modules with the residue field. Rows at height at least $s$ can reach the zero row only in column zero, from column $-(s+1)$, requiring $g\le s$ by the vanishing at twist zero. See [the inner Koszul calculation](../four-splitting/Proof.md#5-the-koszul-calculation-in-binary-degree).

At $s>M$ there is just the height-zero module at $c\ge2$. All its positive Tor groups vanish, so it is free with generators in degrees at most $s$. By (5) this proves the last line of (2).

At $s=M$ the height-one module $B$ is $U_{M(c-2)+2}$ for $c\ge2$ with binary multiplication. The row of height zero starts at three. For $j\ge2$ no differential from a row at height at least $s$ can hit column $-j$ of height one. Therefore $d_2$ from $\operatorname{Tor}_j B$ to $\operatorname{Tor}_{j-2}$ of the zero row is injective and for $j>2$ is an isomorphism. The other generators of the zero row again have degrees at most $s$. Thus the Euler numerator is a genuine sum of generators in degrees three through $s$ plus
$$
                -\operatorname{Tor}_0 B+\operatorname{Tor}_1 B
                      =-[3]T^2+[2][M]T^3.                                   \tag{7}
$$
Indeed $\mathcal E$ subtracts the whole numerator of $B$, cancelling the terms with $j\ge2$. The [line resolution](../two-sites/Proof.md#the-modules-for-both-expressions) at $l=3$ gives (7). It also puts $\operatorname{Tor}_2 B$ in degree four. In particular the zero row at $M$ is generated by degree $M$ at the latest.

### The third binary degree

We claim
$$
                              K_{M,3}=U_w .                                   \tag{8}
$$
Here $A+B=w+8=M+4$ and $B\ge4$. By Cauchy's formula with a site space $W$ of dimension $M$, the required multiplicity is the invariant part under coordinate permutations of weight $(3^M)$ in $\mathbf S_{(A,B,4,2^w)}W$. Remove two determinant columns, preserving permutation signs. We need weight $(1^M)$ in the rational type
$$
                     (A-2,B-2,2,0^w,-2).
$$
Let $\alpha=(A-2,B-2,2)$. This type occurs once in
$\mathbf S_\alpha W\otimes\operatorname{Sym}^2 W^*$ by the dual Pieri rule. Every other summand occurs in a product $\mathbf S_{\alpha'} W\otimes\operatorname{Sym}^d W^*$ with $\alpha'\subseteq\alpha$ and $d<2$. Indeed in the interlacing rule keep the polynomial part and move just its last zero to the negative entry.

In a weight of the dual factor using $l$ distinct slots, the other $M-l$ slots must all have polynomial weight one and their permutations must fix the polynomial vector. This requires a row of length $M-l$ in the polynomial partition, by Schur–Weyl duality on these slots and restriction to their subspace. But $\alpha_1=A-2\le M-2$. Hence only two distinct dual slots are possible and $B=4$ is necessary. This also excludes all other summands of the dual Pieri product.

Now $\alpha=(M-2,2,2)$. With two distinct slots marked, the remaining polynomial factor on the marked pair has type $(2,2)$ by Pieri with the row $M-2$. Indeed removing a horizontal strip of size $M-2$ removes one box from every column. Its weight $(2,2)$ is one-dimensional, fixed by the transposition. The dual weight on this pair is fixed too. Averaging over all pairs gives exactly one invariant. Its binary order is $A-B=w$, proving (8).

Since $K_{L,3}=0$, (1) gives $\mathcal E_{M,3}=U_w-U_{M+2}$. Together with $\mathcal E_{M,2}=-U_2$ this gives the degree-three numerator coefficient
$$
                   U_w-U_{M+2}+U_M U_2=[3][M-1] .
$$
This proves the middle line of (2).

## 5. The penultimate coefficient

Continue the occupied Euler identity as in [the three-twist calculation](../neighboring-tails/Proof.md#4-three-twists-and-the-shift-identity). Its formula (10) is linear and applies to the virtual coefficients in (2) because it uses only agreement for all large $c$. For $\mu=\nu'=(m,m,1,1)$ let $Y_t$ denote the site coefficient at $u^s$ there. With shifts at most $s$ we have
$$
                             F_{s,s-1}=Y_1-U_sY_0 .
$$
Here $s\ge5$, so (7) has no term at $s-1$.

Apply the [two-pole calculation](../four-twos/Proof.md#the-two-moving-poles) with $r=1$, using the following change for the constant term. The first two exponents still agree and $m\ge2$ equals or exceeds the total remaining degree. The pure singleton terms give
$$
           (1+z_0)U_3^2-E_2^4-z_0 G(3,2)=G(3,2)+z_0 E_2^4 .
$$
A pair consumes the two remaining letters. Its factor is $U_4+z_0^{-1}U_2$. The remaining singleton coefficient is one because its degree is zero, replacing the positive-degree expression $(1+z_0)H_{r-1}$ used in the earlier calculation. These are exactly the constant and linear extractions in [the elimination formula (7)](../hook-generators/Proof.md#3-eliminating-the-first-two-transverse-variables) after division by $1+z_0$. Here $z_0=u^{-1}$.

If $w=1$ the [boundary term at infinity](../four-twos/Proof.md#the-boundary-with-one-two) vanishes. Indeed reaching $s=M=m+3$ would require two powers of the pair $x_2x_3$ at $t=0$ or three at $t=1$, before counting the last Vandermonde. With $r=1$ the required total degree in the last two letters is only two, also needing the pair $x_2x_4$ to reach the bound. Thus the answer at all $w\ge1$ is
$$
               [z_0^{2m-s}]\big(G(3,2)+z_0 E_2^4+U_4+z_0^{-1}U_2\big),
$$
which is (3).

## 6. Finishing the comparison

We may assume $b>a\ge L$ by equality and Pieri. Write
$$
 D_h(s)=G(a,b-s)G(s,a-s+h)-G(b,a-s)G(s,b-s+h).
$$
For $s\le a$ a term at shift $g$ in (2) thus gives $D_{s-g}(s)$ times its coefficient on comparing the two orientations in (1). The sign is zero at twist $h=0$ and genuine at $s\ge5$, $2\le h\le s-2$ by the [positive](../odd-exterior/Proof.md#1-the-comparison) and [adjacent](../adjacent-twists/Proof.md#1-the-result) twist comparisons.

### The first two orders and the even gaps

For $a=L$ the source is the first line of (2). Products of its occupied lifts in the target with the pure generators give the desired inequality. Indeed $D_{L-4}(L)$ is genuine by multiplication onto $G(L,b-4)$, using $L\ge4$. This includes $w=1$.

Take $a\ge M$. Put $Y_{n,c}=\sum_{s=L}^pG(c,n-s)P_{s,c}$. The [one-row criterion](../hook-classification/Proof.md#2-the-criterion-at-every-gap) gives
$$
                       K_{b,a}-K_{a,b}\succeq Y_{b,a}-Y_{a,b}.                \tag{9}
$$
For clarity, its inputs here are the single row of Section 2 with $\beta=2-2M$ and starting count $M$. The usual size assumption $4\le L-1$ is unnecessary at $w=1$ here. In both orientations $c\ge M\ge5$, the row calculation and its action were verified directly, and $(M-1)c+\beta\ge0$. Consequently the exterior homology and convolution of [the one-row formula (12)](../third-width-transfer/Proof.md#5-the-exact-formula) apply unchanged. Equivalently the difference between the two sides of (9) is the sum of the terms in [formula (6) of the criterion](../hook-classification/Proof.md#2-the-criterion-at-every-gap) with $r=2$ and bracket lengths at least $(M-1)a+\beta+1>3$.

At $a=M$ only $L,M$ occur in the source of (9). For $M$ use generation by degree $M$ from Section 4. For $L$ the twist $L-4=w-1$ is covered by the preceding signs except when $w=2$, $L=5$. At that site count $a=6$. The adjacent pair will be handled below using (1), and the pair $(6,9)$ is checked directly for both $w=1,2$ in [ordinary.py](ordinary.py). For other gaps at $w=2$ use the [five-site sign](../binary-kernel/Proof.md#4-the-small-site-count).

For even $b-a$ and arbitrary $a\ge M$, apply [the exterior transfer (5)](../even-gap-transfer/Proof.md#3-one-map-at-all-twists) in (9). Here is the generation check. At $s=L$ the first line of (2) gives the comparison by the same transfer for a shifted free module. At $s=M$ the zero row is generated by degree $M$, and for $s>M+1$ the zero row is free with shifts at most $s$. In both cases the zero row equals $P$ in degrees at least three.

For $s=M+1$ truncate the exact sequence of Section 3 to degrees at least three. Its middle module is generated by degree $s$ since it is the truncation of a free module with this property. The quotient is the truncation of the module of (6) starting at degree two with $J=1$. Before this truncation its first Tor is supported through degree four by [the line formula (10)](../end-twos/Proof.md#4-the-term-at-m1) with $v=2$ and $w=M-4$. The same is true after truncating, since the removed degree-two space has second Tor in degree four. Thus $P$ in degrees at least three is generated by degree $s$ by the exact sequence of Tor. In all cases the module condition for the exterior transfer holds at $s\le a$. At $s>a$ only the target occurs. This proves the even-gap case.

### Odd gaps

First take $a\ge M+1$. In (1) the two terms $U_{ab-2M+2}$ cancel. Take the shifts two and three displayed at $M$ together with the shift two at $M+1$. Their entire contribution is
$$
             [3]\big([M-1]D_{M-3}(M)-D_{M-2}(M)+D_{M-1}(M+1)\big).
$$
This is genuine by the [binary comparison](Neighbor.md#1-a-binary-inequality) at $n=M$, $x=a-M-1$, $y=b-M-1$. Every remaining shift at $s\le a$ is accounted for except possibly twist one. For $s>a$ the Euler terms in (2) are genuine and occur only in the target.

For a nonadjacent odd gap at twist one use the [first positive twist](../occupied-splitting/Proof.md#5-the-first-positive-twist) at $s\ge6$, and the five-site sign and direct test above at $s=5$. This leaves $b=a+1$. The [adjacent comparison](../adjacent-twists/Proof.md#1-the-result) gives a genuine product with each of the coefficients in (3) having $c_2\ge c_0$. Indeed any scalar loss is covered at two and $(U_2-1)U_e$ is genuine for $e\ge1$. The only remaining multiplier is $U_4+1$ at $s=2w+1$, $w\ge2$. This includes $w=2$, $s=L$ by the first line of (2). At $a-s=2$ the three possible exceptions $s=5,7,9$ after multiplication are checked in [ordinary.py](ordinary.py).

At $a-s=1$ the contribution is
$$
         (U_4+1)(U_2-1)G(4,2w)=(U_6+2U_2-1)G(4,2w).
$$
The only possible loss is at zero, of size at most one by $c_6(G(4,2w))=c_0(G(4,2w))-1$ from [the even quartic calculation](../four-twos/hooks.py) and its [residue proof](../four-twos/Proof.md#the-sign). At $s+1=a$ formula (3) gives $U_6+U_4+U_2$. Here $D_1(s+1)=\bigwedge^2 U_{s+1}$ contains $U_2$ since $s+1$ is even. This supplies the scalar.

The [direct extraction](ordinary.py) includes the deferred $w=2$, $(a,b)=(6,7)$, proving the full comparison at this pair. This finishes the proof. $\square$

The [cycle check](cycles.py) uses [cycle traces](../common-roots/full.py) to verify the two small pairs again and to check (8) independently through four twos. The [ordinary checks](ordinary.py) use [Weyl extraction](../root-contraction/involution.py) before applying the Euler identities. They test (2), (3), (8), the signs of the remaining generator characters and the comparisons at gaps one through four for $1\le w\le6$ over the site ranges in [the output](ordinary.txt). Only the exceptional pairs and the indicated twist-one products are needed from this finite extraction.
