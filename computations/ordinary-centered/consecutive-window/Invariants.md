# Taking row invariants before interpolation

This gives a direct comparison for the [three-short-row family](Barrier.md#1-a-positive-source-with-central-row-moment), even though the full moment map cannot be regular there. It works for a range of bottom lengths and also when there are only one or two short rows. We use the harmonic model and interpolation inputs of [the main proof](Proof.md).

## 1. Statement

Let $b=a+1$ be even and let $1\le t\le5$ be fixed. Put $p=b-2$, $f=t+1$ and
$$
          \lambda=\big((b+2)^x,(b-2)^{a-t-x},\delta_1,\ldots,\delta_t\big)
                         \vdash ab
$$
in decreasing order, allowing zero parts. Fix $0<\rho<1$ and suppose $x,\delta_1\le(1-\rho)a$. As before write $S,T$ for the ordinary multiplicities.

**Theorem 2.** For all sufficiently large $a$ there is a bound
$$
     \boxed{\qquad T\ge c\,a^{\binom{f+2}3-f(f-1)}\max(1,S),\qquad c>0.\qquad}
$$
The constant and onset depend only on $t,\rho$. The exponents for one through five bottom rows are $2,4,8,15,26$. In particular the family in [the obstruction](Barrier.md) has $T/S\ge c a^8$ eventually. In that case $Q=44,\xi=27$ in the computation below, giving $r_2=3v-15,r_3=18v-14$. The [four-row example](Proof.md#5-a-positive-family-at-the-full-exterior-power) also meets these hypotheses and the exponent here improves its direct lower bound to fifteen.

Write $\Delta=|\delta|$ and $\mu_v$ for the reverse $p$-complement of the bottom list padded to length $v=t,f$. The area identities are
$$
                    |\mu_t|=4x-2a,\qquad |\mu_f|=4x-b.                  \tag{1}
$$
In particular along any convergent subsequence of normalized parameters with $a\to\infty$ the limit $X$ of $x/a$ satisfies $1/2<X<1$ since $\delta_1/a\le1-\rho$. All limiting core entries are positive. The proof below gives uniform estimates on a tail of each such subsequence. If uniform constants failed one could take the normalized lower bound tending to zero along a sequence and extract a convergent subsequence, a contradiction.

## 2. One row group and no later letters

Use [the signed model](../sliding-window/Proof.md#3-the-model-and-the-tight-inequalities) at width $p$, with the excess transposed. There are no later alphabets. The initial row space $U$ has dimension four and its label is $(x^4)$, so the row type is $\det_U^x$. The source has shift $-2$, dimension $t$ and $a$ sites. The target has shift $-1$, dimension $f$ and $b$ sites. The initial generators of size $i$ use $\bigwedge^i U$ and their core powers have degrees $i-2$ and $i-1$ respectively. Omit negative degrees. Even sizes commute and odd sizes are exterior. The only remaining equations are the odd core contractions $B_U$.

On the source the commuting sectors are
$$
              \bigwedge^2 U,\qquad
              \operatorname{Sym}^2\mathbb C^t\otimes\det U .
$$
There are boundedly many exterior factors. Ignore the contractions and core type. For each count of exterior factors, the site count and row degree determine the two commuting counts uniquely, since the row degrees are two and four. The first commuting sector contributes at most a constant after imposing the row type together with the exterior factors. Indeed evaluation at one nondegenerate alternating two-form is injective on the space of determinant covariants with values in the fixed exterior coefficient space. The entire value on the open orbit of nondegenerate forms is determined by equivariance, and that orbit is dense. The second sector only shifts the determinant character and contributes its full symmetric power dimension. Thus, with $B_v=\binom{v+1}2$,
$$
                                S\le C a^{B_t-1}.                       \tag{2}
$$

## 3. One common solution on the target

Write $F=\mathbb C^f$. The exterior generators on the target are
$$
                    U,\qquad\operatorname{Sym}^2 F\otimes\bigwedge^3 U ,
$$
and the commuting generators are
$$
      F\otimes\bigwedge^2 U,\qquad
                   \operatorname{Sym}^3 F\otimes\det U .
$$
Take the product $\Theta$ of an ordered basis of **all** exterior entries. It uses $Q=4+4B_f$ sites. It transforms by $\det_F^{4(f+1)}\det_U^{1+3B_f}$, by the determinant of a tensor product and the weights on the second symmetric and third exterior powers. Apply the ordered product $\mathcal B$ of all $4f$ contractions. For every polynomial $A$ on the commuting generators,
$$
                  \mathcal B(\Theta A)
$$
is an actual solution since the contractions anticommute. The product of contractions transforms by $\det_F^{-4}\det_U^{-f}$. Thus this linear construction shifts the two labels of $A$ by determinant powers
$$
                         4f,\qquad \xi=1+3B_f-f                           \tag{3}
$$
respectively and shifts site count by $Q$.

The construction is injective. Project to order $Q-4f$ in the exterior factors. All derivatives must remove entries of $\Theta$, so the result is $A$ times the corresponding projection for $A=1$. This projection is nonzero. On the commuting linear sector take the form $\sum_i X_i A_i$ where all $A_i$ are nonsingular alternating two-forms on $U$. In the translation matrix on the size-three sites the $X_i^2$ coefficients of
$$
                     \Big(\sum_i X_i a_i\Big)\wedge\Big(\sum_i X_i A_i\Big)
$$
force every $a_i=0$ in the kernel. Thus a $4f$ minor is nonzero, as in [the full exterior power calculation](Lift.md#2-the-two-upper-endpoints). The projected coefficient is that minor up to sign on the complementary list. The ambient exterior algebra is free over the commuting polynomial ring, which proves injectivity.

## 4. Quadratic and cubic generators

Exterior multiplication pairs $\bigwedge^2 U$ with itself symmetrically into $\det U$. Its dual tensor, viewed as a copy of $\det U$ in $\operatorname{Sym}^2(\bigwedge^2 U)$, gives quadratic generators of type
$$
                          \operatorname{Sym}^2 F\otimes\det U
$$
inside the polynomial algebra of the first commuting sector. Equivalently these are the entries of the Gram matrix of $f$ alternating covectors under the six-dimensional symmetric pairing on $\bigwedge^2 U^*$, after choosing a volume. The entries are algebraically independent because $f\le6$. Every nonsingular complex symmetric $f$ by $f$ matrix is a Gram matrix for a nondegenerate pairing in dimension six, by diagonalization by congruence. This suffices by density. Cubic generators of type $\operatorname{Sym}^3 F\otimes\det U$ come directly from the other sector, with disjoint variables.

Use $r_2$ quadratic and $r_3$ cubic generators. Their site counts are respectively **two and one**, and both have row determinant exponent one. By (3) set
$$
             r_2=b-x-Q+\xi,\qquad r_3=2x-b+Q-2\xi .
$$
Then $2r_2+r_3=b-Q$, $r_2+r_3=x-\xi$ and the limits of $r_2/a,r_3/a$ are $1-X,2X-1$, both positive. Put $\nu=\mu_f-((4f)^f)$, subtracting $4f$ in each part. This is a partition for large $a$ and
$$
          |\nu|=2r_2+3r_3
$$
by $4\xi-Q=4f^2$ and (1). Thus $T$ is bounded below by the multiplicity of $\nu$ in
$$
          \operatorname{Sym}^{r_2}(\operatorname{Sym}^2 F)
                 \otimes\operatorname{Sym}^{r_3}(\operatorname{Sym}^3 F).
                                                                            \tag{4}
$$
No generation theorem for the full invariant ring is required.

## 5. Interpolating without the row group

Apply [regular moment interpolation](../odd-support/Interpolation.md) to the polynomial algebra on
$$
              W=(\operatorname{Sym}^2 F\otimes\mathbb C_1)
                                 \oplus\operatorname{Sym}^3 F
$$
for $\mathrm{GL}(F)\times\mathrm{GL}_1$, where the second group counts the quadratic generators. The label $(\nu,r_2)$ imposes exactly the counts in (4). We verify all representation-specific inputs of that argument.

**Regularity.** Let $M_i$ be the limiting diagonal core entries, with $\sum M_i=2s_2+3s_3$ for $s_j=\lim r_j/a>0$. Take sums of pure squares and pure cubes in the same orthonormal basis. Use squared coefficients $s_2 M_i/\sum M_i$ and $s_3 M_i/\sum M_i$ respectively, in unit monomial norms. Their moments are exactly $(M,s_2)$, since no two distinct pure powers in the same summand differ by a single replacement. Any infinitesimal core symmetry must kill the cubic. Its mixed monomials force all off-diagonal entries zero, then the pure cubes force the diagonal zero. The nonzero quadratic forces the other infinitesimal scalar zero. Hence the full moment derivative is onto. The squared norm at any moment is the sum of the two traces divided by three, as needed for rational rounding.

**Finite symmetries.** For a finite-order nonscalar core with conjugacy class dimension $D_F$, the [ordered-pair count](../fixed-window/Cubic.md#2-avoiding-finite-symmetries) gives loss at least $D_F/2$ in any quadratic eigenspace and strictly more than $fD_F/6$ in any cubic eigenspace. The proof of the latter bound uses only the ordered pairs and a repeated-letter monomial missed by the cubic eigenspace. For $f\ge3$ the two losses together exceed $D_F$. At $f=2$ two eigenletters of different eigenvalues give at least one missed square-degree monomial and two missed cubic monomials by pairing consecutive powers, again exceeding $D_F=2$. This allows the independent scalar on the quadratic sector. The countable avoidance argument therefore applies. With both sectors nonzero the remaining scalar stabilizer is the finite kernel
$$
                  \{(z I_F,z^{-2}):z^3=1\}.
$$
It acts trivially on $(\nu,r_2)$ by the degree identity above.

**Counting.** Use the polynomial ring itself as the module. Take the product of the full polynomial pieces of degree $\lfloor\epsilon a\rfloor$ on the two summands for sufficiently small fixed $\epsilon>0$. Its dimension is bounded below by a positive constant times $a^{B_f+\binom{f+2}3-2}$. The extension, rounding and highest-vector evaluation in [Sections 2–4 of interpolation](../odd-support/Interpolation.md#2-a-point-for-evaluating-polynomials) use exactly the regularity, norm identity and finite kernel just verified. In the final Cauchy count the $\mathrm{GL}_1$ degree is fixed. The sum of squared dimensions of core types in one degree $n=O(a)$ is at most $\binom{n+f^2-1}{f^2-1}$ by matrix Cauchy, as in [the sharpened count](../adjacent-window/Proof.md#3-exact-labels). We get
$$
                    T\ge c' a^{B_f+\binom{f+2}3-2-(f^2-1)} .
$$
Subtracting the exponent $B_t-1$ of (2) gives $\binom{f+2}3-f(f-1)$. This proves Theorem 2. $\square$
