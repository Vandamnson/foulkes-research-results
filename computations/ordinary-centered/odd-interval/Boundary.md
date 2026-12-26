# When the first two rows use their full allowance

Companion to [the proof](Proof.md). Assume the boundary condition there,
$$
           \tau_1+\tau_2=a+m_*+o(a),\qquad 2m_*=J-a .
$$
Use $Y=U\oplus Z\oplus V$ with $U$ on the first two letters, $Z$ on letters $3,\ldots,k$, $\ell=\dim Z=k-2$, and $V$ on the rest. Write $\zeta=(\tau_3,\ldots,\tau_k)$ and use $\sigma$ on $V$. Thus $\zeta_\ell\asymp a$ and $|\zeta|=m_*+o(a)$. In the target put $s=d-1$, $F=F_d$. We use the two polynomial rings
$$
 R=\operatorname{Sym}(\operatorname{Sym}^s F\otimes U),\qquad
 P=\operatorname{Sym}(\operatorname{Sym}^{s+2} F\otimes Z).
$$
The second consists of the pure sites $T_z(f)=[f\,;\,y_1\wedge y_2\wedge z]$. Each such entry also carries $\det_U$. We keep track of this factor separately.

## 1. Source counts

Apart from $o(a)$ sites and $o(a)$ row and core degrees, the source consists of pure singles on $U$ and pure triples on $12Z$, by the equality discussion in [Section 2](Proof.md#2-a-constraint-on-the-first-two-rows). Write $p$ for the pure empty count. Set aside the pure empty sites, these singles and these triples. When $d$ grows, also set aside **all pure initial pairs**, meaning pairs on $U\oplus Z$, and record their number $q$ and total $Z$ weight $q_Z$. Both are bounded by constants depending on $r,K$. At fixed $d$ leave those pairs in the residual space and put $q=q_Z=0$ in the count formulas.

Write $m$ for the recorded number of triples. Take residual products of count $n$ and defect $\phi$, with $V,W$ types $\sigma,\beta$ and **total** $Z$ degree $L$. Omit the auxiliary and all other conditions. Use a maximum dimension $N$ over counts attained on source weight monomials. We have
$$
     m=m_*+o(a),\quad L=o(a),\quad n=o(a),\quad
     J-a=\phi+2m+q-p,\qquad |\zeta|=m+q_Z+L.                       \tag{B1}
$$
The residual cost in sites and all letters is $M=O_{r,K}(1+n+E+H)=o(a)$ since each site uses at most $k$ initial letters. The numbers $p,q,q_Z$ have boundedly many choices and $n,m$ then determine $L,\phi$. With $j_r=r(r-1)/2$ we get
$$
                   S\le C N a^{2+j_r+2(D_r-1)+\ell(C_r-1)} .        \tag{B2}
$$
Indeed weight bases on the residual factors fix the required single degrees in the first two rows and the triple degrees in the $\ell$ later rows, after also choosing the bounded exterior factors. They need not satisfy any highest equations involving $U,Z$ for this upper bound.

Let $m'=m+q_Z=|\zeta|-L$ and $\gamma=(\tau_1-m',\tau_2-m')$. Then
$$
            \gamma_2=a-\tau_1+o(a)\asymp a,\qquad
            |\gamma|=a-m_*+o(a),\qquad |\gamma|-\Delta\asymp a .
$$
On these two rows use [the bottom distribution](../odd-triples/Proof.md#3-the-source-cost-and-the-bottom-rows) with (4) of the main proof, obtaining a multiplier of weight $\rho$ paired with $\delta^0$. Write $\chi=\gamma-\rho$ and $\xi=\delta-\delta^0$. We have $\chi_2\asymp a$, $|\xi|$ polynomially bounded in $d$, and $d\mid s|\rho|+|\delta^0|$.

At final $Z$ label $\zeta$ we will remove the weight of $\det_U^{m'}$ before filling $\chi$. At reduced initial degree $x$ the core degree including $\xi$ in final defect $J-b$ is
$$
 e(x)=(d-2)(b+2m'+x+|\zeta|+H-J)+2m'+x+|\zeta|+H-E+|\xi|,
 \qquad e(x)+s(|\chi|-x)=dc-s|\rho|-|\delta^0|.                    \tag{B3}
$$

## 2. Fixed dimension

Use the [fixed normalized chart](../odd-triples/Proof.md#5-fixed-dimension) with two initial rows and later alphabet $Z\oplus V$. The same pivot count allows the residual copy and $A_d-g-p$ extra pure $12$ pairs, restored with the full empty product. In the pure $12(Z\oplus V)$ entries the $12Z$ coordinates are wholly available. Choose $\ell$ core columns of the $12V$ coordinates outside the embedded copy, possible by $C_d-C_r\ge\ell$ since $\ell\le D_{d-1}$ and $C_{d-1}\le D_d$. Use the corresponding $12Z$ columns for an $\ell$-square matrix $P_Z$ whose rows are indexed by $Z$.

On this free chart normalize $Z$ by $P_Z^{-1}$ and subtract from each row of $V$ its pivot entries times the normalized rows of $Z$. Make this change on the residual products, applying exterior powers on row indices. It is an action on the free coordinates, as the original chart is equivariant under all changes of $Z\oplus V$. Set $b_0=L+H$ and clear by $(\det P_Z)^{b_0}$. Each original $Z$ letter uses one inverse and each $V$ letter at most one. This leaves a common $\det_Z^{b_0}$ character and imposes $V\to Z$. It preserves the types on $V,W$. Its change in total $Z$ degree is
$$
                     a_0=\ell b_0-L=o(a),
$$
and its change in defect is $2a_0$. Indeed each inverse entry has defect $-2$, a subtracted $V$ coefficient has defect zero, and $\det P_Z$ has defect $2\ell$. On setting the selected $12V$ entries to zero we recover the residual copy with an invertible change on the $Z$ indices over the field of the $12Z$ entries. In particular the images are independent over that field. The original copy uses no pure $12Z$ variables and the changes in $Z$ preserve this property when the $V$ pivots vanish.

### Many polynomials on the second matrix

Supply the row partition $\lambda^Z=\zeta-(b_0^\ell)$ by polynomials in $P$ on the chart. Their degree is $m-a_0$. For every height up to $\ell$ there are core invariant row rectangles of some common width $w$ by [balanced planes in symmetric powers](../odd-bottom/Planes.md#2-balanced-planes-in-symmetric-powers) in $\operatorname{Sym}^{d+1}F$. Use initial rows in $Z$. Choose a small fixed $\epsilon>0$ and put $y=\lfloor\epsilon a\rfloor<\lambda^Z_\ell$ eventually. Remove the largest multiples of $w$ from each difference, including the last after first reserving $y$ from that last difference. The remaining label $\mu$ has last part at least $y$ and first part at most $y+\ell w$. Multiply back the removed rectangles using these invariants.

In degree $|\mu|$ use a full basis of highest row polynomials of type $\mu$. By matrix Cauchy this has size $\dim\mathbb S_\mu\mathbb C^{C_d}\ge c_\epsilon a^{\ell(C_d-\ell)}$ by Weyl dimension, using the factors crossing the first $\ell$ parts. The resulting products are independent, also when multiplied into the $N$ normalized residual vectors by the field independence above. The core spread of the small part is at most $(d+1)|\mu|=O_{d,K}(\epsilon a)+O_{d,K}(1)$.

### Clearing and counting

The two row normalizations have distinct roles. After the free-chart operations just described, use the original chart pullback from [the fixed construction](../odd-triples/Proof.md#5-fixed-dimension). This is equivariant on $Z\oplus V$ and thus preserves the additional equations and the desired types. The large removed rectangles are powers of finitely many core invariants in the pure $12Z$ variables. On each of these variables the first two rows contribute the same inverse pivot determinant, and subtracting those two rows from later ones has no further effect. Changes in the pure triples from the subsequent contraction normalization all lie in the ideal of the $kd$ odd core parameters on $U\oplus Z$, whose power $kd+1$ vanishes. As in the [clearing argument](../odd-triples/Proof.md#clearing-the-chart-at-low-cost), all but $kd$ copies of each repeated invariant factor pull out unchanged after accounting for the inverse determinant. Clear this determinant to the degree of the large removed rectangles. The remaining input and denominators have cost $O_{r,d,K}(\epsilon a)+o(a)$ by the bounded chart cost per letter, with constants independent of $\epsilon$. Increase the determinant power if necessary to give row character $\det_U^{m+l}$ with $0\le l\le C_{r,d,K}\epsilon a+o(a)$.

Including the empty product and extra pairs the final defect is $\phi+2m-g-p=J-b$. With one nonzero auxiliary vector of type $\xi$ the resulting vectors have core spread $O_{r,d,K}(\epsilon a)+o(a)$ and the full $Z$ type $\zeta$. Their independence at the chosen singles follows by restriction to the chart as above. The large factors removed in the cost estimate are core special linear invariants. All remaining degrees, apart from the common character already accounted for, have the indicated small cost.

Use [fixed interpolation on the two singles](../odd-triples/Proof.md#completing-the-labels) with $\chi$, using (B3) for the congruence. Explicitly fill the bounded remainder of the first difference by a minor, reserve the largest multiple of $d$ at most $\chi_2/2$, and use (I1) on the rest of the rectangle after subtracting $l$. After removing core determinant twists the degrees are $O_{r,d,K}(\epsilon a)+o(a)$. Choose $\epsilon$ small enough so the interpolation cost fits. The invariant outputs retain the independent evaluations. Fill the first difference by core invariant powers and the reserved rectangle by (I2), then restore the paired bottom. All products respect the earlier equations. This gives
$$
                T\ge c N a^{\ell(C_d-\ell)+2(D_d-2)-(d^2-1)} .
$$
The exponent exceeds (B2). Indeed $C_d-\ell-C_r+1>0$ by $C_r\le D_d$, $\ell\le D_{d-1}$ and $C_d/D_d=2(2d-1)/(d+1)\ge3$. The singles alone give $2(D_d-D_r-1)>d^2+1+j_r$ since $D_d\ge3D_{d-1}$ and $d\ge5$. This excludes the fixed case.

## 3. A module for two matrices in growing dimension

For $d\to\infty$ use $R\otimes P$. We give the changes to [the three-family lift](../odd-triples/Growing.md), with $\ell$ separate rows in place of the designated third row. Apply the product $\mathcal B$ of all $kd=(2+\ell)d$ core contractions on $U\oplus Z$ at the end. Before applying it impose $A,C,B_V$ and all additions between the blocks, namely $Z\to U$, $V\to U$ and $V\to Z$. The commutators with the product vanish on such inputs by the same anticommutation and repeated-contraction argument as there.

For a basis $z_1,\ldots,z_d$ of the core, let $q_{ij}(f)=[f\,;\,y_i\wedge y_j]$. Reserve the pure pairs
$$
 q_{12}(z_h^s z_l)\quad(1\le h,l\le d),\qquad
 q_{1i}(z_h^{s+1})\quad(3\le i\le k,\ 1\le h\le d)
$$
of total size $Q=d^2+\ell d$, and the following number of pure empty sites,
$$
                t_\theta=Q-kd+g+p-q+2q_Z.                          \tag{B4}
$$
This is $d^2+O_{r,K}(d)$ so there is room among monomials of support at most two, including all pure powers. The exterior products are killed by the preliminary operators. Each $Z\to U$ sends a reserved $1i$ entry to zero or a repeated $12$ entry. The $1i$ lists together have $Z$ character $\det_Z^d$, exactly cancelling the $Z$ character of $\mathcal B$. At the pure-power evaluation of the singles with rows $(1,h/d)$, the derivative matrix has rank $kd$. Indeed on the $12$ columns the $2d$ first derivatives have full rank as in [the pair test](../odd-triples/Growing.md#2-exterior-products), and each of the $\ell$ additional sets of $d$ derivatives has its own diagonal block $-(s+1)1_d$ on the extra columns.

As in [the leading module](Module.md#1-the-module-for-the-interior), keep the image at exactly $t_\theta$ empty sites and $Q-kd$ pure pairs on $U\oplus Z$ from inputs with at least $t_\theta,Q$ respectively. Every derivative must act on such a pair. Thus the leading space is a torsion-free $R\otimes P$-module with equivariant lifts, since both kinds of multipliers preserve all the preliminary equations. Grade by total $Z$ degree $v$. Keep the components in defect
$$
                           J-b+2(v-L-m').                          \tag{B5}
$$
This is compatible with both multiplications. Twist the $U$ action there by $\det_U^{-(v-L)}$. In this action the entries of $P$ have trivial $U$ action, and $R$ acts as before. Denote the twisted $U$ degree by $x$.

### The additional row additions

Embed the residual inputs with the common extra-letter factor as in [the growing lift](../odd-triples/Growing.md#3-equations-before-the-product). First treat $Z\oplus V$ as the temporary later alphabet. There are $L+H$ later and $E$ deficit positions. Use the directional corrections with powers $s+1,s,s-1$, cyclic subtraction of two initial rows, the paired determinant blocks with $s$ columns per block and the deficit contractions as there. Up to this point use the ideal of the empty list and the $12$ pairs only. These steps preserve defect and $Z$ degree. Keep $A,C,B_V$ and the additions into $U$. Now allow the full reserved ideal.

For each formal $V$ letter $v'$ choose $h$ cyclically. On the columns $z_h^{s+2},\ldots,z_{h+\ell-1}^{s+2}$ with cyclic indices, take the matrix $P_h$ of the pure $12Z$ rows. Express the corresponding pure $12v'$ row on those columns as a linear combination of the $12Z$ rows with coefficients $c_i$. In the entire current expression use
$$
        v'\longmapsto v'-\sum_{i=3}^k c_i y_i,
             \qquad\text{clearing by }\det P_h\text{ for this name}. \tag{B6}
$$
As in [the scalar third addition](../odd-triples/Growing.md#3-equations-before-the-product) the equations are polynomial identities after clearing. An addition $V\to Z$ cancels in the new expression. The entries of the pivot system are killed by $A,C$ and the additions into $U$ and are killed modulo the reserved $12$ ideal by $B_V$. Holding the coefficients constant, a contraction in $Z$ against a deficit, or an addition $Z\to U$, can give an extra term from the corresponding operator in $V$, which is zero. The other preliminary equations commute through the substitution. This verifies preservation of the full system after (B6). Symmetrize and evaluate the names on $V$ as in the cited argument.

The substitution before clearing is equivariant on $Z$ and preserves total $Z$ degree. Clearing adds $\ell H$ in that degree, $2\ell H$ in defect and the factor $\det_U^{\ell H}$ on $U$. Multiplying by the two reserved products and applying $\mathcal B$ therefore gives
$$
            v_0=L+\ell H,\qquad
     \phi+2\ell H+Q-kd-t_\theta=J-b+2(v_0-L-m')
$$
by (B1) and (B4). The twisted $U$ representation generated by the output is polynomial. In fact (B6) accounts for exactly the twist, while the $12$ list contributes $\det_U^{d^2}$ and the first contractions cost $\det_U^d$. The other row inputs are polynomial.

### Retaining independent vectors

We spell out why the projection to small core spread still has independent outputs. Follow [the block frame test](../odd-triples/Growing.md#4-testing-the-output) with a fixed basis $x_i$, a frame $z_h=\sum_i Z_{ih}^{\rm fr} x_i$ block diagonal in ten blocks for the test, and a variable common degree $g$ form on the extra letters for embedding the old sites. Evaluate the singles at the same pure-power rows $(1,h/d)$ and the $12Z$ entries at the rows
$$
            (1,h/d,\ldots,(h/d)^{\ell-1})
                    \text{ on }x_h^{s+2},\qquad 0\text{ on mixed powers}.
$$
At the identity frame every $\det P_h$ is nonzero and has inverse bounded by a fixed power of $d$ by Vandermonde. Retain exactly the prescribed empty list and the complementary $Q-kd$ reserved pair coordinates, deleting every other pure initial pair. The extra derivatives must all hit their own $1i$ columns. Thus the derivative determinant splits into the original $12$ determinant and the additional diagonal-block determinants at the identity, and remains block triangular when the frame varies. The entries using singles from $Z$ make no contribution.

For remaining residual sites require precisely the extra-letter monomial $x_{r+1}\cdots x_d$ with other core letters old. Every nonidentity term of (B6) uses a low-support $12v'$ entry with a later letter still present and vanishes. The previous corrections vanish by the [marked-site and directional tests](../odd-triples/Growing.md#4-testing-the-output). No original residual site is a pure initial pair, a single on $U$ or a $12Z$ entry. Thus the test gives the unchanged old copy times a common scalar. There is no large polynomial to cancel at this stage.

Relative to [the two-power frame estimate](../odd-triples/Growing.md#5-spread-and-polynomial-row-degree), the new clearings are normalized determinants of size $\ell$ in entries $\sum_j (j/d)^i (Z_{jh}^{\rm fr})^{s+2}$ for $0\le i<\ell$. For $v_h$ off-diagonal selections among $j_h$ occurrences of this degree in column $h$, the absolute coefficient cost is at most $\prod_h d^{C v_h}\binom{j_h}{v_h}$. Indeed a touched determinant and its inverse constant have polynomial bounds and the number touched is at most $\sum_h v_h$. Cyclic assignment gives $j_h=O_K(1+H/d)$ and $\max j_h-\min j_h=O_K(1)$. The reserved products still use $O_K(d^3)$ letters and have polynomial inverse bounds in the determinant test. These are exactly the bounds needed there. With the same extra first-single power of exponent $K'(\lceil M/d\rceil+d^{K'})$ per column for sufficiently large fixed $K'$, the norm difference from the diagonal monomial is $o(1)$. The block and extra-letter projections there keep a nonzero common scalar and give core spread $O_{r,K}(M+d^{C_0})=o(a)$. The variables in each term of (B6) use each chosen frame column to degree $s+2$ by Cramer's rule, so the tensorial projection applies before testing.

The tested coefficient minor proves independence over the field of $R\otimes P$. We obtain a subrepresentation $L_0$ containing $N$ such vectors, of twisted $U$ degree $x_0=O_{r,K}(M+d^{C_0})=o(a)$ and $Z$ degree $v_0=o(a)$, with the spread bound just obtained. Include one nonzero vector of the small auxiliary $\mathbb S_\xi F$ and take its core span. This changes the spread bound only by a polynomial in $d$.

## 4. Completing the two labels in sequence

For reduced $U$ degree $x$ and $Z$ degree $v$ the site count in (B5) is
$$
                       b+x+2m'+v+H-J .
$$
The core degree including $\xi$ is $e(x)+(s+2)(v-|\zeta|)$ by (B3). We choose a single degree
$$
     z=\frac{\epsilon a}{d}+O(d),\qquad
                          d\mid e(x_0+z),
$$
possible since $e(x)$ has slope $s=d-1$. Take a sufficiently small fixed $\epsilon>0$ as specified below. The subrepresentation $R_z L_0$ has dimension at least $N\dim R_z$ and core spread at most $o(a)+s z$.

First impose $\zeta$ using $P$. For $h<\ell$ use core invariant polynomials of common rectangular width $w$ on the first $h$ rows of $Z$ at form degree $s+2=d+1$, by [growing interpolation](../odd-bottom/Interpolation.md#2-growing-dimensions). Take $w$ polynomially bounded in $d$ and divisible by $d$. Write
$$
 \zeta_h-\zeta_{h+1}=w b_h+e_h,\quad 0\le e_h<w,\qquad
                \mu_i=\sum_{h=i}^{\ell-1}e_h,\qquad
                \nu_i=\mu_1-\mu_{\ell+1-i}.
$$
Tensor with $\mathbb S_\nu Z$ and use (M2) of [the module argument](Module.md#3-interpolating-in-the-single-variables) on $P$ in degree
$$
                           t=\ell\zeta_\ell+|\mu|-v_0 .
$$
Here $t+v_0+|\nu|=\ell(\zeta_\ell+\mu_1)$, and the core congruence holds since $v_0+t$ differs from $|\zeta|$ by a multiple of $d$. The row degree before adding $t$ is $o(a)$. The spread cost fits by taking $\epsilon$ sufficiently small in terms of the positive lower bound on $\zeta_\ell/a$ and the interpolation constant. After removing the temporary tensor, the invariant count is a count of highest vectors of type $(\zeta_\ell+\mu_i)_i$. Restore the remaining $Z$ differences by the prescribed invariant powers. This gives core invariants of full type $\zeta$ whose dimension is at least
$$
                         N\dim R_z/a^{O_K(d^2)} .
$$
Indeed all degrees in the denominator of (M2) are $O_K(da)$ and $d=O(\log a)$. The resulting space is a polynomial $U$ representation in twisted degree $x_0+z$, since the twisted action commutes with $P$ and the two other groups. It has core spread zero.

Now use (M2) on $R$ with two rows, $\chi$ in place of $\zeta$, and $x_0+z$ in place of $v_0$, tensoring with the corresponding complementary label as in the preceding step. The congruence follows from (B3) and the choice of $z$, since $d\mid s(|\chi|-x_0-z)$. Take the smaller-height invariant width divisible by $d$ as before. The cost is $o(a)$ because $x_0+z=o(a)$ and the core spread is zero. We may apply this estimate in the module retaining highest $Z$ type $\zeta$, since that condition is preserved by $R$. Restore the first difference as before. This gives type $\chi$ in the twisted action, at a further loss at most $a^{O_K(d^2)}$.

At $v=|\zeta|$ the twist removed precisely $\det_U^{m'}$ and (B5) gives defect $J-b$. Restore the bottom weight $\rho$ with its auxiliary by the injective Cartan product, restore the twist and lift the leading components equivariantly. We get full row type $\tau$ on $b$ sites, giving
$$
                         T\ge N\dim R_z/a^{O_K(d^2)} .
$$
Using $d^5$ variables and $z\asymp a/d$ as in [the interior proof](Proof.md#6-filling-the-exact-label) contradicts (B2). This completes the boundary argument. $\square$
