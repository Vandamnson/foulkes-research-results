# A form and a tuple indexed by exterior pairs

Companion to the [ordinary comparison](Proof.md). Here $d,k\ge3$ are fixed. Put $F=\mathbb C^d$, $U=\mathbb C^k$, $B=\bigwedge^2 U$, $m=\binom k2$, $B_d=\binom{2d}{d+1}$ and $G_d=\binom{2d-2}{d-1}$. Assume $m<B_d$. Use
$$
    R=\operatorname{Sym}(\operatorname{Sym}^{d-1}F)
           \otimes\operatorname{Sym}(\operatorname{Sym}^{d+1}F\otimes B),
    \qquad G=\mathrm{SL}(F)\times\mathrm{SL}(U).
$$
Write $p,q$ for the two families of coordinates, and use the same letters for a point, so $q$ is a map from $B$ to the space of degree $d+1$ forms. Bidegree $(x,t)$ counts the two kinds of sites.

## 1. A choice of point

We need a point $(p^0,q^0)$ with the following properties.

* The first form has injective directional derivative, and $q^0$ has rank $m$.
* Each factor separately admits a positive-degree $G$-invariant nonzero there.
* The simultaneous affine orbit is closed, and the simultaneous stabilizer of the two projective points is the product of the centers.

We start with the pair of a form and the Plücker vector of an $m$-plane in degree $d+1$. Use [the balanced construction](../paired-sites/Pairs.md#1-a-balanced-choice) for the core group. We give details of the extension to all the required plane dimensions.

In the standard Hermitian metrics take the quadratic or higher Fermat form in degree $d-1$, and for $d\ge4$ take the Fourier and cyclic plane of [the row lemma](Rows.md#1-the-cone-and-the-step-size). Both are balanced, and the Fermat form has independent derivatives. Its projective infinitesimal stabilizer in $\mathfrak{sl}_d$ vanishes for $d\ge4$, by the coefficients of $x_i^{d-2}x_j$ for $i\ne j$ and then the diagonal entries. For $d=3$ the possible $m$ are $3,6,10$. Start with all three pure quartics. At six add the three monomials of pattern $(2,2,0)$. At ten add also the three of pattern $(2,1,1)$ and the normalized cyclic sum of $x_1^3x_2$. These planes are balanced by the weight and off-diagonal trace test, since the terms in the cyclic sum differ by more than a single replacement. A traceless infinitesimal projective stabilizer of the quadratic is skew-symmetric. Its action on the quartic Fermat form is a combination of the antisymmetric differences of the monomials $x_i^3x_j$ and $x_j^3x_i$. No nonzero such combination lies in the chosen plane. Hence the simultaneous infinitesimal stabilizer vanishes also here.

The tensor of the form and Plücker vector is balanced and has zero infinitesimal projective stabilizer. The balancing equations can still be solved after small perturbations of the pair by a common positive determinant-one matrix. Indeed the derivative in traceless Hermitian directions on this tensor $z$, tested on another such direction, is $2\operatorname{Re}\langle A z,C z\rangle$ at the balanced point. The form is positive definite, so use the implicit function theorem. Nonzero invariant values on each separate factor and derivative injectivity persist for small perturbations. We use here the [balanced orbit argument](../exterior-rectangle/Comparison.md#6-balanced-planes-of-forms) as in the cited construction.

To remove finite symmetries we record a dimension bound valid for every $1\le m<B_d$. For one nonscalar finite-order core matrix, write $b_i$ for its eigenspace dimensions on the space of degree $d+1$ forms. An invariant $m$-plane with dimensions $m_i$ in these spaces ranges in dimension $\sum m_i(b_i-m_i)$. Its codimension is the number of edges across the cut of $m$ chosen and $B_d-m$ other vertices in the complete multipartite graph of classes of sizes $b_i$. This cut has size at least $B_d-\max b_i$. Indeed choose vertices on opposite sides. If they have the same class, paths of length two through every other class are edge-disjoint. For different classes of sizes $s,t$, use the direct edge, the paths through all vertices outside those two classes, and $\min(s-1,t-1)$ paths of length three using disjoint pairs of other vertices of the two classes in reverse order. This gives $B_d-\max(s,t)$ edge-disjoint paths.

Choose two core letters with different eigenvalues. Varying their exponents along a string with total $j$ gives distinct eigenvalues at adjacent positions. Consequently
$$
 B_d-\max b_i\ \ge\
 \sum_{j=0}^{d+1}\binom{2d-j-2}{d-3}\left\lfloor\frac{j+1}{2}\right\rfloor
                 \ \ge\ \tfrac12\binom{2d-1}{d}.
$$
The last estimate uses half the sum of string lengths minus half the number of strings. For $d\ge4$ this exceeds $d^2-d$, starting at four and growing by a factor above three. At three the sum is six, and fixing the quadratic line costs at least one further dimension since the action on quadratics is nonscalar.

A finite-order conjugacy class has dimension at most $d^2-d$. Each such nonscalar class therefore fixes pairs only in a proper algebraic closure, and there are countably many classes. Avoid them in the small perturbation above. After balancing, any projective stabilizer scales the tensor by a scalar of modulus one, by norm minimality in both directions. The positive part of its polar decomposition fixes the tensor by convexity along its powers, and its logarithm vanishes by infinitesimal injectivity. The remaining compact stabilizer is finite. Hence only the center survives. The pair of the form and the Plücker vector has closed affine orbit since their normalized sum in the direct sum is also balanced. Its affine stabilizer is trivial because the center acts faithfully on the first form.

Choose any frame $q^0$ of that plane. A core invariant on the Plücker vector gives a $G$-invariant on the frame, since $\det(\bigwedge^2 A)=1$ for $A\in\mathrm{SL}(U)$. Projective stabilization first forces a core central element by the pair with the plane, then a scalar action on $\bigwedge^2 U$ since the frame is injective. Preserving every two-plane implies preserving every line for $k\ge3$. Hence the row element is central as well.

For closedness, if a sequence of translates of the point converges, the corresponding form and Plücker vector converge in the closed core orbit. The core matrices converge by the orbit isomorphism for the trivial stabilizer, as in [the homogeneous space argument](../paired-sites/Pairs.md#2-bidegrees-and-evaluation). After undoing the core change, the frame has a fixed left inverse at the original point, so the matrices of the second exterior powers of the row changes converge. The image of the special linear group under this homomorphism is closed. Equivalently all products of two distinct singular values are bounded above and below, by determinant one, so each singular value is bounded for $k\ge3$ and one can pass to a convergent subsequence. This proves closedness, since an algebraic group orbit is constructible and its Euclidean and Zariski closures agree.

## 2. Evaluation in two degrees

The bidegrees of invariant polynomials nonzero at our point generate
$$
            \Lambda=\{(x,t):x-t\equiv0\pmod d,\quad
                                      2t\equiv0\pmod k\}.
$$
Indeed the annihilator in the two scaling tori consists of the values of the simultaneous projective stabilizer. If the scalings preserve invariant values, the scaled orbit is also closed and separation by invariant polynomials puts the scaled point in the same orbit. Conversely any such orbit element preserves invariant values. The central scalings are $(\zeta,\zeta^{-1}\xi^{-2})$ on points with $\zeta^d=\xi^k=1$, proving the claim by character duality. Positive steps on both axes are available by Section 1. Thus every lattice point sufficiently far in both positive directions occurs. Modulo these axis steps the semigroup is a subgroup of a finite group, so choose one nonnegative representative per class and fill the differences along the axes.

For polynomial expressions $f$ of common core and row degrees $(e,n)$, the group acts on all entries, including any auxiliary polynomial tensor. Write $\operatorname{ev}$ for evaluating just $p,q$ at $(p^0,q^0)$ in the free algebra. If
$$
         x-t\equiv e\pmod d,\qquad 2t+n\equiv0\pmod k,\qquad
                         \min(x,t)\ge C(e+n+1),                     \tag{1}
$$
there is one polynomial $A(p,q)$ of bidegree $(x,t)$ such that
$$
               \operatorname{ev}\big(\operatorname{proj}_G(Af)\big)
                            =\operatorname{ev}(f)                   \tag{2}
$$
simultaneously. The constant depends only on the fixed choices above. This applies in particular to a group-stable module in the free algebra, allowing auxiliary tensor factors.

To see this, on the compact special unitary groups take a reproducing kernel for evaluation at the identity on the matrix polynomials of bidegree $(e,n)$. By the Haar inner product this is the conjugate of such a polynomial, hence a polynomial of the same bidegree in inverse matrices. The coefficients of $\operatorname{ev}((g,h)f)$ belong to the tested space. It suffices to realize every kernel monomial at $(g^{-1},h^{-1})(p^0,q^0)$ by a polynomial of the claimed bidegree.

Write $(g',h')$ for the inverse matrices. All entries of $g'$ are polynomials in the translated form and Plücker vector by the closed free core orbit. Entries of $(g')^{-1}$ follow by cofactors. Undo the core change on the frame and use its fixed left inverse to obtain all entries of the matrix of $\bigwedge^2 h'$ or its inverse, hence both, using determinant one. The following observation controls the extension degrees.

* For $k$ odd every entry of $h'$ is a polynomial in those exterior-square entries. For $k$ even every product of two entries is such a polynomial. Indeed for $j=1$ or $2$ respectively take the irreducible types of $U^{\otimes j}$. Add a sufficiently large constant to all their parts so the resulting size is even and no part exceeds half. This is possible for $k\ge3$ and the indicated parities. By [vertical Pieri](Rows.md#1-the-cone-and-the-step-size) they occur in some tensor powers of $B$ after restriction to the special linear group. Their matrix coefficients are therefore polynomials in the exterior-square entries.
* For even $k$, (1) makes $n$ even. Thus every needed monomial extends by products of this fixed list of polynomials, with both degrees at most $C'(e+n)$.

Average over the two centers with the desired character to retain only terms with $x'-t'\equiv e\bmod d$ and $-2t'\equiv n\bmod k$. Multiply each bihomogeneous component by an invariant equal to one at the point to reach $(x,t)$. The difference lies in $\Lambda$ sufficiently far inside the quadrant by (1), taking $C$ large. This constructs the required kernel. Integrating gives (2).

## 3. Counting multipliers

For $(x,t)\in\Lambda$ and both entries of order $a$,
$$
                  \dim R_{x,t}^G\ge c_0 a^{G_d+mB_d-d^2-k^2} .      \tag{3}
$$
Here and below the positive constant can depend on lower and upper bounds for the ratios to $a$. On the product of the two projective spaces the dimension is $G_d+mB_d-2$. Subtracting the group dimension gives the exponent in (3) as a lower bound on the transcendence degree of invariant rational functions. One can use [the coefficient field argument](../linear-sites/Proof.md#6-counting-the-independent-copies) directly. Translate affine chart monomials of degree at most $s$ by a general group element. Over the chart field their span has dimension $O((s+1)^{\dim G})$, by clearing common denominators in rational group coordinates. The coefficients expressing them in a maximal independent sublist are invariant by translation and uniqueness. Setting the group element to the identity bounds the transcendence degree of the chart field over the field of all such coefficients by $\dim G$.

Choose that many algebraically independent rational invariants. Coprime numerators and denominators $A_i,B_i$ on the two vector spaces are invariant bihomogeneous polynomials of matching bidegrees, by unique factorization and absence of characters on the special linear groups. Products $\prod_i A_i^{j_i}B_i^{s-j_i}$ for $0\le j_i\le s$ are independent by division by the common denominator. Take $s$ a sufficiently small fixed fraction of $\min(x,t)$ rounded down. The remaining bidegree is in $\Lambda$ and grows in both directions. Use Section 2 to fill it with one common invariant. This proves (3).
