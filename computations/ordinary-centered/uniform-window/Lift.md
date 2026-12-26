# A polynomial cost for the equations

Use the notation of [the comparison](Proof.md). A cost bounded by a fixed polynomial in $f$ times one plus a negligible size is negligible. All rank choices below are made for sufficiently large $f$, with the number of initial rows and all offsets from $f$ fixed. Target core dimensions at degrees $f+O(1)$ exceed every polynomial in $f$. Source core dimensions at each of the finitely many pivot types are fixed.

## 1. Free inputs

Use the residual spaces in the fixed-gap arguments, with the following choices. In each case keep the later highest types, site count and total degrees on each initial block. Use the maximum free dimension $N$ for data occurring at the required weights, ignoring the core condition and site equations. At a two-row determinant block keep its two-row highest type as specified below. The source upper bound is (4) there.

* In (3) remove all pure initial sites (no $V,W$ letters), recording the bounded initial exterior part. At $k=0$ even remove just the empties.
* At $j=1$ remove the empties and the pairs $yZ$, recording their counts. Keep the pure initial single count $u$ within the residual. At $\dim Z=1$ retain the two-row highest type after removing the pair determinant powers. This is [the first equality bound](../fixed-window/Edges.md#3-even-width-and-one-shift).
* At $j=0$ and $j\ge2$ remove the retained single matrices, the pure exterior empties and **all** pure exterior pairs on the initial letters. Record the empty and pair counts $p_0,p_2$ and their block degrees. At $j\ge2$ use the [two-transposition convention](../odd-dual/Proof.md#3-two-transpositions) with $Z$ the $j$ initial deficit letters, $U$ the $h=k-j$ initial excess letters, $V,W$ the later excess and deficit alphabets.

In the $j=1$ case with $\dim Z\ge2$ fix the individual residual $Z$ weights as well. This leaves at most polynomially many choices in the upper bound. The residual cost in sites and letters is negligible in every case. The construction gives $N$ independent vectors over the fraction field of the retained polynomial algebra, in one homogeneous subrepresentation of negligible site count and total core and initial degrees. We use leading components inside free monomial spaces. Equivariant lifts in each degree follow by complete reducibility. Core complements are imposed after lifting, with no auxiliary tensor needed in the count.

## 2. Even reference before any tight shift

For the even interior use [the even leading space](../fixed-window/Even.md#1-the-interior) at order zero or one in pure initial singles. For $k=0$ use [the empty case](../fixed-window/Even.md#2-no-long-columns). For $j=1$ use [the two-matrix normalization](../paired-sites/Slice.md) with core degrees $s,s+2$ and the recorded order $u$. Here $s\to\infty$, so the empty form may have independent first derivatives. The operations in all three cases are as follows.

1. A nonzero empty form permits $f$ pure single pivots per row by multiplication, and its independent derivatives give $f$ pivots with one deficit and no row per deficit index. One nonzero empty entry gives the last pivot per row and deficit. These normalize the contractions and replacements by [ordered substitution](../paired-sites/Slice.md#2-the-contraction-and-replacement-equations).
2. In the interior the later row additions use $k$ positions among the pairs with one later entry per later letter, by two separating alternating forms. At $j=1$ take the normalized $Z$ frame and internal additions of [the row construction](../paired-sites/Slice.md#3-the-row-equations) for $\dim Z\ge2$, or its full two-row version for $\dim Z=1$. The number of pair positions used per later letter or on the initial rows is bounded. There are no row additions when $k=0$.
3. Embed the residual in the free unselected coordinates at the pivot types, using the same choices on all copies of the later letters. There is room since the loss is at most polynomial in $f$. At untouched types multiply inside each old site by a fixed monomial of degree $g$. In the interior use an additional free initial single if needed to make the initial row degree congruent to $|\gamma|$ modulo two.

The proof of independence is the [normalized locus test](../paired-sites/Slice.md#4-embedding-and-returning-to-polynomial-solutions). On choosing the prescribed pure entries of the required ranks and setting the selected positions to zero in the normalized basis, the pullbacks recover the free inputs times a nonzero scalar in the recorded order. Clearing factors on pairs have even initial degree.

For precision about the growing dimension, ordinary inverse matrices have size at most $O(f)$ and entries of degree one at the first step. Subsequent systems use a bounded number of those inversions per pivot entry, with at most two initial row letters there. Inserting a general site costs at most polynomially many denominator powers per noncore letter because row substitutions act once per letter and contractions and replacements lower noncore degrees. These common denominators are the same on all copies of each later alphabet. Counting summands in an exterior or symmetric expansion is unnecessary. The cost in sites is therefore bounded by a polynomial in $f$ times one plus the original cost.

There is one extra point for multipliers of unrestricted degree. On undoing the first normalization every correction to a pure initial commuting entry contains one of the **$kf$ odd parameters** used for the initial core contractions. Those parameters are linear in the pure initial singles over rational functions of the empties. Their ideal has power $kf+1$ zero even though the total number of singles can be exponential. Every individual pure entry has at most $k$ letters to remove. Thus a polynomial extra power of the empty minors, reserved from the outset, clears the correction terms for arbitrary products. On the recorded order the leading multiplication is ordinary multiplication. This gives membership in the indicated torsion-free module. The core degree bound follows from the site and letter bounds and the shift $s=O(f)$.

## 3. Odd reference and reserved lists

This applies in the odd interior, at $j=0$, and at every tight shift $j\ge2$. In the first two cases write $U$ for the $k\ge2$ initial excess letters. In the last use $Z,U$ from Section 1. In each case let $k_*$ be the total number of initial letters.

### Last operators

As in [the odd module](../odd-interval/Module.md#1-the-module-for-the-interior), leave all $k_* f$ initial core contractions $B_U$ to the end in the excess-only model. In the shifted model leave $A_Z,B_U$ to the end, using [the two-block module](../odd-dual/Growing.md#1-the-module). Impose all other operators first. For the shifted model these are $A_W,B_V,C_{Z,Y},C_{W,Y},D_V,D_W$ with $Y=U\oplus V$. The last operators anticommute on the imposed central kernels. Commuting a preliminary operator across their product produces only terms already killed there or repeated operators. Thus the product gives actual solutions.

Take all preliminary inputs with at least $Q$ pure initial pairs and at least $T_0$ empties. Apply the ordered product of the last operators and keep the component at $Q-k_*f$ pure initial pairs and $T_0$ empties. Every surviving differentiation must remove a pure pair. The retained multipliers are killed by the preliminary operators, and pass through the product on this component. This gives the torsion-free module with equivariant lifts, using all initial polynomial sectors at the odd interior and just the single matrices in the tight cases.

### Choosing lists

We use only polynomially many exterior coordinates. In the excess-only model choose $k_*f$ pure pair positions on which the last translation has full rank. The matrix is given by the products $u_i\ell_j-u_j\ell_i$ with the initial singles $u_i$ and linear forms $\ell_i$. Independent singles with the first two coprime and the first with independent derivatives exist in the growing degrees. The rank follows by coprimality as in [the triple lift](../odd-support/Lift.md#2-the-translation-systems).

In the shifted model choose $jf$ pivots on $ZZ$ and $hf$ on $UZ$. On $ZZ$ use the [joint directional derivatives](../odd-dual/Fixed.md#1-free-coordinates-on-a-chart) of the deficit singles. Their rank is $jf$ by taking a Fermat form and the cyclic mixed form there as the first two, and completing the row rank. The $UZ$ translations on the remaining parameters have rank $hf$ by multiplication against a nonzero deficit single. The combined matrix is block triangular. Choose the two single frames of full row ranks.

Reserve these pair pivot coordinates and increase the pair list to $Q=f^4$ using only $UU$ pairs in the excess-only model or $ZZ$ pairs in the shifted model. The latter are available even at $j=2$. Only the $UZ$ entries can have nonzero preliminary images. The corresponding empty entries under $C_{Z,U}$ must be included in the empty list. This makes the joint list ideal stable and the **joint** exterior product killed by all preliminary operators.

Choose the empty list size in a tight case to be
$$
                         T_0=Q-k_*f+g+p_0-p_2 .
$$
In the odd interior take $T_0=Q-k_*f$ or one more to prescribe the final defect parity. Include, in addition to the entries above, all empty entries produced by preliminary operators on the selected pivots below whenever their action there is required to vanish. This uses $O_{r,K}(f^2)$ different entries. Complete the list arbitrarily. Indeed each selected pivot type uses at most $O_{r,K}(f)$ core columns independent of the later index, and the possible one-step changes to an empty entry use at most $f$ core directions. The value of $T_0$ is of order $f^4$ and the available dimension exceeds every polynomial in $f$.

### Preliminary chart modulo the lists

First solve the later additions by single pivots. For excess-only use the independent $U$ rows to subtract their combinations from $V$. In the shifted case subtract $U$ from $V$ and $Z$ from $W$, using the [odd coefficients for $W$](../odd-dual/Fixed.md#1-free-coordinates-on-a-chart). These subtractions on all sites use only singles whose relevant translations give reserved empties. They fix the reserved lists. They preserve the remaining preliminary equations as a system by the operator relations. No inverse change of the initial rows is needed, just the coefficients for the later subtractions.

For the excess-only case set pivots to zero in the following order, as in [the preliminary systems](../odd-support/Lift.md#2-the-translation-systems).

* $B_V$ uses $VU$ pairs by multiplication against the singles.
* $A_W$ uses $WU$ entries by the joint directional derivative. The $C_{W,U}$ action there produces reserved empties.
* $C_{W,U}$ uses $WUU$ triples by the rank of $(a_i u_j-a_j u_i)$. Finally $C_{W,V}$ uses $WVU$ triples by a nonzero initial single.

In the shifted case use the following initial and later types, with the [fixed chart ranks](../odd-dual/Fixed.md#1-free-coordinates-on-a-chart).

* $A_W$ uses $ZW$ by joint derivatives and $B_V$ uses $VZ$ by multiplication. The $C_{Z,V}$ action on the selected $VZ$ positions produces reserved empties.
* $C_{Z,Y}$ uses $YZZ$ with rank $j$ per $Y$ index. Finally $C_{W,Y}$ uses $YZW$ with rank one per $Y,W$ choice.

The central equations use current coordinates after the preceding transformations. The only brackets from reordering the two first families lie among these central equations. Earlier pivots are unchanged by later actions in the quotient. Thus the ordered exponentials give the unique normalized coordinates, leaving all unselected positions free. The choices can be made at any single frames with the stated open conditions. All preliminary pivot inverses use only initial single minors. Ranks, numbers of positions per later index and determinant degrees are polynomial in $f$. The same cost argument as in Section 2 applies. Each pivot has at most three noncore letters, there are boundedly many stages with repeated choices and each general substitution costs polynomially many powers per input letter. The minor clearings use only singles, so have defect zero.

Embed the residual into the unselected coordinates, preserving later actions and initial block degrees. The loss of polynomially many copies at the fixed pivot types fits by the dimensions, and at other types use the degree-$g$ multiplication inside the site. No embedded residual uses a pure initial pair, empty or retained polynomial entry. Use the cleared pullbacks modulo the lists, multiply by the joint exterior product, then apply the final operators and project. At the chosen frames extract the empty list and the complement in the pair list of the $k_* f$ last pivots. The coefficient comes from the nonzero derivative minor on precisely these pivots, since no extra pure pair is possible at the indicated count. Extra empties cannot contribute either. At zero preliminary pivots this returns the free residual multiplied by a common nonzero factor, proving independence over the full retained polynomial field.

## 4. Exact counts

For (3) the output site count $n_0$ and initial degree $x_0$ give core degree
$$
                         e_0=sn_0+x_0+H-E .
$$
We have $|\gamma|-x_0\equiv p(b-n_0)\pmod2$. At even width this is the choice of single order. At odd width the defect $x_0+H-n_0$ changes from the residual defect by $Q-k_*f-T_0$, permitting either parity. The desired total defect is $J-b$. At $k=0$ only the empty count $b-n_0$ remains.

For $j=0$ or $j\ge2$ the residual defect equals the total letter number minus $a$, plus $p_0-p_2$. Here total letter number means $J$ for $j=0$ (the one-sided defect counts just excess letters), and $I+D'$ in the shifted case. The lists and final operations change defect by $p_2-p_0-g$, giving the desired defect with $b$ in place of $a$. Hence each remaining matrix count is the corresponding required row size minus its current degree, and they sum to $b-n_0$. In the shifted case at $Z,U$ degrees $x,y$ and later deficit and excess sizes $L,H$ the core degree is $(s+j)n_0+y+H-x-L$. Thus the remaining core size is exactly the sum of the matrix counts times $s+j-1,s+j+1$ respectively. The same follows for $j=0$ with degree $s+1$.

For $j=1$ the difference of the $y,Z$ degrees is $\gamma_1-|\zeta|$ by [the determinant and frame calculation](../fixed-window/Edges.md#3-even-width-and-one-shift). With current $Z$ degree $v$ there remain $|\zeta|-v$ pair entries and $b-n_0-|\zeta|+v$ empties. The latter count differs negligibly from $a-\gamma_1$ by tightness. Their core degrees $s+2,s$ give exactly the required remaining core size. The combination of the later highest types with the additions restores the full row labels in every case. $\square$
