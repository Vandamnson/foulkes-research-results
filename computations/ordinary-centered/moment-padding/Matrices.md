# The matrix estimates at the shifted degrees

Companion to [the main proof](Proof.md). Use $4\le m<t$, $g\ge1$, $d=m+g$, $f=t+g$, $s=d-1$, so $f\ge6$, $4\le s\le f-2$. The two matrices have $k\ge2$ and $h\ge0$ rows, of form degrees $s,s+2$. This note verifies the changes to [fixed normalization](../odd-dual/Fixed.md) and [the growing argument](../odd-dual/Growing.md), including a separate construction for $(k,h)=(2,0)$ in fixed dimension.

## 1. The first frame

In fixed dimension we need [Plücker interpolation (I1) and (I2)](../odd-bottom/Interpolation.md#1-fixed-dimension) for $k$ forms of degree $s$ in $f$ variables. Use
$$
                 N_0=P_f=\binom{f+s-1}s,\qquad
                         k\le P_t\le N_0/3.
$$
Indeed for the change $(v,u)\mapsto(v-1,u-1)$ in dimension and degree the dimension ratio is $(v-1)u/((v+u-1)(v+u-2))\le1/3$ here, by $4(v-1)u\le(v+u-1)^2$. This also gives $G_t,A_t,Q_t$ at most one third of their target counterparts.

For the balanced $k$-plane start with the Fermat form. Add entire full cyclic orbits of monomials avoiding the pure powers and every $X_i^{s-1}X_j$. For the remainder use orthonormal Fourier vectors on the reserved full orbit of $X_1^{s-2}X_2^2$. No two different members of this orbit are related by a single letter replacement. There is room since the number of short-period monomials is at most $N_0/3$ by [the symmetric power count](../odd-bottom/Planes.md#2-balanced-planes-in-symmetric-powers), and $f^2+f\le N_0/3$ starting at $f=6,s=4$. Each complete orbit and each chosen Fourier vector has scalar compressed trace, and the Fermat form forces zero infinitesimal projective stabilizer in the special linear group as in the cited interpolation argument.

The fixed locus of a nonscalar finite-order element has codimension at least the number of dimensions outside its largest eigenspace, by [the Grassmannian bound](../all-pairs/Orbit.md#1-a-choice-of-point). Varying exponents in two letters with different eigenvalues gives the lower bound
$$
 \sum_{i=0}^s\binom{s-i+f-3}{f-3}\lfloor(i+1)/2\rfloor
    \ \ge\ \binom f3+\binom{f-1}2+2(f-2)+2>f^2-f
$$
by using degree four, starting at $f=6$. Thus the perturbation and balancing in the interpolation proof give a plane with closed affine Plücker orbit and only central projective stabilizer. Require the directional rank (F1) of [the fixed chart](../odd-dual/Fixed.md#1-free-coordinates-on-a-chart) there too. It is open and invariant and the Fermat and cyclic pair there witnesses nonemptiness at all $s\ge4$.

For clarity, the affine stabilizer is now $\mu_{\gcd(f,sk)}$. In (I1) the congruence for width $l$ and coefficient degree $e_F$ is $f\mid e_F+skl$. This implies $\gcd(f,sk)\mid e_F$. Thus in the descent proof take products of $\gcd(f,sk)$ matrix entries, and the invariant widths nonzero at this plane generate $(f/\gcd(f,sk))\mathbb Z$. This gives the same interpolation at width at least $C_{f,s,k}(1+e_F)$ and the same lower bound $c y^{k(P_f-k)-(f^2-1)}$ for invariants at large widths $y$ divisible by $f$. The proper-height invariant rectangles on either matrix are supplied by [balanced planes](../odd-bottom/Planes.md#2-balanced-planes-in-symmetric-powers).

## 2. Fixed normalization

Write $\nabla X=X_f-X_t$ for each of the four dimensions. We have
$$
      \nabla G\ge 5f,\qquad
      \nabla A\ge 3f+g,\qquad
      \nabla P\ge k,\qquad \nabla Q\ge h .
$$
For the first two use $2G_f/3\ge(2/3)\binom{f+2}3$ and $2A_f/3\ge(2/3)\binom{f+4}5$ at $f\ge6$. Thus, in particular,
$$
       \binom k2\nabla G\ge kf+1,\qquad k\nabla G,\ k\nabla A\ge f,
          \qquad \binom k2\nabla P\ge k+1,\qquad k\nabla P\ge1 .
$$

**At least three initial letters.** Use the [fixed two-matrix chart](../odd-dual/Fixed.md#1-free-coordinates-on-a-chart) with the frame of Section 1, a full rank frame on the second matrix if present, and the full empty product. The translation systems of that chart involve differentiation of forms of degree $s$, multiplication by a linear form, and pairs of independent rows. All the pivot ranks there hold at $k=2$ as well. The displayed inequalities leave the source copies, an extra $ZZ$ pair and an extra $UZZ$ triple per $U$ letter when present. Other old components embed by multiplication within the site by a fixed monomial of degree $g$.

Add defect $A_f-g-p_0\ge0$ in this chart. Use powers of one free commuting $ZZZ$ triple for its even part when $k\ge3$. At $k=2$ use one free commuting $UZZ$ triple instead. The inequalities included its central pivots. Use the extra $ZZ$ pair for the odd remainder. The factors have no later letters, and multiplication acts injectively in the free chart with the extra exterior coordinate unused in the source. Pull back and clear by the two initial minors, including the factors for the normalized frames as in the cited chart. The full empty product restores the equations, and the defect is $I+D-b$.

**Two deficit letters alone.** Here $(k,h)=(2,0)$ and the source has recorded its $p_2\le G_t$ pure pairs. There is no commuting triple on the two letters. We impose all equations except $A_Z$ first. These preliminary equations are $A_W,B_V,C_{Z,V},C_{W,V},D_W$. They kill every pure empty, every $ZZ$ pair and every initial single.

Reserve $Q=5f+p_2$ different $ZZ$ coordinates including the $2f$ pivots of (F1). This is possible by $\nabla G\ge5f$. Reserve
$$
                        T_0=3f+g+p_0
$$
different empty coordinates as follows.

* For subtracting the two first rows from later $W$ singles choose two monomial pivot columns invertible at the frame. Include all their products with one core letter among the empty coordinates, at most $2f$.
* For $B_V$ choose $f$ translating $VZ$ pivot positions per later letter, the same core and $Z$ choices for each letter. Their rank is $f$ by multiplication by a linear form against the two rows. Include their at most $f$ underlying core monomials among the empty coordinates.

Complete the empty list arbitrarily using $\nabla A\ge3f+g$. Work modulo just this empty list. Normalize the first matrix, subtract its rows at the later $W$ pivots, then impose the translations on $ZW,VZ,VZZ,VZW$ in that order as in [the fixed chart](../odd-dual/Fixed.md#1-free-coordinates-on-a-chart), omitting the $A_Z$ step. Here are the checks for the smaller ideal. The coefficients of the later subtraction use only the two selected pivot columns, so they are killed by $A_W$ modulo the list. The $VZ$ pivots are killed by $C_{Z,V}$ there as well. The $ZW$ pivots are unaffected by the contractions. The $VZZ$ pivots are unaffected by $C_{W,V}$. The final $VZW$ translations have the same rank one since some initial single is nonzero. Thus the ordered systems are triangular with the same invertible minors, including when earlier operations have changed later pivots. The commutator of $A_W,B_V$ lies in the imposed $C_{W,V}$ family. These facts give the same uniqueness of the normalized point, later equivariance and common clearing by initial minors. They do not require the unselected empties to vanish.

Embed the residual as before, using no pure empty or pure $ZZ$ variables in the free chart since both counts have been recorded. Multiply the cleared representatives by the two reserved exterior products. This kills the preliminary errors. Apply the ordered product of all $2f$ odd $A_Z$ and take the component with $Q-2f$ pure pairs and $T_0$ empties. The product gives solutions before projection. Indeed further $A_Z$ vanish, commuting $B_V$ through the product gives already imposed $C_{Z,V}$, and commuting $D_W$ gives $A_W$, also imposed. This projected space is a torsion-free module over $R$ with equivariant lifts as in [the leading module argument](../odd-dual/Growing.md#1-the-module). Every surviving differentiation must remove a pure pair, so the matrix factors pass through the projected product. The defect change is
$$
                     Q-T_0-2f=p_2-g-p_0
$$
as required.

At the frame extract the empty list and the complement in the pair list of the chosen $2f$ pivots. Only terms without any additional pure pairs or empties can contribute, since $2f$ is the maximum drop in pair count. The coefficient is the nonzero derivative minor times the original normalized-chart evaluation with all empties and pure pairs set to zero. This evaluation recovers the free residual since its coordinates use neither kind. The operator product transforms by a determinant character, as do the two exterior lists under changes on $Z$ because each $ZZ$ uses both rows. Thus we retain a common row character in this construction too.

In either case the normalizations, common clearings and additional factors have cost $O_{m,r,f}(M+1)=o(a)$ by the bounded systems and linear clearing estimate in the cited chart. Tensor by a nonzero vector of the small auxiliary $\mathbb S_\xi F$. This gives $N$ vectors of core degree $o(a)$, with common row characters of widths $o(a)$, independent at the two chosen frames jointly. In particular they are independent over the joint matrix field.

## 3. Completing the fixed labels

Use (6) and (9) of [the main argument](Proof.md). Follow [the two-matrix interpolation](../odd-dual/Fixed.md#3-completing-the-labels), with second label $\theta$ after the bottom payment. More explicitly, when $h>0$ remove invariant rectangle powers in its differences after subtracting the common character width and reserving $\lfloor\epsilon a\rfloor$ in the last part. The remaining parts equal $\epsilon a+O_{m,r,f}(1)$. A basis on this highest type has at least $c_\epsilon a^{h(Q_f-h)}$ elements by matrix Cauchy and Weyl dimension. Multiplying by this basis and the removed powers costs at most $O_{m,r,f}(\epsilon a)+o(a)$ in core spread. The resulting vectors are independent at the first frame as polynomials on the second matrix. Indeed the original vectors there were independent over the second field by their joint evaluation. At $h=0$ use just the identity.

Now complete $\chi$ on the first matrix. Remove invariant multiples of widths divisible by $f$ in the proper-height differences and use minors nonzero at the first frame for their bounded remainders. Reserve the largest multiple of $f$ below $\chi_k/2$ for the independent invariant rectangles. Interpolate in the remaining width after subtracting the common first character. Equation (9) gives the central congruence, since all widths still reserved are divisible by $f$. Subtract the smallest core parts on each summand, leaving degrees $O_{m,r,f}(\epsilon a)+o(a)$. By Section 1 the width suffices for small enough fixed $\epsilon$. Prescribing the values at the first frame preserves independence there, hence independence over the first field. Inserting the reserved invariant basis and the other invariant powers proves (10) of the main argument after restoring the bottom.

For the gain over (5) use $h(Q_f-h-Q_t+1)\ge0$ and
$$
 k(P_f-k-P_t+1)\ge 2(P_f/3+1)> f^2+2+\binom t2 .
$$
The latter follows from $P_f\ge\binom{f+3}4$ at $f\ge6$ and $t<f$.

## 4. Growing dimension

Use [the growing construction](../odd-dual/Growing.md) with $s=f+(m-t)-1$ and core dimension $f$. Here $k\ge2$ and $h\ge0$ are fixed. We detail the parameter and rank checks.

* Formula (G1) is unchanged. The preliminary equations kill both matrix rings. On the central kernel the $kf+hf$ last odd operators anticommute. The leading projection keeps the minimum pair count and the prescribed empty count. Thus its torsion-free module and lifting statements apply.
* In (G2) the $ZZ$ monomial degrees are $s-1$ and the $UZ$ degrees are $s+1$. With $Q=\binom k2 f+3f(f-1)+hkf^2$ the empty list of size $Q-(k+h)f+g+p_0-p_2$ contains at least $f^2$ entries eventually even at $k=2,h=0$. The available monomials of degree $s+1$ and support at most two number $f+s\binom f2$. Under $C_{Z,U}$ a mixed pair can go to the corresponding reserved empty, so the joint exterior product is killed and the list ideal is stable as in the [corrected list argument](../odd-dual/Growing.md#2-reserved-exterior-products-and-the-frames). The input still omits pure pairs. Thus the lists and last operations change defect by $p_2-g-p_0$.
* The frame (G4) uses mixed entries only in the second row. Its extra $f$ columns on the pair of the first two rows detect the $f$ missing derivatives of the first directions at every $k\ge2$. The other columns have the same Vandermonde evaluations on pure powers. The central $C_{Z,Y}$ pivots in Section 3 of that argument use the $k-1$ pairs with the first row and one more column at the pair of the first two rows. At $k=2$ these are the same pair at two consecutive directions, with nonzero determinant by the two distinct second-row values. All bounds on inverses are still polynomial in $f$.
* The corrections for $V,W$ use $s$ core positions per added single and $f$ slots per alternating column, with $s/f\to1$. In particular the paired alternations leave local unchanged columns after the exchanged and marked columns. They cost $O(L+f)$ new sites. All single and mixed pivots use the same degrees $s,s+2$ or the adjacent pair and triple degrees as in the cited construction. The extra-letter product on each old site still has degree $g=f-t$. The test excluding small supports applies since $g>f/4$ eventually. The bounded change of $s-f$ leaves the estimates in (G5) unchanged. In particular the column degrees are $(s-1)L'+b_l+s e_l+(s+2)j_l$ with the same bounded variation on the clearing counts, polynomial determinant cost and $s/f\to1$. The two projections therefore give spread and initial row degrees $O_{m,r,k,h}(M+f^C)=o(a)$ for a fixed $C$.

This supplies the claimed $N$ independent vectors in the leading module. Including the remaining auxiliary adds $o(a)$ to the spread. The completion in growing dimension is in [Section 5](Proof.md#5-finishing-the-comparison).
