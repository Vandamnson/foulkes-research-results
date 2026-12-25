# A form and a plane of forms in neighboring degrees

Companion to the [half-height comparison](Proof.md). We work in characteristic zero. Here $d\ge3$ and $1\le l\le B_{d-1}$ are fixed. Write $F=\mathbb C^d$, $G=\mathrm{SL}(F)$ and
$$
      P=\operatorname{Sym}^{d-1}F^*,\quad Q=\operatorname{Sym}^{d+1}F^*,
       \quad \dim P=G_d,\quad\dim Q=B_d .
$$
Use a form $p\in P$ and an $l$-plane in $Q$ with ordered basis $q_1,\ldots,q_l$ and Plücker vector $v=\bigwedge_i q_i$. Bidegrees $(x,z)$ below refer to polynomial degree in $p$ and in $v$, so the total degree in the $q_i$ is $lz$.

## 1. A balanced choice

We claim that $p^0,v^0$ can be chosen individually nonvanishing on some positive-degree invariant in each variable, with closed simultaneous orbit and with joint projective stabilizer exactly the center of $G$. We also require the directional derivative of $p^0$ to be injective.

We use the [balancing argument for a single plane](../exterior-rectangle/Comparison.md#6-balanced-planes-of-forms). For the standard unitary metric call a unit vector $w$ balanced if $\langle w,A w\rangle=0$ for every traceless Hermitian infinitesimal action. Use the normalized Fermat form of degree $d-1$ for $p$. This is balanced. For $d\ge4$ its infinitesimal projective stabilizer in the traceless Lie algebra is zero, by testing the monomials $x_i^{d-2}x_j$ and the diagonal coefficients. Its directional derivatives are independent also for $d=3$.

For a balanced $l$-plane in degree $d+1$, write $l=md+s$ with $1\le s\le d$. Use $s$ Fourier vectors on the pure powers, including the Fermat form. These are the orthonormal combinations with coefficients of equal modulus from the discrete Fourier matrix. They are each balanced since distinct pure powers cannot differ by one letter replacement. Add $m$ full cyclic orbits of other normalized monomials in the $d$ coordinates. Every orbit has size $d$, since a repetition of a shorter exponent pattern would give a nontrivial common divisor of $d$ and $d+1$. There are enough orbits since $B_d\ge l$ and $d$ divides $B_d$. A full orbit is balanced as a plane because the diagonal weights sum to a constant vector and the compression of each off-diagonal matrix unit has zero trace. The Plücker expectation is the sum on an orthonormal basis, so the entire plane is balanced.

For $d=3$, $l\le4$. For $l\le3$ the pure-power construction contains the quartic Fermat form, and for $l=4$ take the three pure powers and the normalized cyclic sum of $x_1^2x_2^2$. The last vector is balanced by the same one-letter test. The simultaneous infinitesimal projective stabilizer is zero. Indeed stabilizing the quadratic Fermat line makes the traceless matrix skew-symmetric, and the off-diagonal action on the quartic Fermat form lies outside the indicated plane unless zero.

Use the tensor product $p\otimes v$ to balance the pair under small perturbations. Its expectation is the sum of the expectations on the two factors at unit norm. The derivative of the balancing equation in a traceless Hermitian variable $A$, tested on $B$, is $2\operatorname{Re}\langle A(p\otimes v),B(p\otimes v)\rangle$ at the initial pair. The infinitesimal test makes this positive definite. Thus the real implicit function theorem permits balancing every nearby perturbation, preserving infinitesimal injectivity. The perturbed unit factors after this operation have balanced tensor product. Their direct sum is balanced as well, with equal norms. The [minimum criterion](https://www.math.ru.nl/~vhoskins/Kempf_Ness.pdf#page=7) gives closed simultaneous affine orbit. At the original pair each factor is individually balanced, so each admits a nonzero positive-degree invariant there by separation from zero. These two nonvanishings and the derivative condition persist on a neighborhood and under the balancing action.

We can also avoid every nonscalar finite-order projective stabilizer. To see this consider one finite-order conjugacy class in $G$. The codimension of its fixed locus on the Grassmannian for one element is at least $l(K-l+1)$ if each eigenspace on $Q$ misses $K$ dimensions. Indeed a fixed plane splits into dimensions $l_i$ inside eigenspaces of dimensions $b_i$, giving fixed dimension $\sum l_i(b_i-l_i)\le l(B_d-K)-l$. Vary the two exponents at coordinates with different eigenvalues, keeping all the others fixed. Adjacent monomials have different eigenvalues. A string with total $h$ on the two coordinates misses at least $\lfloor(h+1)/2\rfloor$ dimensions from any eigenspace. Thus we may use
$$
              K=\sum_{h=0}^{d+1}
                  \binom{2d-h-2}{d-3}\left\lfloor\frac{h+1}2\right\rfloor
                  \ \ge\ \tfrac12\binom{2d-1}{d}.
$$
Indeed the string count is $\binom{2d-1}{d+1}$. For $d\ge4$ the lower bound exceeds both $B_{d-1}=\binom{2d-2}d$ and $d^2-d$. The first inequality is immediate from the ratio, and the second holds at four and persists by growth by a factor above three. Hence $l(K-l+1)\ge K>d^2-d$. At $d=3$ the sum gives six, so the codimension is at least six. The projective form factor contributes at least one more since a nonscalar diagonalizable element acts nonscalarly on quadratics.

The conjugacy class has dimension at most $d^2-d$. Even after conjugation the fixed pairs thus lie in a proper algebraic closure. Countably many such closures cannot cover a Euclidean open set. Choose a perturbation avoiding them before balancing. The unitary projective stabilizer is finite by infinitesimal injectivity. In the complex group a simultaneous projective stabilizer scales the tensor product by a scalar of modulus one by minimality applied also to the inverse. Its positive Hermitian polar factor must fix the product, by convexity of the squared norm along its powers. Its infinitesimal generator vanishes by the same test. Thus the projective stabilizer consists of the center. The affine stabilizer of the pair is trivial since $\zeta 1_d$ acts on $p$ as $\zeta$ for $\zeta^d=1$.

## 2. Bidegrees and evaluation

The central action on $(p,v)$ is $(\zeta,\zeta^{-l})$. Thus an invariant polynomial nonzero at the pair has bidegree in the lattice
$$
                      \Lambda=\{(x,z): x-lz\equiv0\pmod d\} .
$$
Here and below we take bihomogeneous invariants. The nonzero degrees at the pair generate this entire lattice as a group. Indeed if scaling the two factors by nonzero scalars preserves all such values, it preserves all invariant values by bihomogeneous decomposition. The scaled orbit is closed too, so separation of closed orbits gives a simultaneous projective group element realizing the scalings. These scalings are exactly the center image by Section 1. This determines the lattice by character duality, or by finite abelian duality after reducing modulo positive degrees on the two axes.

In fact every lattice point sufficiently far in both positive directions is a nonzero degree at the pair. The degrees contain axis steps $(s,0),(0,t)$ with $s,t>0$ by Section 1. Modulo their span the additive semigroup is a subgroup in a finite group. Choose one nonnegative representative realized by an invariant product for each class and fill with the two axis steps. In particular for every height $i\le l$ there are nonzero single-plane invariants of some positive degree by the initial balanced construction, and there are also nonzero single-form invariants.

For a family of polynomial expressions $f$ of a common core degree $m$ in the algebra of the main proof, suppose
$$
                      x-lz\equiv m\pmod d,\qquad
                   \min(x,z)\ge C_0(m+1).                           \tag{P1}
$$
There is a common polynomial $A(p,v)$ of bidegree $(x,z)$ such that projecting $A f$ onto core invariants has the same value at $p^0,q^0$ as $f$, keeping all other variables and auxiliary coordinates free. Here $q^0$ is any fixed basis giving $v^0$. This applies as well to the leading module in [the normalization argument](Slice.md#1-the-leading-space), since that module is stable under $G$ and multiplication by $p,q$.

For the proof use the [evaluation argument](../linear-sites/Proof.md#5-averaging-with-prescribed-values) for $K_c=\mathrm{SU}(F)$. The matrix coefficients of $(g f)|_{p^0,q^0}$ are homogeneous polynomials of degree $m$ in entries of $g$. A kernel for evaluation at the identity on the span of all such functions is the complex conjugate of one of them, by the Haar inner product. Hence the kernel is a polynomial of degree $m$ in entries of $g^{-1}$. It suffices to realize it as $A(g^{-1}p^0,g^{-1}v^0)$. Integration then gives the required simultaneous evaluation.

Each matrix entry of $h\in G$ is a polynomial in $(hp^0,hv^0)$, by the closed affine orbit and trivial stabilizer, using the [homogeneous space description of orbits](https://www-fourier.univ-grenoble-alpes.fr/~mbrion/LunaSlice.pdf#page=31). Fix extensions of these finitely many entries. Averaging each over the finite center with the entry character leaves only terms with first degree minus $l$ times the second degree congruent to one. Products give extensions of degrees $O(m+1)$ of all required monomials with residue $m$. Now multiply each bihomogeneous component by invariant products equal to one at the pair to reach $(x,z)$. The differences are in $\Lambda$ and sufficiently large by (P1) for a suitable $C_0$. This proves the assertion.

## 3. Counting independent multipliers

Let $x,z$ tend to infinity with $\min(x,z)\asymp a$ and $(x,z)\in\Lambda$. There are at least $C_1 a^f$ independent invariant polynomials in $p$ and the Plücker coordinates of the $q$ rows at that bidegree, where
$$
                     f=G_d-1+l(B_d-l)-(d^2-1).                     \tag{P2}
$$

Indeed on the product of projective form space and the Grassmannian the chart dimension is $G_d-1+l(B_d-l)$. There are at least $f$ algebraically independent invariant rational functions by the [coefficient field argument](../linear-sites/Proof.md#6-counting-the-independent-copies). To recall the dimension count, monomials of degree at most $n$ in chart coordinates translated by a general element of $G$ span over the chart function field a space of dimension $O((n+1)^{d^2-1})$, by clearing denominators in rational coordinates on $G$. The coefficients expressing them in a maximal independent sublist are invariant by right translation and uniqueness. Setting the translating element to the identity bounds the transcendence degree of the chart field over the field of all these coefficients by $d^2-1$. The claim follows by subtraction.

Pull back these functions to the form and row matrix, writing each as a coprime fraction $A_i/B_i$. Numerator and denominator have the same character under form scaling, changes of row basis and $G$, by uniqueness up to scalars. Thus both are core invariants, of common nonnegative bidegree $(x_i,z_i)$, using the exponent of the row determinant for the second degree. These relative invariants are polynomials in the Plücker coordinates by matrix Cauchy and the rectangular highest-weight realization by maximal minors. Their bidegrees lie in $\Lambda$ by central scaling. Use the independent products
$$
               \prod_i A_i^{j_i}B_i^{m-j_i},
                      \qquad 0\le j_i\le m .
$$
Independence follows by division by the common denominator and algebraic independence. Choose $m$ a sufficiently small positive constant times $\min(x,z)$ rounded down, so that both leftover degrees tend to infinity. They are in $\Lambda$, hence can be filled by one common nonzero invariant by Section 2. This proves (P2). $\square$
