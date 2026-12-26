# Equality at an odd reference width

Companion to [the main argument](Proof.md). Keep $m,g,t,f,s,p$ from there, with $s\ge3$, $f\ge s+3$. For $s=2$ see [the endpoint modifications](Quadratic.md). Use the dimensions $P_i,P_{0i},\nabla_i$ of [the even argument](Even.md). Denote the target core by $F$.

## 1. Interpolating on one or two matrices

We recall why [the regular-moment estimate (I1)](../odd-support/Interpolation.md#1-a-statement-for-modules) applies in the following cases. Dimensions are fixed. Use the listed representations as the polynomial generators, with their natural core group and, when present, the full group on the additional row space.

| Generators | Additional row dimension | Scalar kernel on the core and row space |
| --- | --- | --- |
| $\operatorname{Sym}^s F$ | none | $z^s=1$ |
| $\operatorname{Sym}^{s+1} F\otimes U$ | $2\le k\le P_{01}$ | $(z,z^{-(s+1)})$ |
| $\operatorname{Sym}^s F\oplus(\operatorname{Sym}^{s+2}F\otimes Z)$ | $1\le l\le P_{02}$ | $(z,z^{-(s+2)})$, $z^s=1$ |

Here $s\ge3$ in all three rows. A regular moment means surjectivity onto the annihilator of the infinitesimal kernel. In the middle row the trace equation is $\operatorname{tr}M=(s+1)\operatorname{tr}N$.

For the first and last rows the nonzero form of degree $s$ excludes nonscalar finite-order core symmetries generically. At $s=3$ this is [the cubic count](Cubic.md#2-avoiding-finite-symmetries). At $s\ge4$ the missing eigenspace dimension $B_f$ in [the orbit argument](../odd-support/Interpolation.md#2-a-point-for-evaluating-polynomials) exceeds $f^2-f$. Full row rank in the last matrix then forces the compensating row action to be scalar. In the middle row use a full-rank frame and its plane. For each nonscalar finite-order core change the fixed Grassmannian locus has codimension at least $B_f$ by [the multipartite cut bound](../all-pairs/Orbit.md#1-a-choice-of-point). Here $k<P_1$ by the dimension ratio. The frame stabilizer modulo the scalar kernel therefore has no nontrivial finite-order elements generically. Indeed finite order modulo the kernel makes the core projectively of finite order. One can scale a lift to have finite order on the core and apply this plane test. A scalar core then forces membership in the kernel by full row rank.

For clarity about the one-dimensional kernel, choose the rational box in the proof of (I1) inside the trace hyperplane, still in the face of the vanishing differences. This uses the rational affine subspace cut out by the equation and the zero differences. Take a box in rational linear coordinates on that subspace. Every vertex gives integral labels trivial on the kernel after clearing denominators. Use Hermitian directions orthogonal to the kernel in the perturbation, minimum and closed-orbit arguments. The kernel fixes the pair of the dual point and the highest vector, so the stabilizer is compact modulo the kernel and is finite there. The preceding avoidance makes the stabilizer exactly the kernel, also when scaling the highest vector. Thus the same descent applies. For the bound on extension cost, matrix and inverse matrix entries have scalar weights $\pm1,\pm(s+1)$. Every monomial trivial on the scalar kernel is a product of bounded-length zero-weight monomials. Cancel opposite equal magnitudes first, then group one factor of magnitude $s+1$ with $s+1$ units. This replaces the finite-character grouping in the proof of (I3). All remaining steps of (I1) are identical. The exponent loss is bounded by $f^2$ plus the square of the additional row dimension.

In each application below, positivity in the source supplies limiting moments on the smaller matrices by [the argument using containment](../moment-padding/Proof.md#3-paying-for-the-bottom-in-fixed-dimension), since all costs outside the stated matrices are $o(a)$ and the auxiliary is absorbed by the core complement $\mu_t$. Each retained row block is positive definite. Apply padding $g$ times with the [regularity assertion](../odd-support/Geometry.md#2-retaining-the-row-supports) at the final step, when all old degrees are at least three. For a cubic empty form use [the separate support argument](Cubic.md#1-separating-the-degree-zero-row-sector) instead. For the two-matrix case use the additional one-dimensional row group also on the empty forms at first. Forgetting that coordinate maps the trace hyperplane onto the whole remaining moment space since its coefficient is $s>0$. This gives precisely the regular moments used above. The source and target core labels have limiting spectra differing by the $g$ unit entries.

## 2. Odd width and no shift

Here $p$ is odd, $J=a+o(a)$ and $\tau_1<1$ forces $k\ge2$. The initial empty sites are exterior, of bounded count $p_*$ in the source. After allowing $o(a)$ later or deficit sites, the sum of $i-1$ on sites with $i\ge2$ is $o(a)$ by counting letters. Thus apart from cost $o(a)$ we have just the initial singles. Their matrix Cauchy decomposition gives $k\le P_{01}$ by containment. Use the middle row of the table in Section 1 with limiting row label $\tau$.

Record the empty and single counts, keep all remaining sites as a free residual at the prescribed $V,W$ types and let $N$ be the largest such dimension. As in [the odd single estimate](../odd-bottom/Proof.md#3-free-coefficients) we may bound
$$
                    S\le C N a^{kP_{01}+2+\binom t2}.
$$
We check the exact defect in the target, since we now use only single multipliers. The residual defect (row degree minus count) is $J-a+p_*$. Use [fixed single normalization](../odd-bottom/Proof.md#5-fixed-dimension) with the shifted degrees, setting the pure empties to zero and inserting their full exterior product of size $P_0$ at the end. Independent single forms with two coprime entries and injective joint derivative exist because $P_1>k$ and the first two may be Fermat and a pure power. The indicated row, contraction and replacement pivot ranks still apply since the degree $s+1$ on singles is at least four.

After the $kf$ pair pivots use $P_0-g-p_*$ extra pure pairs, disjoint from the old residual. This number is nonnegative since $p_*\le P_{00}$ and $\nabla_0\ge g$. There is room since
$$
                    \binom k2\nabla_2\ge kf+P_0 .
$$
Indeed $\nabla_2\ge2P_2/3$, $P_2/P_0=(f+s+1)(f+s)/((s+2)(s+1))\ge4$ and $P_0\ge2f$. Check $k=2$ first and then increase $k$. The other copy requirements are $\nabla_1\ge k$, $k\nabla_0,k\nabla_2\ge f$, $\binom k2\nabla_1\ge k$ and $k\nabla_1\ge1$, all by the same dimension ratios.

All substitutions and clearings preserve defect by [the normalization calculation](../linear-sites/Slice.md#4-cost-and-homogeneity). Adding the extra pairs and restoring the full empty product gives defect exactly $J-b$. The resulting solutions contain $N$ vectors independent over the single matrix field by evaluation on the free chart, in one bidegree of cost $o(a)$. The space of solutions divisible by the full empty product is a torsion-free module on the singles since derivatives of these multipliers give omitted empties. In defect $J-b$ the remaining core degree equals $s+1$ times the remaining initial degree by (3) of the main argument. This gives precisely the common scalar character from the table.

Use a degree $\lfloor\epsilon a\rfloor$ of free single products and (I1) as in [the interior argument](../odd-support/Proof.md#3-proof-of-proposition-2). This gives $T\ge c N a^{kP_1-1-f^2-k^2}$ after imposing the labels. The gain follows since
$$
       k(P_1-P_{01}-k)\ge2P_1/3>f^2+\binom t2+3
$$
at $f\ge6$ by $P_1\ge\binom{f+3}4$. This proves the comparison in this case.

## 3. Even width and one shift

Here $p$ is even and $J=2h+o(a)$ with $h=\gamma_1$ and $h/a\to x\in(0,1)$. Split $U=\langle y\rangle\oplus Z$ after the first row and put $l=k-1\ge1$, $\zeta=(\gamma_2,\ldots,\gamma_k)$. On every commuting initial site the row size minus twice the indicator of $y$ is nonnegative. It vanishes only on the empty sites and the pairs $yZ$. The other sites already have total cost $o(a)$ or positive slack. Consequently the two families number $(1-x)a+o(a)$ and $xa+o(a)$ respectively, and all remaining costs are $o(a)$. In particular $l\le P_{02}$ by Cauchy on the pairs. The limiting $Z$ label is $\lim\zeta/a$. Both matrix blocks and the core complement therefore have the required positive moments in Section 1.

Use [the two-family source bound](../paired-sites/Proof.md#3-a-bound-on-the-source) with the auxiliary omitted. Record counts $n_p,n_q$ for the two families, and the bounded count $u$ of exterior initial singles. On the residual keep the $V,W$ types and total initial degree. For $l\ge2$ keep $y$ degree $h-n_q$ and allow the remaining $Z$ degree $z=|\zeta|-n_q$. For $l=1$ keep the whole two-row highest type $(h-n_q,\gamma_2-n_q)$ on $U$, possible since every pair multiplier acts by a determinant there. Take the maximum free dimension $N$ over occurring choices. Allowing a Weyl dimension loss as well gives
$$
                  S\le C N a^{P_{00}+lP_{02}+2+\binom t2}.
$$

Use [the paired normalization](../paired-sites/Slice.md) in the degrees $s,s+2$. Its hypotheses of a directional derivative of full rank on the empty form and $l$ independent pair rows hold. To check the copy counts in its Section 4 one needs
$$
       \nabla_1,\nabla_{-1}\ge f,\quad \nabla_0\ge1,\quad
          \nabla_2\ge l,\quad \binom l2\nabla_2\ge l\ \ (l\ge2) .
$$
These follow as in [the even interior](Even.md#1-the-interior) and from $l\le P_{02}\le P_2/3$. At $l=1$ omit the final inequality. Thus its normalization of $A,B,C$, then the initial and later additions, embeds all residual coordinates. The leading module at exact initial single count $u$ has $N$ vectors independent over the joint field of the two matrices, in one bidegree of cost $o(a)$. Indeed the earlier proof uses the fixed degree in its normalization through the displayed copy counts, through the translation ranks and through a bounded denominator cost per input letter. It does not require the two matrix counts to be equal. Take no auxiliary in that construction.

Here are the remaining label checks for the last row of the table. For $l\ge2$ the solution has imposed the replacements of $Z$ by $y$. The difference
$$
                      \deg_y-\deg_Z=h-|\zeta|
$$
is preserved by the prescribed normalization, as in [its degree calculation](../paired-sites/Slice.md#4-embedding-and-returning-to-polynomial-solutions). Explicitly the pivot inverse erases the old $Z$ degree $z$ and subtracts $z$ from the $y$ weight. Clearing adds the same amount to both. A pair multiplier then adds one to both. Hence filling $\zeta$ also fills the first row. When $l=1$ keep the subspace of two-row highest vectors with this same difference. It is stable under the core and $\mathrm{GL}(Z)$, and under the two matrices since the pairs multiply by the determinant. The two-row label after the clearing of width $L_q$ is $(h-n_q+L_q,\gamma_2-n_q+L_q)$.

At current site count $n'$ and $Z$ degree $v$ the initial row degree is $h-|\zeta|+2v$. The remaining core degree therefore equals
$$
                       s(b-n')+2(|\zeta|-v)
$$
by (3). Subtracting $(s+2)(|\zeta|-v)$ leaves a multiple of $s$, as required. Apply (I1) after using free products of degree $\lfloor\epsilon a\rfloor$ in each matrix. The target exponent beyond $N$ is at least $P_0+lP_2-2-f^2-l^2$. It exceeds the source exponent since
$$
          \nabla_0+l(\nabla_2-l)>4+f^2+\binom t2
$$
since $l\le P_2/3$ implies $l(\nabla_2-l)\ge P_2/3\ge\binom{f+4}5/3$ and $f\ge6$. This excludes the even equality case.

## 4. Shifts of two or more

We record why the [two-sided proof](../moment-padding/Proof.md#1-result) works also at $m'=2,3$ in the fixed-gap application of Section 4 of [the main argument](Proof.md#4-all-equality-cases). The shifted reference is $p'=b+m'$ odd, with $2\le m'<t$, $d'=m'+g\ge5$ and $f=t+g>d'$. We already have $\bar\delta_1<1$ and the deficit at $p'-1$ is linear. In the notation of that proof $I+D\le a+o(a)$ at $p'$. The [finite inequality](../odd-boundary/Proof.md#2-a-finite-inequality-at-any-odd-width) gives $I+D=a+o(a)$ at positive source. Its tail bounds and the linear deficit one below the width give the same two blocks, with at least two initial deficit letters. All site degrees in the two transpositions use $m'$ and $d'$ and retain the same nonnegative-degree convention.

There are two places to check the lower bound on $m'$.

1. In [the moment step](../moment-padding/Proof.md#3-paying-for-the-bottom-in-fixed-dimension), multiply by $g-1$ new variables by the norm-preserving inclusion alone. This requires no regularity and preserves the old and row moments with one additional unit core entry per step. The old smaller degree at the **last** step is $m'-1+g-1=d'-2\ge3$. Thus [the padding lemma](../moment-padding/Padding.md#1-statement) gives the full neighborhood required there. The rational box and residual bottom argument apply unchanged.
2. In [the fixed equations and interpolation](../moment-padding/Matrices.md#1-the-first-frame) the target degree of the first matrix is $d'-1\ge4$ with $f\ge6$ and $d'-1\le f-2$. For the four source copy counts of degrees $m'-2$ through $m'+1$, even the smallest old degree is nonnegative. All are at most a third of their target counterparts by the one-step binomial ratio on the **last** step. The pivot, exponent and reserved-list inequalities in Sections 1–3 there thus hold, including when there are only two deficit letters. Every unselected old monomial embeds by the same degree-$g$ multiplication.

No growing-dimension estimate enters this reduction. These checks give the fixed-gap conclusion needed at the shifted widths. $\square$
