# Three interacting corrections in the ordinary Foulkes comparison

Research draft of 23 December 2026. Characteristic zero. This argument and its earlier inputs await independent review. The unrestricted conjecture remains open.

## 1. Statement

Let $b>a$, $\lambda=(A,B,\nu)\vdash ab$, $4\le L=\ell(\lambda)\le a$, $p=|\nu|$ and $q=\nu_1\ge3$. As before assume
$$
                               2B\le L(L-2q).                                 \tag{1}
$$
Use $S=[s_\lambda]h_a[h_b]$, $T=[s_\lambda]h_b[h_a]$ and $t_0=ab-p-2B$.

**Theorem 1.** If $\nu$ has at most two distinct part sizes and they differ by at most three, then $T\ge S$.

The extra case compared with [the two-correction result](../binary-incidence/Incidence.md#1-the-ordinary-comparison) is
$$
                   \nu=(q^v,(q-3)^{L-2-v}),\quad 1\le v\le L-3,\quad q\ge4.
$$
The number of parts of each size, $b-a$ and the number of missing rows $a-L$ are unrestricted subject to the displayed hypotheses. The [earlier example of a forced differential](../binary-interaction/Interaction.md) belongs to this case at $q=5$. There the sum of the individual lower bounds can exceed the actual difference.

Use the [list of internal pairs](../binary-pairs/Pairs.md#1-statement) from the earlier argument. At each $1\le v<L-2$ allow $\nu_{v+1}\le h<\nu_v$, put
$$
 \rho_h=(\nu_1-1,\ldots,\nu_v-1,h,\nu_{v+1},\ldots,\nu_{L-2})
$$
and retain $(v,h)$ when $|\rho_h|\ge 2(L-1)+f(\rho_h)$, where $f$ counts parts equal to one.

**Theorem 2.** Under (1), suppose this list consists of the three entries $(v,h),(v,h+1),(v,h+2)$. Then $T\ge S$.

Theorem 2 suffices for Theorem 1. A single internal drop of size three allows just three consecutive values of $h$ before the size test. Raising $h$ increases the size and cannot increase the number of ones. Therefore any retained values are consecutive. Lists with at most two such entries are treated by the earlier result. $\square$

We first take the outer cohomology of all three entries together, keeping its maps as the number of sites varies. Deleting an exterior variable is particularly restrictive. It determines a map at all exterior orders from its value at the smallest possible order. We use this to control the second differential without assuming its vanishing. We then impose the incidence condition.

## 2. Families of binary representations

For the remainder fix the three entries and set $d=h-v$, $d_z=d+z$ for $0\le z\le2$. Write $U_i=\operatorname{Sym}^i\mathbb C^2$. We work with families indexed by a site count $s\ge0$ and a degree $c\ge a$ at every site. For integers $K,M,w$ use
$$
 \mathcal L_K(M,w)_{s,c}
   = U_{Mc-p-2w-KJ}\otimes\bigwedge^J U_{c-K},\qquad J=s-M,                     \tag{2}
$$
taking zero outside $0\le J\le c-K+1$. The families used below have $1\le K\le4$ and labels
$$
          M=m+t,\qquad w=d_z+\sigma,\qquad m\ge L,
$$
where $(t,\sigma)$ is $(0,0)$, $(1,1)$, $(1,2)$, $(2,3)$, $(2,4)$ or $(2,5)$. Here $t$ will count previously restricted sites. In particular $P=p+2w\le Mq$ and $p+w\le Mq$. Indeed $p\le(L-2)q$, $d_z\le q-2$ and $q\ge4$. The first degree in (2) is nonnegative for every indicated $J$, since
$$
 Mc-P-KJ\ge (M-K)c-Mq+K(K-1)\ge0
$$
using $c\ge L$, $M\ge L$ and $L\ge2q+1$. These bounds apply also at $s>a$.

Realize (2) as alternating polynomials in $J$ binary arguments $Y_i$ of degree $c$ each, with another binary argument $X$ of degree $Mc-p-2w$, divisible by $\prod_i[X,Y_i]^K$. Brackets are two by two determinants. The family has two operations.

* At fixed $s$ a symmetric multilinear coefficient acts by multiplication at $X^M Y_1\cdots Y_J$, raising $c$ by one.
* At fixed $c$, contraction by $\alpha\in U_c^\vee$ applies $\alpha$ to the last exterior argument, lowering $s$ by one. We use the convention of contraction on an alternating tensor with no factorial. In formulas involving a cohomological sign, a map may commute with contractions up to a fixed sign in each degree.

These definitions agree with the operations before removing the brackets. Homomorphisms in the proof are binary equivariant and natural for both operations. There is no need for the two operations to commute with each other. Changing a sign convention for contractions merely rescales the component maps by signs depending on the exterior order.

For $J\ge1$ let $\partial_K$ divide by $[X,Y_1]^K$ and set $Y_1=X$. Put it equal to zero at $J=0$. It gives the exact sequence
$$
 0\longrightarrow\mathcal L_{K+1}(M,w)
 \longrightarrow\mathcal L_K(M,w)
 \xrightarrow{\partial_K}\mathcal L_{K+1}(M+1,w+K)\longrightarrow0 .           \tag{3}
$$
We use (3) for $K\le3$ with the labels specified below. To prove it, remove all $K$th bracket powers. Restricting the first free variable leaves an extra bracket in each remaining variable by alternation. The kernel requires one further bracket in every variable. For surjectivity take the exterior sequence of the evaluation map
$U_{c-K}\mathcal O\to\mathcal O(c-K)$ on the line, with kernel $U_{c-K-1}\mathcal O(-1)$, twisted by $Mc-p-2w-KJ$. The kernel has vanishing first cohomology by the degree bound for (2) or is zero. At the last nonzero exterior order the kernel is zero, and beyond it the target is also zero. Both operations respect the sequence, using the first free variable for restriction and the last for contraction. We will also write $\partial_K$ for the composition with the inclusion into $\mathcal L_K(M+1,w+K)$.

## 3. Restrictions on maps

**Lemma 3.** Consider maps of the families in Section 2 from $\mathcal L_K(M,w)$ to $\mathcal L_{K'}(M+\delta,w+e)$, possibly with constant finite multiplicity spaces. For the cases below $\delta\ge0$.

1. Such a map is determined by its component at $s=M+\delta$ for each $c$. It vanishes if $e<K\delta+\binom\delta2$. For $\delta=0$ it vanishes unless $e=0$.
2. At $\delta=1$, $e=K$ and $K'=K$ the map is $\partial_K$ tensored with a constant matrix, up to the chosen signs.
3. At $\delta=1$, $K=2$, $K'=3$ and $e=3$ the map vanishes.

**Proof.** Above the first possible target index, simultaneous contraction by all functionals detects every alternating tensor. This proves the first determination by induction. At that first index the target has no exterior argument and is irreducible apart from multiplicities. The largest source weight is
$$
 (M+\delta)c-p-2w-2K\delta-\delta(\delta-1).
$$
The target weight is $(M+\delta)c-p-2w-2e$. This proves the first vanishing and the additional assertion for $\delta=0$. At $\delta=1$, $e=K$, the required top weight occurs once per copy and is attained by $\partial_K$. Its matrix is independent of $c$ since multiplication by a nonzero coefficient is injective in the polynomial model and commutes with restriction. In particular one can take the product of all first coordinates. This proves part 2.

For part 3 put $D_0=Mc-p-2w$. At $J=1$ the map would be a matrix times the first transvectant on
$$
              U_{D_0-2}\otimes U_{c-2}\longrightarrow U_{D_0+c-6}
$$
after dividing by the square bracket, by Clebsch–Gordan. At $J=2$ write $Y,Z$ for the arguments and use subscripts $0,1$ for binary coordinates. Consider the input
$$
        [X,Y]^2[X,Z]^2[Y,Z]\,X_0^{D_0-4}Y_0^{c-3}Z_0^{c-3}.
$$
Contraction in $Z$ forces the output before that contraction to be given by the same matrix and by transvection in $X,Y$ after dividing by $[X,Y]^2$. At $X=Y=(1,0)$ the operator $\partial_{X_0}\partial_{Y_1}-\partial_{X_1}\partial_{Y_0}$ gives
$$
                 \big(2(c-2)-(D_0-2)\big) Z_1^2 Z_0^{c-2}.                    \tag{4}
$$
The scalar is nonzero since $D_0-2c+2\ge(M-2)c-Mq+2>0$. The target requires divisibility by $Z_1^3$ on this slice. As every multiplicity vector is available, the matrix must vanish. Part 1 finishes the proof. $\square$

## 4. The filtered outer cohomology

We use [the tableau draft, Sections 4–6](../binary-tableaux/Tableaux.md#4-reducing-the-obstruction-to-one-shear-degree), denoted by C, and [the two-correction draft, Section 2](../binary-pairs/Pairs.md#2-the-rank-in-the-lower-bound), denoted by P. Here are the precise inputs.

For $s\le a$ and each divisor index $i>0$, only binary highest weights $|w_0-t_0|\le T_i$ matter, with $T_i=(a-s+i)(b-s-i)$. The comparison functional $\Phi_i$ of P is nonnegative on genuine characters. For $a<s\le b$ take no divisor, $c=a$, and use the coefficient of $U_{t_0}$ after multiplying by $\operatorname{Sym}^{b-s}U_a$. By C (11) the required lower bound for $T-S$ is the sum of these functionals on
$$
                          \sum_{l<0}(-1)^{l+1}H^l(\mathcal R),                  \tag{5}
$$
where $\mathcal R$ is the quotient by the shear invariants, including incidence whenever required.

Just as in P, truncate the shear quotient through degree $v$. The shear degrees at least $L-2$ cannot contribute in negative total degrees at the required weights by C (12) under (1). The size test excludes all other internal pairs. Thus the inclusion of the truncation induces isomorphisms on the cohomology in (5). The truncation projects by a quasi-isomorphism onto the degree-$v$ shear row. We keep that whole row.

Before applying incidence, the outer complex of this row at $s,c$ has terms
$$
                \bigwedge^J U_c\otimes H^v_\nu(s-J,c)
                             \quad\text{in degree } v-J.                       \tag{6}
$$
Here $H^v_\nu$ denotes cohomology of the shears adding the two binary letters to the transverse ones, with type $\nu$ extracted. The differential multiplies a pure binary site into the symmetric sites with the Koszul signs. Work with this row for all $s\ge0$ and $c\ge a$. The reduction from (5) only needs the indicated $s\le b$.

Filter (6) by the three second binary offsets $d_z$, with the larger offsets forming subcomplexes. This is the filtration from C by binary type. The symmetric multilinear action raising $c$ and all contractions of exterior variables preserve this filtration. In the Koszul convention contraction anticommutes with the outer differential, since deleting two exterior factors in opposite orders gives opposite signs. Identifying exterior products with unnormalized alternating tensors, deletion in the last argument is this contraction up to a degree sign. Hence all differentials on successive pages are natural for both operations with the sign convention of Section 2.

By C, Lemmas 4 and 5, the first page after outer cohomology on each part is
$$
                  E_1(z,m)=\mathcal L_1(m,d_z)\otimes V_{z,m},
                       \qquad 0\le z\le2,\quad m\ge L .                        \tag{7}
$$
It lies at $s$ in degree $v-(s-m)$. The space $V_{z,m}$ is a fixed complement of the previous multiplicity space in the nested centered highest spaces for $\rho_{h+z}$. Its dimension is the increment from $m-1$ to $m$. The realization by cycles in C places it at $m$ symmetric sites with $s-m$ free exterior arguments. Deleting one such argument leaves the same complement and the same cycle conditions. Thus (7) gives the contraction operation of Section 2, as well as the coefficient action proved in C. These facts for the fixed shear row apply also at $s>b$, since the multiplicity and cycle descriptions there require only $c\ge a$ and the stated site and twist bounds. In particular the contraction test of Lemma 3 always has the required orders available.

A page differential raising $z$ by $l$ raises the total degree by one, so its target index is $m+1$. On the first page, Lemma 3 gives
$$
                       d_1=\partial_1\otimes A_{z,m}:
                  E_1(z,m)\longrightarrow E_1(z+1,m+1).                       \tag{8}
$$
Write $A_{\rm in}=A_{z-1,m-1}$ and $A_{\rm out}=A_{z,m}$ at a fixed entry, using zero maps at missing neighbors. By (3) the image into this entry is $\mathcal L_2(m,d_z)\otimes\operatorname{im} A_{\rm in}$. The kernel of the outgoing map contains all of $\mathcal L_2(m,d_z)\otimes V_{z,m}$. Modulo this latter space it is the once-restricted family with multiplicity $\ker A_{\rm out}$. Hence
$$
 0\longrightarrow \mathcal L_2(m,d_z)\otimes\operatorname{coker} A_{\rm in}
 \longrightarrow E_2(z,m)
 \longrightarrow \mathcal L_2(m+1,d_z+1)\otimes\ker A_{\rm out}
 \longrightarrow0 .                                                           \tag{9}
$$
No relation on the product of the matrices is needed, since successive restrictions of order one already give zero. This construction takes place before any incidence complex is applied.

## 5. The second differential

Only $E_2(0,m)\to E_2(2,m+1)$ remains. Denote the two middle objects in (9) by $S_*,T_*$ for this arrow, their subobjects by $S_0,T_0$ and their quotients by $S_1,T_1$. Omitting constant multiplicities, the diagram is
$$
 \begin{array}{ccccc}
 S_0=\mathcal L_2(m,d)&\longrightarrow&S_*&\longrightarrow&S_1=\mathcal L_2(m+1,d+1)\\
 &&\downarrow d_2\\
 T_0=\mathcal L_2(m+1,d+2)&\longrightarrow&T_*&\longrightarrow&T_1=\mathcal L_2(m+2,d+3).
 \end{array}
$$
The composite $S_0\to T_1$ has $\delta=2$, $e=3$ and would need $e\ge5$ by Lemma 3. Therefore $d_2$ respects the two short exact sequences. Both induced arrows
$$
                        f:S_0\to T_0,\qquad g:S_1\to T_1
$$
are restriction of order two tensored with constant matrices by Lemma 3. This need not make $d_2$ diagonal. The snake lemma leaves one more map
$$
                   \theta:\ker g\longrightarrow\operatorname{coker} f.         \tag{10}
$$

For a map $\partial_K$ tensored with a matrix, split the constant multiplicity spaces into kernel, image and complements. Its kernel is a direct sum of the original source family on the matrix kernel and the order-$K+1$ family at the same label on the complementary copies, by (3). Its cokernel has the original target on the matrix cokernel, and the once-restricted quotient of the target on the matrix image. Apply this to (10). The possible direct summands are
$$
 \begin{array}{c|l}
 \ker g & \mathcal L_2(m+1,d+1),\quad\mathcal L_3(m+1,d+1)\\
 \operatorname{coker} f & \mathcal L_2(m+1,d+2),\quad\mathcal L_3(m+2,d+4).
 \end{array}                                                                  \tag{11}
$$
The snake map inherits naturality from the diagram. Both arrows to the first target in (11) vanish because $\delta=0$, $e=1$. From the first source to the second target the arrow vanishes by (4). The remaining possible arrow is $\partial_3$ tensored with a constant matrix. Its kernel and cokernel therefore have filtrations by (2) using (3) once more.

The snake exact sequence now filters $\ker d_2$ by $\ker f$ and $\ker\theta$, and $\operatorname{coker}d_2$ by $\operatorname{coker}\theta$ and $\operatorname{coker}g$. The middle correction $E_2(1,m)$ is unchanged. There are no further page differentials. Consequently the outer cohomology of (6) has a filtration by families (2), with nonnegative constant multiplicities, as coefficient modules in $c$. At each $s$ there are finitely many nonzero entries.

For clarity, a use of the quotient in (3) increases $M$ by one and $w$ by $K$ while leaving the degree in (6) fixed. Record that $K$ in a set $D'$ of used orders. The only possibilities from (7)–(11) are
$$
                \varnothing,\quad \{1\},\quad\{2\},\quad
                      \{1,2\},\quad\{1,3\},\quad\{2,3\}.                        \tag{12}
$$
For example the order-three arrow of (11) has source with order one already used and target with order two already used. No third restriction is applied to a factor with two orders used. The possible sets in (12) are an upper bound on those needed. With $t=|D'|$ and $\sigma=\sum_{l\in D'}l$, a final factor belonging to an original entry $(z,m)$ occurs in degree
$$
             (v-t)-J,\qquad M=m+t,\quad w=d_z+\sigma,\quad J=s-M.              \tag{13}
$$
All multiplicity spaces and lists of factors in this argument are independent of $s,c$. This uses naturality for contraction to determine the matrices at all exterior orders, and coefficient multiplication to identify them at different twists. In particular instances where a family is zero at one order do not require new choices of multiplicity spaces.

## 6. Incidence after the outer calculation

Let $\mathcal H^l$ denote the outer cohomology of (6) in degree $l$ as a coefficient module. For $s\le a$ apply the incidence complex of [the repeated-root draft, Section 2](../binary-veronese/Veronese.md#2-the-two-complexes), with cohomology $H_i^j$ and Euler character $\chi_i$. Its spectral sequence taking outer cohomology first has second page $H_i^j(\mathcal H^l)$. In the required highest-weight interval it has just the columns $j=0,1$ by [the simultaneous incidence theorem](../binary-incidence/Incidence.md#2-a-vanishing-theorem-for-higher-orders-of-divisibility). Indeed each filtration factor (2) has $K\le4\le q+1$, $M\ge L$, $w\ge-(L-2)$ and the bounds of Section 2. The vanishing in degrees at least two passes through the finite filtrations by the long exact sequences. Thus this spectral sequence degenerates on that interval.

Consequently (5) on the interval equals
$$
           \sum_{l<0}(-1)^{l+1}\chi_i(\mathcal H^l)+H_i^1(\mathcal H^{-1}).     \tag{14}
$$
In fact the incidence degree one part of $\mathcal H^{-1}$ is counted in degree zero of the total complex and is absent from (5). Its sign in the Euler sum on the right is negative, explaining the addition. The functional $\Phi_i$ is nonnegative on the last term. We can use just the Euler sum as a lower bound and expand it on the filtration factors. When $s>a$ we directly use (5) without incidence. There is no claim of exactness of taking incidence sections on the filtration.

## 7. The comparison for each family

Fix one family in (13), including its multiplicity, and set $R=v+1-t$. By (12) one has $R\ge0$. The factor enters the Euler sum in (14) at $J\ge R$ with sign $(-1)^{J-R}$. For fixed $s=M+J\le a$ the common-root identity of [the repeated-root draft (6)](../binary-veronese/Veronese.md#2-the-two-complexes) applies to (2). Its hypotheses follow from the section model and nonnegative twists in [the incidence theorem](../binary-incidence/Incidence.md#2-a-vanishing-theorem-for-higher-orders-of-divisibility). The omitted index $i=0$ cancels. Thus the comparison of Euler characters restores the difference between the two orientations at degrees $c=a,b$. For $s>a$ the source has no term. This calculation can be done for each family because (13) is uniform as $s,c$ vary.

Write $G(c,u)$ for the Gaussian polynomial of a rectangle of sides $c,u$, with zero for negative sides. For $(n,c)=(b,a)$ or $(a,b)$ set $u'=n-M$. After restoring the symmetric binary factor $\operatorname{Sym}^{u'-J}U_c$, the largest weight of the term of order $J$ in (2) is
$$
                      ab-p-2w-2KJ-J(J-1).
$$
The long string in (2) has highest weight greater than $B-w$ whenever the term occurs. To check it, $p+w\le Mq$ gives
$$
 Mc-p-2w-KJ-(B-w)
 \ \ge\ (M-K)c-Mq-B
 \ \ge\ L(L-K-q)-B .
$$
The last expression is at least $L(L/2-K)$ by (1), strictly positive because $K\le4$ and $L\ge2q+1\ge9$. Taking the highest-weight difference therefore cancels the long string with no further endpoint in range.

The contribution of this copy is the coefficient at $x^{B-w}$ in the target minus the source of
$$
 \sum_{J=R}^{\min(u',c-K+1)}
       (-1)^{J-R} x^{KJ+\binom J2} G(c-K+1-J,J)G(c,u'-J).                      \tag{15}
$$
A negative exponent gives zero. For $R\ge1$ this is the difference $F_{R,K}(b-M,a)-F_{R,K}(a-M,b)$ of [the marked-part theorem, Corollary 3](../binary-jets/Jets.md#5-the-alternating-sums-in-the-ordinary-comparison). It is coefficientwise nonnegative since $M\ge K-1$.

For $R=0$ multiply the series for multisets from $0,\ldots,c$ by the signed subset series from $K,\ldots,c$. With a separate variable recording size this gives
$$
     \prod_{j=0}^{c}(1-yx^j)^{-1}\prod_{j=K}^c(1-yx^j)
                      =\prod_{j=0}^{K-1}(1-yx^j)^{-1}.
$$
Hence (15) is $G(K-1,u')$. Increasing the height from $a-M$ to $b-M$ gives a nonnegative difference, also when the smaller rectangle is absent. This completes the proof of Theorem 2. $\square$

## 8. Checks and scope

The [rank calculation](bounds.py) evaluates a lower bound without having to determine the actual matrices in (8)–(11). It minimizes over the ranks permitted by the sizes of the corresponding spaces. In the earlier family $\nu=(5,2^{L-3})$, $a=L+u$, $b=a+1$, the calculations for $L=12,13,14$ give the same four rows.

| $u$ | $B$ | Separate expressions | Minimum allowing the maps | Actual $T-S$ |
| ---: | ---: | ---: | ---: | ---: |
| 3 | 5 | 3 | 1 | 1 |
| 3 | 6 | 9 | 4 | 8 |
| 4 | 5 | 1 | 0 | 0 |
| 4 | 6 | 5 | 2 | 2 |

In particular the lower bound permits the equality case that forced a nonzero map. See [the output](bounds.txt). The minimum is a lower bound because the allowed rank choices include the actual ranks. A numerical minimum does not establish which choices can occur.

This proof uses the small number of possible restricted sites in (12). Four or more corrections could entail further maps between kernels and cokernels. The nonnegativity argument in (15) also needs $R\ge0$. Multiple different shear degrees and the range beyond (1) remain unresolved here.
