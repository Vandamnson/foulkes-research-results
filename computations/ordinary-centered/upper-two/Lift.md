# Keeping the alternating row representation through the equations

Use [the signed model in the reduction](Proof.md#2-reduction-and-the-odd-case), at even $b$, with $k=2n\ge4$, $p=b-k+2$, $b=a+1$. Write $D=\det U$ and $B=\bigwedge^{k-2}U$. Denote by $P,C$ the pure commuting Pfaffian coefficients and the pure cubic sector of [the frame construction](Interpolation.md). The target shift is $3-k$.

## 1. The residual space and the list

For fixed $s,y,e$ take as input the free residual with $s$ sites containing later letters, of total initial row degree $y$ on these $s$ sites, with the given highest types on $V,W$. Include also $e$ pure old exterior entries from $T_0\otimes\bigwedge^{k-1}U$. Retain its full $U$ action. Denote this space by $R_{s,y,e}$. The input cost in sites and letters is $O(1+H+E)$, with $e$ bounded and $s\le H+E$. We have not imposed the core label or the harmonic equations on these inputs.

Choose a basis of the core in one of two ways. In the **frame case** $f=2$ or $n=2$ use [the polynomial frame](Interpolation.md#3-a-frame-made-from-the-two-sectors). In the **fixed case** use an ordinary fixed basis, including at $f=n=3$. Work over the field of the pure commuting variables for coordinate changes. A generator written at a particular core monomial uses the chosen basis in all its core positions. Within each site type this is an invertible linear change of coordinates over that field. In particular exterior coordinates still freely generate an exterior algebra. The preliminary operators below kill every pure commuting variable, so they treat the basis as constant.

The pure exterior generators on the target have size $k-3$ and core degree zero, or size $k-1$ and core degree two. Reserve the following list:

* all entries of size $k-3$,
* the $f$ copies of $\bigwedge^{k-1}U$ on the square core monomials.

The length is $Q=\binom k3+fk$. The remaining $\binom f2$ mixed quadratic copies include room for the $t=f-1$ old exterior copies. Use any $t$ of them for the old exterior factors, consistently on all row indices.

On the pure commuting sectors use dual form notation
$$
                A(X)=\sum_i X_i A_i,\qquad C(X),
$$
where $A_i$ are alternating $(k-2)$-forms and $C$ has degree three with values in the top row exterior line. Require the following conditions in the chosen basis:

1. Every $\alpha\mapsto\alpha\wedge A_i$ from $U^*$ to $\bigwedge^{k-1}U^*$ is invertible. Under volume duality this is nonsingularity of a skew matrix.
2. Each pure cube coefficient of $C$ is nonzero, and the matrix of square coefficients of its $f$ first derivatives is invertible.

These are nonempty open conditions for a fixed basis, taking nonsingular skew matrices and a sum of pure cubes. In the frame case choose a point satisfying them in a fixed basis where the frame is also invertible. Take a constant change on the frame to match that basis at the point. This makes the same conditions generically valid in the moving frame. In either case the inverted scalar determinants are functions of $P,C$. For condition 1 the determinant is the square of the corresponding Pfaffian up to a nonzero constant.

## 2. The preliminary equations

Work modulo the ideal of the reserved list. Impose all the equations except the $kf$ final odd contractions $B_U$ of core against initial rows. As in [the simultaneous normalization](../consecutive-window/Lift.md#3-solving-and-restoring-the-equations), use the following pivots. Superscripts on $U$ denote exterior size. Each entry is repeated for every copy of the indicated later indices.

| Operation | Generator | Core coordinates used |
| --- | --- | --- |
| $D_V$ replacing $V$ by $U$ | $VU^{k-1}$ | first cube, all initial subsets |
| $B_V$ contracting the core with $V$ | $VU^k$ | all pure fourth powers |
| $A_W$ replacing $W$ by core | $WU^k$ | all squares |
| $C_{W,U}$ contracting $W$ with $U$ | $WU^{k-1}$ | first linear coordinate, all initial subsets |
| $C_{W,V}$ contracting $W$ with $V$ | $WVU^k$ | first cube |

For the additions the translation matrix is contraction into the first nonzero volume coefficient. It is invertible. The only other potentially nonzero preliminary changes there are $B_V$ terms on the first square, in the reserved ideal. Subtract the solved combinations of $U$ from the later letters everywhere. The coefficients are killed by the other preliminary operators in the quotient, and the two $C$ blocks together are stable under this row change.

The next ranks are $f$ by multiplying $C$ by a linear form, $f$ by the square coefficients of the first derivatives, $k$ by wedging with $A_1$, and one by the first cube coefficient. The $C_{W,U}$ changes of the third pivots are reserved squares. Use the current values when normalizing the last two systems. Previous pivots stay zero at later steps. Thus the [ordered substitutions](../linear-sites/Slice.md#3-solving-the-equations) give unique normalization. Contractions are odd, with independent exterior parameters, and commuting replacements past core contractions introduces only the included central contractions. This gives preliminary solutions by pullback from free entries on the normalized locus.

Every pivot uses a whole row representation for each selected core monomial. The pivot equations are stable under $\mathrm{GL}(U)$ and both later groups. Uniqueness gives equivariance of the pullback under those groups. In the frame case the pivotal zero conditions are also preserved by core changes, since after the substitution each core letter contributes the same determinant character. The operator system transforms into itself, hence pullback preserves the core character of a product of the normalized coordinates. This argument uses the frame only for the preliminary equations.

## 3. Embedding and clearing

For each fixed alphabet type with target core degree $q$ the old degree was $q-1$ in $f-1$ letters. The difference of the core dimensions is positive, equals $f-1$ at one, and is at least $f$ for $q\ge2$. Indeed the old monomials inject into those involving the last letter exactly once, leaving all monomials without that letter and all involving it at least twice. At two the difference is $(f^2-f+2)/2\ge f$ and the differences increase. Thus the five selections above, removing respectively $1,f,f,1,1$ whole copies, leave room at degrees $3,4,2,1,3$. Embed the old generators into the remaining copies, identically on row and later indices. At other types use multiplication by one fixed basis letter within the site. This preserves the initial degree, the later actions, site count and parity.

Pull back, including the chosen mixed exterior copies. Clear the preliminary denominators by common homogeneous powers of the nonzero minors. Each clearing polynomial has a row determinant character. In the frame case it also has a core determinant character. More explicitly the only pure coefficients required are evaluations of $C$ in the basis, minors of its derivatives and Pfaffians of the skew matrix at the first basis vector. These belong to the polynomial algebra of $P,C$ in both cases. The normalized zero conditions are homogeneous for site count and all scalar alphabet degrees. Clearing adds fixed shifts for each residual space. In the frame case the extra counts contributed by basis substitutions before clearing are fixed too, since the number of normalized core letters on the embedded sites is
$$
                    (3-k)(s+e)+y+(k-1)e+H-E .
$$
The moves solving the equations preserve the original degrees of each input, with their parameters taking the compensating degrees. All added degrees are $O(1+H+E)$, including site count. Indeed the pivot systems have fixed sizes and boundedly many stages, with the same inverses used on every later copy. Each row substitution needs bounded denominator degree per letter, and the remaining expansions lower alphabet degree. The basis itself has fixed polynomial degrees. Common powers of the finitely many minors linear in total input cost thus suffice. No clearing is needed for the large factors to be inserted in Section 4.

For an explicit check of these shifts, take the frame of bidegree $(u,v)$ and determinant exponent $d_*$ from [the frame lemma](Interpolation.md#3-a-frame-made-from-the-two-sectors). Let $\alpha,\beta$ count the $P,C$ factors in the homogeneous clearing polynomial **before** inserting the basis into those factors. Include the letters on the reserved entries. The number of frame columns used and total pure coefficient degrees from frame and clearing are
$$
 \begin{aligned}
   M&=(3-k)(s+e)+y+(k-1)e+H-E+2fk+n\alpha+3\beta,\\
   U_0&=uM+\alpha,\qquad V_0=vM+\beta .
 \end{aligned}
$$
In particular clearing on a moving basis also uses frame columns. After the last contractions below the shifts exclusive of the large multipliers are
$$
 \begin{aligned}
      b_0&=s+e+Q+nU_0+V_0,\\
      \chi&=\binom{k-1}3+f(k-1)-f+(n-1)U_0+V_0,\qquad
      m=d_* M-k .
 \end{aligned}
$$
They obey $fm=(3-k)b_0+y+(k-1)e+k\chi+H-E$ by (F).

## 4. The last contractions and independence

Multiply by the product of the whole reserved list. This kills errors in its ideal, since the preliminary operators kill the entries of the list. Exterior order means the total number of pure exterior factors, including both sizes. The resulting preliminary solutions have order at least $Q+e$, since the $e$ inserted pure mixed factors are themselves fixed by the preliminary operators. We may now multiply by arbitrary polynomials on the commuting initial generators, also killed by these operators.

Apply the ordered product of all $kf$ contractions $B_U$. This gives genuine solutions. Indeed these operators anticommute, and commuting earlier equations through the product yields only the earlier contractions as in [the leading module proof](../two-sided-window/Lift.md#1-the-last-contractions). Their product shifts the core and row labels by $\det_F^{-k}D^{-f}$. The reserved product has row character $D^{\binom{k-1}3+f(k-1)}$ before including any frame factors. These are fixed shifts.

Project to order $Q+e-kf$. Every derivative must remove a pure exterior factor, since no one derivative lowers order by more than one. In particular it cannot differentiate a moving basis coefficient, a clearing factor or an inserted commuting polynomial. Those derivatives would increase order or give zero. Over the pure commuting field, use the chosen basis to extract the component containing the full size-$(k-3)$ list and **no** square entries. All last derivatives must then remove precisely the square entries. On that list their matrix up to invertible changes is the square part of
$$
                      a(X)\longmapsto a(X)\wedge A(X)
$$
for a row covector with linear coefficients. Its determinant is nonzero by condition 1. Terms with additional pure exterior entries before differentiation have order too high. On setting the preliminary pivots to zero, the pullback is the identity on the embedded residual. We have recovered the input in the free residual and mixed coordinates times a common nonzero scalar and the inserted polynomial.

Here are the two uses of this test.

* In the frame case, take an input from $H_\omega\otimes R_{s,y,e}$ and insert its first factor by [polarization](Alternating.md#3-independent-harmonic-factors) with a variable in $\operatorname{Sym}^z F$. Use arbitrary further multipliers in the $P,C$ algebra. For fixed $s,y,e$ choose the same clearing and embedding throughout. The test above and (A) of that proof give injectivity on the whole direct sum over $\omega$, with these multipliers. Indeed take coefficients of the independent embedded residual monomials in the chosen basis over the commuting field. After cancelling the common nonzero scalar the required independence is exactly (A). Inputs with different $s,y$ are separated by the counts of recovered nonpure sites and their initial degrees. We keep $e$ fixed. Thus all these maps can be added directly. They intertwine the row and later actions and, up to a common determinant twist for fixed $s,y,e$, the core action on the polarized factors and multipliers. Equivariance is asserted for the actual solutions, before the coefficient test.
* In the fixed case we can instead insert $H_\omega$ at just the first core coordinate. Its evaluation there is independent over the $P,C$ field. Indeed on any orbit under $\mathrm{SL}(U)$ with $A_1$ nonsingular the restriction has no kernel by irreducibility and the nonvanishing of a proper Pfaffian product on some nondegenerate matrix. The $P,C$ coefficients are fixed on that orbit and have dense range. For fixed $s,y,e,\omega$ this proves field independence also in this case. The projected space for **all** preliminary solutions of order at least $Q+e$ is a torsion-free module over the pure commuting ring with equivariant lifts in fixed degrees, by the same order argument. This space is independent of the fixed choice of pivots.

In particular, in the frame case the combined construction exclusive of the $H_\omega$ factor and the additional $P,C$ multipliers sends $R_{s,y,e}$ to solutions up to shifts $D^\chi\det_F^m$ and uses $b_0$ sites, with $|\chi|+|m|+b_0=O(1+H+E)$. In the fixed case the row shift and count still hold and the core degree has the same cost bound. The basis shifts, clearing and exterior product all occur once per residual input, irrespective of the size of the additional multipliers. $\square$
