# Interpolation at a regular pair of moments

Companion to [the comparison](Proof.md). All dimensions and degrees defining the representation in this note are fixed. Use
$$
       G=\mathrm{GL}(F)\times\mathrm{GL}(U),\qquad
       W=\bigoplus_{i\in\mathcal I}\operatorname{Sym}^{s+i}F
                                          \otimes\bigwedge^i U ,
       \qquad \mathcal P=\operatorname{Sym} W .
$$
As in [the geometry](Geometry.md), take all exterior degrees of one parity. Assume $f=\dim F\ge5$, $k=\dim U\ge3$, $s+\min\mathcal I\ge4$. The two degrees of a representation are its scalar degrees on $F,U$. For a pair of partitions $\Lambda$ let $V_\Lambda$ be its irreducible representation and write $|\Lambda|$ for the combined number of boxes. Use the ordinary highest weight convention.

## 1. A statement for modules

Let $\mathscr M$ be a torsion-free equivariant $\mathcal P$-module in polynomial representations with finite dimensional homogeneous components. Let $\Lambda_a/a\to\lambda$ for dominant nonnegative integral pairs $\Lambda_a$. Assume $\lambda$ is a pair of diagonal moments of a regular point of $W$ in the sense of [Lemma 1](Geometry.md#1-statement). Thus the moment map on the vector space, with no norm restriction, has surjective derivative there.

Write $Z$ for the finite kernel on $W$. Let $L_a\subseteq\mathscr M$ be a subrepresentation of one pair of degrees, with combined degree $u_a$. Require the same action of $Z$ on $L_a$ and $V_{\Lambda_a}$. Then, for some $\epsilon>0$ depending on the limiting pair and the representation, whenever $u_a\le\epsilon a$ and $a$ is sufficiently large,
$$
      \dim\operatorname{Hom}_G(V_{\Lambda_a},\mathscr M)
                        \ \ge\ \frac{\dim L_a}{(u_a+1)^{f^2+k^2}} .       \tag{I1}
$$
The module can vary with $a$. No finite generation assumption on it is needed.

## 2. A point for evaluating polynomials

For odd exterior degrees the kernel is
$$
                Z=\{(z1_F,z^{-(s+1)}1_U):z^{2s}=1\} .                \tag{I2}
$$
For even degrees it consists of scalar pairs with $z^s=1$ and $(zw)^2=1$, where $w$ is the row scalar. Indeed an element acting trivially has scalar core by considering the symmetric factor of a tensor product, and scalar row part by the first or second exterior power. A scalar action on a symmetric power fixes every line, and a scalar action on the second exterior power preserves every two-plane and hence every line when $k\ge3$. The equations for the scalars now follow from the allowed degrees.

A generic point of $W^*$ in any open ball avoids all finite-order stabilizing elements outside $Z$. Here generic means outside a countable union of proper closed subvarieties. For a finite-order element with nonscalar core, an eigenspace on degree $q\ge4$ forms misses at least
$$
       B_f=\binom f3+\binom{f-1}2+2(f-2)+2
$$
dimensions by [the two-letter string count](../moment-padding/Matrices.md#1-the-first-frame). For even degrees use the sector $i=2$. For odd degrees use $i=1,3$ together. The total missed dimension is at least $B_f\binom k2$, as $k+\binom k3\ge\binom k2$. This exceeds $f^2-f+k^2-k$ for $f\ge5,k\ge3$, bounding the dimension of the conjugacy class. For scalar core and nonscalar row part, use two row eigenvectors with different eigenvalues. The exterior monomials containing just one of these two pair up with distinct eigenvalues. In even degree two this misses at least $k-2$ row dimensions. In odd degrees one and three it misses at least $1+\binom{k-2}2$. Multiply by the lower bound $\binom{f+3}4$ for the symmetric dimension. In the even case this alone need not beat $k^2-k$ at large $k$, so for $k\ge5$ also use degree four, adding at least $\binom{k-2}3$ times the same bound. In each case the result exceeds $k^2-k$. This proves the assertion for nonscalar elements by varying the conjugacy class, since there are only countably many finite-order classes. For scalar pairs require every component nonzero.

Choose a rational dominant moment pair near $\lambda$ with the same vanishing successive differences, including last parts. Multiply it by a common positive integer to give integral $\Omega$ trivial on $Z$. By homogeneity of the moment and openness at a regular point, $\Omega$ has a regular preimage. In the dual space choose a point $x$ with moment $-\Omega$, still regular and avoiding the finite-order symmetries above. To justify this joint choice, start with the Hermitian dual of the regular preimage. Perturb it away from the indicated closed sets, then restore the exact moment by positive definite group changes near the identity. The derivative in Hermitian directions is the real Gram matrix of their infinitesimal images times two. It is invertible by regularity. The implicit function theorem gives the changes and conjugation preserves avoidance of those finite-order classes.

Take a unit highest vector $v_\Omega$ of $V_\Omega$. The pair $(x,v_\Omega)$ has zero moment. Its orbit is closed and its stabilizer is exactly $Z$. In fact no nonzero Hermitian direction kills $x$. Along every such direction the norm squared of the pair has zero first derivative at zero and positive second derivative, so that both signs occur among its weights. Compactness of unit directions, as in [the minimum argument](../moment-padding/Padding.md#2-a-criterion-at-a-vector-with-symmetries), gives growth to infinity with the norm of a Hermitian exponent. Polar decomposition gives a closed orbit and compact stabilizer. Here analytic closedness suffices since an algebraic group orbit is locally closed and analytically dense in its Zariski closure. The stabilizer is unitary by strict convexity, hence finite by the infinitesimal condition. Our choice of $x$ gives the claim. An element fixing $x$ and scaling $v_\Omega$ must scale by modulus one, by minimality applied also to the inverse. The same strict convexity forces it to be unitary, so it lies in $Z$ and fixes the vector.

## 3. Prescribing values at one degree

Let $T$ be a polynomial representation homogeneous in the two scalar degrees, of combined degree $u$. Let $\nu$ be a pair of partitions such that $Z$ is trivial on $T\otimes V_\nu^*$. If
$$
                           n\ge C_\Omega(1+u+|\nu|),                 \tag{I3}
$$
then the invariant tensors
$$
                   (\mathcal P\otimes T\otimes V_{n\Omega+\nu}^*)^G
$$
evaluated at $x$ and the highest vector of $V_{n\Omega+\nu}$ span $T$.

First prescribe values in $T\otimes V_\nu^*$ on the orbit of $(x,v_\Omega)$. A value $t$ there extends equivariantly on the orbit by $g\mapsto gt$ since $Z$ fixes it. We detail the extension cost. Embed the representations in tensor powers of the two standard spaces and their duals, with equivariant retractions. Matrix coefficients of $gt$ use at most $u+|\nu|$ factors of matrix or inverse matrix entries. Each monomial has trivial character on $Z$. It factors into products with trivial character of length at most $|Z|$ apiece, by extracting a nonempty zero-sum subsequence in the finite character group whenever the length reaches $|Z|$. Each of these finitely many short products descends to a regular function on the closed orbit $G/Z$ and hence extends to a polynomial on $W^*\oplus V_\Omega$. For the quotient and closed-orbit separation facts see [Brion, Introduction to actions of algebraic groups, Theorems 1.16 and 1.24](https://webusers.imj-prg.fr/~julien.marche/Ref_GL_GT/Brion_Actions_of_algebraic_groups.pdf). Fix these extensions. Their products extend the orbit map at degree cost $O_\Omega(1+u+|\nu|)$. Average over the compact group to impose equivariance. This preserves all prescribed values.

The degrees in $V_\Omega$ of homogeneous invariant polynomials nonzero at the pair generate $\mathbb Z$. Otherwise some unit scalar different from one on this factor preserves every invariant value. It gives another zero-moment pair, with closed orbit by the same argument. Separation of distinct closed orbits contradicts the last assertion of Section 2. Therefore a finite collection of such degrees has gcd one, and by multiplication all sufficiently large degrees are available with value one. Homogenize each term in the equivariant extension to degree $n$ on $V_\Omega$, increasing $C_\Omega$ as needed in (I3).

Finally restrict the homogeneous polynomial coefficients to the Cartan component $V_{n\Omega}\subseteq\operatorname{Sym}^n V_\Omega$. Combine with $V_\nu^*$ by restriction to the Cartan component using the same highest flags. Evaluation on $v_\Omega^{\otimes n}\otimes v_\nu$ is then evaluation on a highest vector of $V_{n\Omega+\nu}$. Since the values in $T\otimes V_\nu^*$ were arbitrary and $v_\nu\ne0$, the resulting values span $T$.

## 4. Rounding the limiting label and counting copies

Use coordinates of successive differences in each of the two lists, including the last parts. Fix the differences vanishing at $\lambda$ to zero and put a small rational box around the positive differences, inside the regular neighborhood. Write $\lambda$ as a convex combination with positive coefficients $b_j$ of the vertices. Each vertex has an integral multiple $\Omega_j$, say by $l_j$, trivial on $Z$ and occurring in $\mathcal P$. For occurrence use [the highest weight correspondence](../moment-padding/Padding.md#5-passage-to-highest-weights). More explicitly the norm squared is determined by the trace difference divided by $s$, hence rational at each vertex. Normalize, use the correspondence and enlarge the multiple. The same proof of the correspondence applies to the exterior factors, using their infinitesimal action.

Set $n_j=\lfloor(1-\epsilon_a)ab_j/l_j\rfloor$ with $\epsilon_a\downarrow0$ sufficiently slowly. Then
$$
                   \Lambda_a=\sum_j n_j\Omega_j+\nu_a
$$
with $\nu_a$ dominant nonnegative and $|\nu_a|=o(a)$. Indeed each positive limiting difference permits an arbitrarily slowly vanishing safety margin above its convergence error, and zero differences were unused. Keep one vertex $\Omega=\Omega_1$ with $n=n_1\asymp a$ for Section 3. Every irreducible $T$ of $L_a$ has the required $Z$ character for $\nu_a$, and (I3) holds by taking $\epsilon$ small.

For a fixed type $T$ of dimension $p$, put $B=\operatorname{Hom}_G(T,L_a)$. Choose $p$ invariant tensors from Section 3 whose evaluations form a basis. Contract just the highest vector argument, obtaining $p$ elements in $\mathcal P\otimes T$. Their coefficient matrix is invertible over the fraction field of $\mathcal P$ by its value at $x$. For every $b\in B$ multiply these tensors into $\mathscr M$ using $b$ on the $T$ factor. This gives $p$ highest vectors of weight $n\Omega+\nu_a$. The resulting linear map on $B$ into $p$ copies of that highest space is injective, since the matrix is invertible over the field and the module is torsion-free. Multiply by fixed nonzero highest polynomials for all other vertices to powers $n_j$. This preserves independence, giving
$$
              \dim B\le p\dim\operatorname{Hom}_G(V_{\Lambda_a},\mathscr M).
$$
Sum after multiplying by $p$ over the types in $L_a$. Matrix Cauchy bounds the sum of squared dimensions at fixed degrees by $(u_a+1)^{f^2+k^2}$ by counting matrix monomials. This proves (I1). $\square$
