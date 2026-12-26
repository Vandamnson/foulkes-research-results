# Three columns above the lower odd width

Research draft of 25 December 2026, developed with OpenAI Codex. The proposed proof and the project results it uses await independent mathematical review and formal verification. Work over $\mathbb C$.

## 1. Statement

For fixed $r\ge2$ take $b>a$, $g=b-a$, $d=r+g\ge5$ and
$$
                            c=b+r-2=a+d-2\quad\text{odd}.
$$
For $\lambda\vdash ab$ of length at most $a$, pad to $a$ rows. Set
$$
 \begin{aligned}
 E&=\sum_{i\le a-r}(c-\lambda_i)_+,
 &H&=\sum_{i\le a-r}(\lambda_i-c-3)_+,\\
 S&=[s_\lambda]h_a[h_b],
 &T&=[s_\lambda]h_b[h_a].
 \end{aligned}
$$

**Theorem 1.** There are $\eta_r>0$ and $a_r$ such that for all the indicated gaps and every $a\ge a_r$,
$$
                          E+H\le\eta_r a\quad\Longrightarrow\quad S\le T .
                                                                    \tag{1}
$$
The allowance and onset are nonexplicit. Longer partitions have $S=0$.

The [preceding odd-width argument](../odd-bottom/Proof.md) treats two columns or a total of at least $(1-\epsilon)a$ in the last $r$ rows with sufficiently small combined error. A third column allows a linear number of commuting triple sites. One must impose the equations on their powers without spending a linear number of the available singles. A second issue occurs when the third row of the transposed excess is almost entirely used up by triples. In that case we use a triple coordinate to impose the remaining row additions, keeping exactly the required third weight.

The [even-width result](../bottom-weights/Proof.md) only needs the condition on $E$. The unrestricted odd-width case and the full ordinary conjecture remain open in this work.

## 2. The two possible ranks

Suppose (1) fails along a sequence with $a\to\infty$ and $E+H=o(a)$. Such a sequence exists if the uniform constants fail, by taking allowances $1/j$ and onsets $j$. Use the [reductions at odd width](../odd-bottom/Proof.md#2-reduction) for the large gaps and last rows. Write $\delta$ for the last $r$ rows, $\Delta=|\delta|$, and $\alpha,\beta$ for the positive excesses and deficits relative to $c$ in the first $a-r$ rows, in decreasing order. Put $J=|\alpha|$ and $\tau=\alpha'$. We have
$$
       b\sim a,\qquad d=O(\log a),\qquad
       J+\Delta=2a+r(d-2)+E,\qquad H=\sum_{i\ge4}\tau_i .
$$
Pass to fixed $d$ or $d\to\infty$. By the [preceding result](../odd-bottom/Proof.md#1-statement) and [disjoint transfer](../disjoint-transfer/Surplus.md) we may assume
$$
             \Delta\le(1-\kappa)a,\qquad \delta_r<13g
$$
for some $\kappa>0$. We can also require $\tau_1\le(1-\kappa)a$, decreasing $\kappa$ if needed. Indeed the deficit through row $a-r$ at $c+1$ is $E+a-r-\tau_1$ and the [higher-width bound](../rotation-sites/Proof.md#1-a-one-sided-bound-for-every-gap) applies if this is $o(a)$. In particular $\delta_1<c$ eventually.

Use the [transposed model](../linear-sites/Proof.md#2-the-transposed-model) with the [degree at this width](../odd-bottom/Proof.md#2-reduction). The site generators in dimension $t=r,d$ are
$$
  [f\,;\,y]\ \in\
  \operatorname{Sym}^{t-2+i-j}F_t\otimes\operatorname{Sym}^j W
        \otimes\bigwedge^i Y,\qquad F_t=\mathbb C^t,\quad
        \text{parity }i+1\bmod2 ,                                   \tag{2}
$$
using nonnegative degrees. Take $a,b$ sites respectively in the free supercommutative algebra. The row and deficit alphabets $Y,W$ have dimensions $\ell(\tau),\ell(\beta)$ and required highest types $\tau,\beta$. The equations are the even replacements $A$ of deficit by core letters, and the odd contractions $B,C$ of core and deficit letters respectively against row letters. Tensor with $\mathbb S_\delta F_t$ and take core special linear invariants. The dimensions are $S,T$. Call $j=0$ pure. The core dimensions of the pure spaces at $i=0,1,2,3$ are
$$
 A_t=\binom{2t-3}{t-1},\quad D_t=\binom{2t-2}{t-1},\quad
 B_t=\binom{2t-1}t,\quad C_t=\binom{2t}{t+1}.
$$

Look at monomials of the required weights in the source. At most $E+H$ sites use a deficit letter or a row letter later than the third, and their total row degree is at most $3(E+H)+H$. Among the others, the empty sites and pairs are exterior, so there are at most $A_r+3B_r$ of them. The remainder consists of singles and triples on the first three letters. Each such triple uses all three letters once. Thus if $m$ is their number,
$$
           2m=J-a+O_r(1+E+H),\qquad
           \kappa a-o(a)\le 2m\le a+o(a).                          \tag{3}
$$
In particular there are three letters. The numbers of pure singles on them are $\tau_i-m+o(a)$ for $1\le i\le3$. The last two of those numbers sum to $a-\tau_1+o(a)\ge\kappa a-o(a)$.

Pass to limits of the three numbers $(\tau_i-m)/a$, which by (3) are independent of the choices of monomial up to $o(1)$. Let $k=2$ or $3$ be the number of positive limits. Put
$$
 U=\langle y_1,\ldots,y_k\rangle,\qquad V=\langle y_i:i\ge4\rangle,\qquad
 \sigma=(\tau_4,\ldots),\qquad
 L=\begin{cases}\tau_3-m& k=2,\\ 0& k=3 .\end{cases}
$$
When $k=2$, $y_3$ is a separate letter, and $0\le L=o(a)$ on every contributing monomial. Write $D$ for the additions replacing later rows by earlier blocks, including $V\to y_3$ and $y_3\to U$ at $k=2$. Highest types within $U,V$ and these additions impose the full highest condition.

## 3. The source cost and the bottom rows

Set aside all pure empty sites, pure singles on $U$ and pure triples on $123=y_1\wedge y_2\wedge y_3$. Call the remaining generators residual. Give a site defect $i-1$. At $p$ empty sites, $m$ indicated triples and $n$ residual sites, use the free space of residual products with
$$
 \begin{gathered}
       \text{defect }J-a+p-2m,\qquad
       \text{highest types }\sigma,\beta\text{ on }V,W,\qquad
       y_3\text{ weight }L\text{ if }k=2.
 \end{gathered}
$$
Omit the auxiliary, core conditions and other equations. Maximize the dimension $N$ over counts occurring in the source weight space, $0\le p\le A_r$. Fix a maximizing choice. Even in this enlarged space the count and total core and alphabet degrees are bounded by
$$
                      M=O_r(1+E+H+L)=o(a).                          \tag{4}
$$
Indeed outside the sites using $V,W$ only the bounded exterior pairs and at most $L$ third singles remain. The first $k$ row degrees in total are fixed by defect and the other degrees.

The source satisfies
$$
               S\le C\,N a^{k(D_r-1)+C_r-1+2+r(r-1)/2}.            \tag{5}
$$
There are $O_r(a^2)$ choices of counts, boundedly many exterior empty choices and $O_r(a^{C_r-1})$ triple monomials per count. Take a weight basis on $U$ of the residual space. This fixes each remaining single degree, with $O_r(a^{D_r-1})$ possibilities per row. The last exponent is the Weyl bound for the auxiliary. These upper bounds only forget conditions after retaining the highest equations internal to $V,W$, which act on the residual factors alone.

Use $F=F_d$, $s=d-1$ and the polynomial ring
$$
                         R=\operatorname{Sym}(\operatorname{Sym}^s F\otimes U).
$$
Remove $m$ from the first $k$ rows and write $\gamma=(\tau_i-m)_{i=1}^k$. This is a partition with
$$
       \gamma_k\asymp a,\qquad |\gamma|=a-m+o(a),\qquad
                    |\gamma|-\Delta=m+o(a)\asymp a .                \tag{6}
$$
In fact $|\gamma|=J-H-L-3m$. We can now use the [bottom distribution](../odd-bottom/Proof.md#4-preparing-the-bottom) with slack even when the entire bottom is in its first row.

Here are the details. A row rectangle of height $h\le k$ and width $w_{ht}$ in $R$ can supply core highest weight $(A^{d-t},B^t)$ with $l_{ht}=A-B>0$ and $hw_{ht}\le t l_{ht}$ for $1\le t<r$. Use [the plane result](../odd-bottom/Planes.md#1-the-assertion) in fixed dimension, since $k\le3\le D_{d-1}$, and [interpolation](../odd-bottom/Interpolation.md#2-growing-dimensions) in $d-t$ letters otherwise. The widths and differences can be taken polynomially bounded in $d$ on this sequence. Set $\gamma_{k+1}=0$, $m_h=\gamma_h-\gamma_{h+1}$, $\pi_h=h m_h/|\gamma|$ and $z_t=\delta_t-\delta_{t+1}$. Use $\lfloor\pi_h z_t/l_{ht}\rfloor$ copies for each $h,t$ on the first $h$ rows. The total row label $\rho$ uses at most $m_h\Delta/|\gamma|$ of each difference $m_h$. Thus
$$
                           \chi=\gamma-\rho,\qquad \chi_k\asymp a
$$
give a partition and a linear last part. The product is core highest with label complementary to $\delta^0$ in a rectangle, where the differences of $\delta^0$ at $t<r$ are the sums of the supplied $l_{ht}$ with their repetitions and later differences vanish. Then $\xi=\delta-\delta^0$ is a partition of size polynomially bounded in $d$, by rounding and $\delta_r<13g$. In particular
$$
                             d\mid s|\rho|+|\delta^0|.               \tag{7}
$$
Pairing the product with $\mathbb S_{\delta^0}F$ gives a nonzero core invariant of row type $\rho$. Its multiplication in the single and auxiliary variables is injective, using the [matrix realization of auxiliary Cartan multiplication](../all-pairs/Bottom.md#2-carrying-a-subpartition-on-the-empty-sites) and freeness of the remaining monomials over that polynomial ring.

## 4. The degrees to be filled

We will construct solutions of defect $J-b$ with auxiliary $\xi$, all the $A,B,C,D$ equations and types $\sigma,\beta$. When $k=2$ they have third weight $m+L=\tau_3$. Record first-block types **after** removing $\det_U^m$. If the remaining $U$ degree is $x$, the full row degree is $3m+x+H+L$. Hence the site count and total core degree including $\xi$ are
$$
 \begin{aligned}
 n(x)&= b+3m+x+H+L-J,\\
 e(x)&=(d-2)n(x)+3m+x+H+L-E+|\xi|,\\
 e(x)+s(|\chi|-x)&=dc-s|\rho|-|\delta^0|\equiv0\bmod d .           \tag{8}
 \end{aligned}
$$
This uses $(d-2)b+J-E+\Delta=dc$. In particular after obtaining $\chi$ and restoring the bottom, the full first-block type is $(\tau_1,\ldots,\tau_k)$, all row types combine to $\tau$, and defect forces exactly $b$ sites.

Write $T(f)=[f\,;\,123]$ for the commuting triple entries, with $f\in\operatorname{Sym}^{s+2}F$. The context distinguishes these entries from the target multiplicity. We will use the following polynomial in these entries, for any $m'\ge0$. Take a nonzero homogeneous core special linear invariant $I$ of positive degree $w_*$ on this single form. For fixed $d$ a balanced Fermat form gives one by [the minimum criterion](../odd-bottom/Planes.md#1-the-assertion). For growing $d$, [interpolation (I3)](../odd-bottom/Interpolation.md#2-growing-dimensions) with $h=1$ and form degree $d+1$ gives $w_*$ of polynomial size. Use
$$
             P_{m'}= I^{\lfloor m'/w_*\rfloor}
                          T(f_*)^{\,m'\bmod w_*}                   \tag{9}
$$
with any fixed nonzero $f_*$. Its core span has spread at most $(s+2)w_*$, where spread is largest minus smallest part. This accounts for arbitrarily large powers at bounded cost in fixed dimension and polynomial cost in growing dimension.

## 5. Fixed dimension

Apply the [normalization of the linear sites](../linear-sites/Slice.md) at the degree in (2), as in [the preceding fixed proof](../odd-bottom/Proof.md#5-fixed-dimension). At $k=2$ the later alphabet in that normalization is $\langle y_3\rangle\oplus V$, at $k=3$ it is $V$. Use the frame $u^0$ of [fixed interpolation](../odd-bottom/Interpolation.md#1-fixed-dimension), choosing its pivot minor to be the identity by a basis change. Normalize modulo the empty variables and restore their full exterior product $\Theta$ of size $A_d$.

As in the [pivot count](../odd-bottom/Proof.md#5-fixed-dimension), the free coordinates on the normalized chart contain an embedded copy of the residual space and an additional $A_d-g-p$ unused pure pair coordinates on $U$. Take their exterior product. In fact the pure pair room needed is
$$
                  \binom k2(B_d-B_r)\ge kd+A_d-g.
$$
This and the other inequalities there hold for $2\le k\le3$ by $D_d=2A_d\ge3D_{d-1}$, $B_d-B_r\ge D_d$ and $d\ge5$. At $k=2$ use just the individual copies of the later letter $y_3$ at singles (without the later pivots), alongside the copies on $V$. In degree three the pure $123$ coordinates are all free and excluded from the residual copy. At $k=2$ keep one common core coordinate $f_0$ of the pure $12v$ variables for $v\in V$ outside that copy, possible since $C_d>C_r$. The embeddings can be made equivariant on $V,W$ by choosing copies of the corresponding exterior and symmetric factors. They need only preserve $y_3$ weight at $k=2$.

### An additional row equation

At $k=2$, in the **free coordinates of the chart** change each $v\in V$ to
$$
              v-\frac{[f_0\,;\,12v]}{T(f_0)}y_3
                    \quad\text{and multiply by }T(f_0)^H.           \tag{10}
$$
There is one common clearing power for the whole product. The coordinates used in this formula transform naturally on the later alphabet. Indeed the chart subtractions there take identical copies at every later index and involve no pure triple coordinates. Thus additions $V\to y_3$ cancel in (10). The extra operation preserves $V,W$ types, adds $H$ units of third weight and $2H$ of defect. The substitution part has degree zero for the third weight and defect because its ratio has third weight $-1$ and defect zero. Setting the numerators to zero gives the original copy times $T(f_0)^H$. Equivariance of the subsequent normalization on the entire later alphabet preserves this additional equation.

Put $h_0=H$ if $k=2$ and $h_0=0$ otherwise. Use (10) only in the first case. Multiply on the chart by $P_{m-h_0}$ of (9), well defined eventually by (3). Together these operations add $2m$ to defect. The full change including the extra pairs and $\Theta$ gives
$$
             (J-a+p-2m)+2m+(A_d-g-p)-A_d=J-b.
$$
At $k=2$ the new third weight is $L+m$. Neither the triple polynomial nor the extra pairs introduce later letters from $V$.

### Clearing the chart at low cost

The residual factors, (10) after clearing, and the extra pairs have cost $O_{r,d}(1+M)$ in the [normalization estimate](../linear-sites/Slice.md#4-cost-and-homogeneity). Applying that estimate separately to all $m-h_0$ factors of (9) would be too expensive. We give the denominator argument for that polynomial.

For any pure $123$ coordinate the row normalization contributes exactly $(\det P)^{-1}$ where $P$ is the pivot matrix of the first $k$ singles. At $k=2$ subtracting the first rows from the third has no effect in this exterior product. The subsequent chart substitutions on the normalized triple involve only the core contractions $B$, since the coordinates carry no deficit. Every change from the normalized triple contains at least one of the $3d$ odd $B$ parameters indexed by the first three rows. This statement follows directly by applying the ordered substitutions to the pure generator, since replacements and deficit contractions also kill its pure descendants. These same $3d$ odd elements occur for every triple coordinate. Their ideal has power $3d+1$ zero. Consequently the normalized value of $I$ differs from
$$
                       (\det P)^{-w_*} I
$$
by an element of this ideal. In its large power all but at most $3d$ copies can be factored out as unchanged copies. Clear $\det P$ to power $m-h_0$ for this polynomial, and then all remaining denominators by the common clearing of the normalization estimate at cost $O_{r,d}(1+M)$. The powers of $\det P$ used for the unchanged copies cancel identically. The resulting polynomials have the ordinary factor
$$
             I^{\max(0,\lfloor(m-h_0)/w_*\rfloor-3d)}
$$
and, apart from $\Theta$, all remaining factors have total site degree $O_{r,d}(1+M)$. Indeed only boundedly many copies from (9) require any substitutions after this factorization, and the remaining chart inputs have the stated linear cost. One may increase the common clearing by $\det P$ to power $h_0$ so the character is $\det_U^{m+l}$ with $0\le l=O_{r,d}(1+M)=o(a)$. The invariant chart denominators in the normalized singles make no contribution to this character.

Adjoin one nonzero auxiliary vector of type $\xi$. The $N$ images are independent at $u^0$ by returning to the normalized locus, setting the numerators in (10) to zero when needed and using that the common triple multiplier is nonzero in a polynomial ring. Multiplication by $\Theta$ and the extra exterior factors is injective on the indicated disjoint copies. These images satisfy all equations including the additions, and their core span has spread $o(a)$ by the invariant factor just extracted. Multiplication by $R$ preserves the conditions on multiples of $\Theta$.

### Completing the labels

For $h<k$ choose core invariant highest polynomials on the first $h$ rows in $R$ of common rectangular width $w$ divisible by $d$, as in [fixed interpolation](../odd-bottom/Interpolation.md#1-fixed-dimension). Write $\chi_h-\chi_{h+1}=w l_h+e_h$ with $0\le e_h<w$. First multiply by initial minors to powers $e_h$, chosen nonzero at $u^0$. The current degree after removing the determinant is $x=kl+\sum_{h<k}he_h$.

Use $y$ the largest multiple of $d$ at most $\chi_k/2$. Interpolate in rectangular width $\chi_k-l-y\asymp a$ using (I1) there. To see the cost, decompose the core span into types and remove their smallest parts by determinant twists, invisible on the special linear group. Each remaining degree is at most $d$ times the spread, hence $o(a)$, and has the congruence of $e(x)$ modulo $d$. The required congruence follows from (8) since $d\mid y,w$. On each summand interpolation supplies invariant tensors evaluating at the Plücker point to any prescribed vector. Multiply their coefficients into the module. This preserves the $N$ independent values at $u^0$, so the resulting vectors are independent over the fraction field of $R$ by a nonzero coefficient minor.

Multiply by the smaller-height invariants to powers $l_h$, and fill the width $y$ by the independent invariant rectangles of (I2). Restore the bottom by Section 3. In view of (8) these give
$$
                    T\ge c_1 N a^{k(D_d-k)-(d^2-1)} .              \tag{11}
$$
The gain in exponent over (5) is
$$
                k(D_d-k-D_r+1)-d^2-C_r-r(r-1)/2>0.                 \tag{12}
$$
It is smallest for $k=2,r=d-1$ at fixed $d$, giving $11$ at $d=5$. At $d\ge6$ use $C_{d-1}\le D_d$ and $D_{d-1}/D_d\le2/7$. Then $3D_d/7-2>d^2+(d-1)(d-2)/2$, first at six and thereafter by the binomial ratio. This excludes failures with fixed $d$.

## 6. Growing dimension

Use the [three-family lift](Growing.md) to obtain a leading module with a subrepresentation $L_0$ of core spread $D_0=o(a)$ and, after removing $\det_U^m$, polynomial $U$ degree $x_0=o(a)$. It contains $N$ vectors independent over the fraction field of $R$. We use the twisted module for the following count.

Choose the invariant widths at $h<k$ and the decomposition $\chi_h-\chi_{h+1}=w l_h+e_h$ as in Section 5, using [growing interpolation](../odd-bottom/Interpolation.md#2-growing-dimensions) to take $w$ of polynomial size divisible by $d$. It can be made common by a product over the boundedly many heights. Put
$$
 \mu_i=\sum_{h=i}^{k-1} e_h,\qquad
 \nu_i=\mu_1-\mu_{k+1-i},\qquad Z=\mathbb S_\nu U.
$$
For the constant $C_k$ in (I3) there take
$$
 z=\left\lfloor\frac{\chi_k}{10(C_k+1)d}\right\rfloor,\qquad
 L_1=(R_z L_0)\otimes Z,\qquad t=k\chi_k+|\mu|-x_0-z.
$$
Here $R_z$ is ring degree $z$. The dimension of $L_1$ is at least $N\dim R_z$, its core degree is $e=e(x_0+z)=O(da)$, its core spread at most $D_0+sz$ and its $U$ degree $u=x_0+z+|\nu|=o(a)$. We have $d\mid st+e$ by (8) and $d\mid w$, while $t+u=k(\chi_k+\mu_1)$. In (I3) the spread cost from $sz$ is at most $\chi_k/10$ and the other costs are $o(a)$. Thus the [torsion-free estimate (I4)](../odd-bottom/Interpolation.md#2-growing-dimensions) gives at least
$$
                        \frac{N\dim R_z}{(e+1)^{d^2}(u+1)^{k^2}}
$$
simultaneous special linear invariants after applying $R_t$. Equivalently these are independent highest vectors of type $(\chi_k+\mu_i)_i$ in the core invariants before tensoring with $Z$, since $Z=\det_U^{\mu_1}\otimes(\mathbb S_\mu U)^*$. Fill the remaining differences with the smaller-height invariants to powers $l_h$. Restore the determinant twist and bottom and lift the leading components equivariantly in final degree. By (8) these give solutions counted by $T$.

Since $D_d\ge d^5$ eventually, $z\asymp a/d$ and $d=O(\log a)$, using just $d^5$ variables gives $\dim R_z\ge(z/d^5)^{d^5-1}\ge a^{(d^5-1)/2}$ eventually. This beats the loss $a^{O_r(d^2)}$ from the denominator and (5). Both subsequences of failures are excluded, proving Theorem 1. $\square$

## 7. An adjacent family with nine bottom boxes

In four variables there is a nonzero invariant on a quintic of degree eight. In fact if $H_n=[t^n]\prod_{|\alpha|=5,\ \alpha\in\mathbb N^4}(1-t x^\alpha)^{-1}$, Weyl alternation gives
$$
             \sum_{\pi\in S_4}\operatorname{sgn}(\pi)
                [x^{(10-i+\pi(i))_{i=1}^4}] H_8 =3 .
$$
The [integer calculation](family.py) expands a geometric factor at a time to degree eight, discarding monomials with any exponent above thirteen since no later exponent can decrease. Equivalently one could use a multiple of the degree supplied by the balanced Fermat argument if only an infinite subsequence were wanted. Take $m>40$ any multiple of eight. Put
$$
 \begin{aligned}
 r&=4,\qquad a=2m+80,\qquad b=a+1,\qquad c=2m+83,\qquad x=(m-40)/2,\\
 h&=m+67,\qquad l=m+68+x,\qquad
 \lambda=((c+3)^h,(c+2)^{l-h},c^{a-4-l},6,3,0,0).
 \end{aligned}
$$
Here $4\mid x$, $\tau=(l,l,h)$, $|\lambda|=ab$, $E=H=0$, $\Delta=9$. The excess beyond two columns is $h$ and the deficit through row $a-4$ at $c+1$ is $a-4-l$, both linear in $a$. The third row of $\tau$ differs from the triple count by only $67$.

We give a source vector before invoking (1). In core dimension four take the product of the ten exterior empty variables and the $3\cdot35$ exterior pure pair variables on the first three row letters. Multiply it by the following commuting polynomials.

* Use the quintic invariant of degree eight to power $m/8$ on the pure triples. This has row weight $(m^3)$ and core weight $((5m/4)^4)$.
* On the first two rows of pure singles use the [quaternary cubic polynomial of width four](../odd-bottom/Proof.md#7-a-positive-adjacent-family) to power $x/4$. Its weights are $(x,x,0)$ and $((3x/2)^4)$.
* For each of $j=2,3$ use the cube of the determinant on $j$ vector slots in the first $j$ core letters. It is a nonzero tensor of degree three in each slot, alternating in the slots. On the first $j$ rows of pure singles this supplies a highest polynomial of row weight $(1^j)$ and core weight $(3^j)$, with zeros appended. Indeed the alternating tensor embeds as the corresponding maximal-minor polynomial on the $j$ rows.

Apply the product of the twelve core contractions on the three rows. The equations follow by anticommutation, with no deficit letters present. To see nonvanishing retain the terms with exactly $105-12$ pure pairs. All contractions then have to hit the pair volume. Their translation matrix at generic singles has rank twelve by injectivity of $(l_i)\mapsto(u_i l_j-u_j l_i)$, since the first two cubics can be chosen coprime. Thus the contracted volume has a nonzero coefficient in the singles. Multiplication by the indicated polynomials cannot kill it, by the polynomial domain property and the separate empty volume.

Together the volumes and contraction product contribute row weight $((70-4)^3)$ and core weight $((5+105-3)^4)$. Hence the resulting highest row weight is $\tau$, and the core weight is
$$
 (107+5m/4+3x/2)^4+(6,6,3,0)
                       =(c,c,c-3,c-6),
$$
where the power on the left denotes a repeated part. This pairs with the bottom auxiliary. There are $115+m+2x+5=a$ sites, unchanged by contractions. Consequently $S>0$ for these choices and (1) gives $T\ge S>0$ for all sufficiently large ones.
