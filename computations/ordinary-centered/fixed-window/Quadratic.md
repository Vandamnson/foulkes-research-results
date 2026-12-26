# The last step from quadrics and the comparison at shift two

Keep $p=b+m=a+s$, $f=t+g$ from [the main proof](Proof.md). Here $s=2$, $m=0$ or $1$, and $f\ge4$. Use $P_i,P_{0i},\nabla_i$ as in [the even argument](Even.md). We give the details for both parities, including $f=4$. The sole additional equality case is treated in [Two.md](Two.md).

## 1. The padding lemma for old degree two

In the [padding lemma](../moment-padding/Padding.md#1-statement) one may allow every old degree $q_j\ge2$. We prove this for total row dimension at least two. With just a single row the assertion follows by the [pure-power construction](Cubic.md#1-separating-the-degree-zero-row-sector) since the new degree is at least three.

Use the notation and transverse space $L$ of [Sections 2–3 of that proof](../moment-padding/Padding.md#2-a-criterion-at-a-vector-with-symmetries). The dimension estimate (P3) was a sufficient way of finding a vector $w\in L$ with a nonzero strictly negative component for every nonzero Hermitian stabilizer direction $H$. We give a direct modification of this choice.

Normalize the stabilizer action to fix $y$ as there and denote the smallest old core value by $c$. If $c\le0$, the proof of (P3) there is unchanged. In detail, for every negative root the old matrix entry $x_i\partial_j$ with that character gives the nonzero vector $x_l x_i\partial_j\phi$ with $x_l$ of value $c$. Distinct roots give independent directions strictly below the discarded weights in layer zero. For $c<0$ one more direction comes from $x_l\phi$ with separate nonconstant row coefficients modulo that discarded space. For $c=0$ some row has strictly positive old weight and gives a further negative direction on a pure power of $y$. These arguments use $q_j+1\ge3$. Thus the measure-zero exclusion there still works for all these $H$. In partitioning by finitely many sign patterns include the signs of the old core values as well.

For $c>0$, every old row weight is strictly positive, since every old form has positive degree and the row supports are full. The entire subspace
$$
                   L_*=\bigoplus_j \mathbb C y^{q_j+1}\otimes L_j
$$
lies in $L$. Infinitesimal orbit directions have $y$-degree at most two. This subspace is invariant under the connected compact stabilizer and is strictly **negative** on every such $H$, since the row values are the negatives of the old weights. Hence it suffices to avoid the single proper subspace $L_*^\perp$ within $L$. We may do this at the same time as avoiding the measure-zero sets for $c\le0$.

This supplies $w$ in all cases. The minimum and implicit function arguments of the cited Section 2 now apply verbatim. In particular the conclusion is regularity at the exact moment. No estimate of the number of roots for $c>0$ is required.

## 2. The even matrices

If there are no long columns, the source moment on the single old degree-$m$ form has rank at most one because $m\le1$. It cannot equal the positive definite moment in dimension $t\ge2$ forced by the bottom complement. This uses the containment argument of [the even comparison](Even.md#2-no-long-columns) before taking any free bound.

Otherwise some positive even row degree occurs, both in the interior and in the case with empty and pair matrices. Keep the full row densities of the separate supports as in [the cubic argument](Cubic.md#1-separating-the-degree-zero-row-sector). For every positive row degree use that argument unchanged. Indeed the corresponding new core degrees are at least four. The infinitesimal core action stabilizing these sectors, allowing their row changes, is scalar on the sum $D$ of their core supports since they share the new variable space.

If there is a nonzero empty component, realize its padded moment by a sum of pure squares with the prescribed coefficients as in the cubic argument, with denominator two. Its support is the new variable space and at most one extra old line, since the original degree is zero or one. A joint unitary stabilizer preserves the empty support. Its infinitesimal core action is already scalar on the new variable space, so it preserves the extra line if present. The square of a new variable and the square on that line must acquire the same scalar, forcing the same infinitesimal value on both. This argument allows repeated eigenvalues, using an eigenbasis containing the new directions for the chosen sum of squares. All supports together span $F$. Thus the common scalar is again the only infinitesimal stabilizer for these enlarged row groups.

For the full even representation apply [the negative-weight argument](../odd-support/Geometry.md#3-counting-the-symmetries) after this step. The nonempty sectors have $\nabla_i\ge8$. At $i=0$ the bound is $\nabla_0\ge7$. The only possible loss from eight copies is therefore one direction, at the empty set. In the notation of that argument, at $D_-$ negative sets the estimate $8D_--1>7D_-$ suffices for $D_-\ge2$. If just the empty set is negative, no root can be charged to it by a single replacement $E_{ij}$ since a replacement preserves size and kills the empty set. Thus the first term of the bound (G2) vanishes and the bound is $6D_-$, enough. In the two-matrix case forget the empty row group as in [the edge proof](Edges.md#1-interpolating-on-one-or-two-matrices).

## 3. The odd matrices

In the odd interior all new degrees are at least three. Apply Section 1 on the last step with the separate row support spaces, retaining the old core jointly. This gives the scalar conclusion needed in [the geometric lemma](../odd-support/Geometry.md#2-retaining-the-row-supports). All odd $\nabla_i$ are at least eight. In the single matrix case of [the edge proof](Edges.md#2-odd-width-and-no-shift) use Section 1 with a single block of $k\ge2$ rows.

## 4. Finite symmetries

For a finite-order nonscalar transformation on $F$, an eigenspace misses at least
$$
            B_3=\binom{f-1}2+(f-2)+2,\qquad
            B_4=\binom f3+\binom{f-1}2+2(f-2)+2
$$
dimensions in degrees three and four respectively, by the [two-letter strings](../moment-padding/Matrices.md#1-the-first-frame). These bounds are nondecreasing with degree, and $B_4>f^2-f$ for $f\ge4$. Thus in the even two-matrix case use the [Grassmannian bound](../all-pairs/Orbit.md#1-a-choice-of-point) on the pair matrix of degree four, since $1\le l\le P_{02}<P_2$. Full rank and a nonzero empty form leave exactly the scalar kernel of [the table](Edges.md#1-interpolating-on-one-or-two-matrices).

For the single cubic matrix at $f\ge6$ use the stronger [cubic count](Cubic.md#2-avoiding-finite-symmetries) followed by the Grassmannian bound. At $f=4,5$ we have $2\le k\le\binom f2$. For eigenspace dimensions $b_j$ in the cubic space of dimension $P_1$ and invariant plane dimensions $k_j$ summing to $k$, the fixed locus has codimension
$$
      \sum_j k_j(P_1-b_j)-k^2+\sum_j k_j^2\ \ge\ k(B_3-k+1).
$$
The right side is at least $f^2-f$ at both endpoints of the stated interval and hence throughout by concavity. Equality in the inequality would require $k$ different eigenspaces of dimension $P_1-B_3$, impossible since $2(P_1-B_3)>P_1$. Thus the codimension beats the conjugacy class dimension.

For the full parity representations in [the interpolation argument](../odd-support/Interpolation.md#2-a-point-for-evaluating-polynomials), a nonscalar core misses at least $B_4\binom k2$ in the even case or $kB_3+B_4\binom k3$ in the odd case. These exceed $f^2-f+k^2-k$ for $f\ge4,k\ge3$ by substitution and successive differences. For scalar core and nonscalar row use the same paired eigenvectors as there, with lower bounds $\binom{f+3}4(k-2+\binom{k-2}3)$ and $\binom{f+2}3(1+\binom{k-2}2)$ respectively. Both exceed $k^2-k$. This verifies the finite-symmetry step in every application here.

## 5. Equations and gains

The even constructions of [the interior](Even.md#1-the-interior) and [the first equality](Edges.md#3-even-width-and-one-shift) now use a nondegenerate quadratic empty form. Its directional derivative is invertible. At $m=1$ set to zero the source coordinates with one deficit letter and no row letter **before bounding the source dimension**. Indeed such a coordinate $[w]$ translates by any chosen nonzero pure empty coordinate $[x]$ under the corresponding replacement. Invert $[x]$ and substitute $w\mapsto w-([w]/[x])x$ simultaneously. Restriction to zero is injective on solutions and preserves later highest types and the initial row action, as in [the original restriction](../paired-sites/Proof.md#3-a-bound-on-the-source). Use the unmodified source for the separate argument giving the limiting moments. At $m=0$ these coordinates are absent anyway. Thus there is room for all $f$ one-deficit pivots on the target side of dimension $P_{-1}=f$. All other copy inequalities are unchanged since $P_{0i}\le P_i/3$ for $i\ge0$. For the even interior the pair gain is at least
$$
                \tfrac23\binom{f+3}4\binom k2
                   >3+\lfloor k/2\rfloor+f^2+k^2+\binom t2 .
$$
For the first equality the gain before losses is $\nabla_0+l(\nabla_2-l)$. Since $1\le l\le P_{02}\le P_2/3$ it is at least $\nabla_0+\nabla_2-1$ by concavity on this range. In fact the increment over $l=1$ is $(l-1)(\nabla_2-l-1)\ge0$. Hence the gain exceeds $4+f^2+\binom t2$ already at $f=4$, where $\nabla_0\ge7$, $\nabla_2\ge25$.

For the odd interior use [the lift with triples](../odd-support/Lift.md). The coprime singles may be cubics, and the other ranks there require only injective joint directional derivative and the alternating three-forms. For the list and copy bounds use $P_0=\binom{f+1}2$, $P_2=\binom{f+3}4$, $\nabla_i\ge2P_i/3$ for $i\ge0$. The triple gain is at least
$$
               \tfrac23\binom{f+4}5\binom k3
                  > f^2+k^2+\lceil k/2\rceil+2+\binom t2 .
$$
At $f=4,k=3$ the two sides of the strict inequality are $112/3$ and at most $32$. The other values follow by binomial ratios.

At the [odd equality without shift](Edges.md#2-odd-width-and-no-shift), independent cubic singles with the same first two properties exist. The pair reserve satisfies $\binom k2\nabla_2\ge kf+P_0$, since $\nabla_2\ge2\binom{f+3}4/3\ge2f+P_0$ for $f\ge4$. The empty and other copy counts follow from the same one-step ratios. Use the core type directly to bound the source by $C N a^{kP_{01}}$. Indeed for each monomial on the single matrix and each of the boundedly many exterior empty choices the residual count, later types and defect are determined. The target bound of the cited equality proof still applies with the scalar relation there, so the required strict inequality is
$$
          k(\nabla_1-k)>f^2+1,\qquad 2\le k\le P_{01}\le\binom f2 .
$$
The left side is at least $2(\binom{f+2}3-\binom f2-2)$ by monotonicity on this interval. This proves the claim for $f\ge4$. The constants of these estimates depend only on the fixed dimensions and limiting labels. $\square$
