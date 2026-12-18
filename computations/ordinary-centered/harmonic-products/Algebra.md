# Multiplication of harmonic highest vectors at fixed site degree

Local research draft, 15 December 2026. Work over $\mathbb C$, sufficient for the characteristic-zero character identities. Use positive variables $X$ of length $r$, deficit variables $Y$ of length $p$ and a fixed nonnegative degree $d$. Write
\[
         W_d(X,Y)=\sum_{l\ge0}h_{d+l}(X)h_l(Y),\qquad
              P(X,Y)=\prod_{i,j}(1-X_iY_j).
\]
Let $F_n^+$ be the symmetric power and $F_n^-$ the exterior power. Put
\[
        M_n^\pm(\alpha,\gamma)
              =[s_\alpha(X)s_\gamma(Y)] P(X,Y) F_n^\pm[W_d].
\]
The two partitions are padded to $r,p$ entries respectively, with $|\alpha|-|\gamma|=nd$. In the range $n\ge r+p$ these are the mixed coefficients of [Mixed](../mixed-center/Mixed.md) when the parity and base length match. In this note we also need them at intermediate values of $n$ where the original dimension $a$ is no longer present.

## 1. Harmonic realization

Consider the polynomial ring in $x_{iu}$ and $y_{ju}$ with $1\le u\le n$ indexing sites, $1\le i\le r$, $1\le j\le p$. Impose site degree $d$ in each column, counting an $x$ as $+1$ and a $y$ as $-1$. Take its subspace transforming by the trivial or sign character under column permutations. This realizes $F_n^\pm[W_d]$ as a $GL_r\times GL_p$ character. Define
\[
          Q_{ij}=\sum_{u=1}^n x_{iu}y_{ju},\qquad
          L_{ij}=\sum_{u=1}^n\partial_{x_{iu}}\partial_{y_{ju}} .
\]
These preserve the prescribed site degrees and the permutation type. The joint kernel of the $L_{ij}$ on the indicated space has character $P F_n^\pm[W_d]$.

Indeed the $Q_{ij}$ are a regular sequence for $n\ge r+p-1$. Give the variables integer weights $4iu-u^2$ and $4(j-1)u-u^2$, respectively. Order monomials by total degree, then weight, then a fixed lexicographic order, taking the largest as leading. In $Q_{ij}$ the unique leading term uses column $u=i+j-1$ since the sum of the weights is $4(i+j-1)u-2u^2$. The leading monomials for different pairs are relatively prime. For clarity, every subset is a Gröbner basis by the relatively prime criterion. The two leading terms in an $S$-pair cancel, and expanding the two remaining tails against one another reduces it to zero. Modulo an earlier subset take a nonzero reduced remainder. Multiplying its leading monomial by the next leading monomial cannot make it divisible by a previous one, by relative primality. Thus multiplication by each new form is injective on the preceding quotient.

The Koszul resolution of the quotient by the $Q_{ij}$ is equivariant, with the relation space carrying the tensor product of the two defining representations and trivial site weights and permutation action. Its alternating character therefore multiplies by $P$. Taking prescribed site degrees and then either permutation type is exact by the torus decomposition and finite group averaging. Everything can be done at fixed bidegree. With the factorial monomial inner product the adjoints of multiplication by $Q_{ij}$ are $L_{ij}$. The quotient is identified with the joint kernel by the orthogonal complement, equivariantly for the two compact unitary groups. This gives the stated character since restriction determines the polynomial character.

## 2. A product inequality

In the symmetric case, at a single site write $E_d=\bigoplus_{l\ge0}\operatorname{Sym}^{d+l}\mathbb C^r\otimes \operatorname{Sym}^l\mathbb C^p$. Under the identification with $\operatorname{Sym}^n E_d$, each $L_{ij}$ is the derivation induced by the linear map $\partial_{x_i}\partial_{y_j}$ on $E_d$. In fact it acts on one tensor factor at a time, summed over the $n$ positions. Thus the kernels form a graded subalgebra of the integral domain $\operatorname{Sym} E_d$. In particular if $n\ge r+p$ and a nonzero highest vector of weight $\rho$ occurs in $\operatorname{Sym}^m(\operatorname{Sym}^d\mathbb C^r)$, then
\[
             M_{n+m}^+(\alpha+\rho,\gamma)
                                  \ge M_n^+(\alpha,\gamma).        \tag{1}
\]
The multiplier uses no $Y$ letters, so it lies in the kernel. Multiplication is injective and the Lie algebra raising operators act by the product rule. There is no requirement that $m\ge r+p$. We use (1) only in the symmetric case.

## 3. Rectangular multipliers for both parities of $d$

For each fixed $1\le j\le r$ and all sufficiently large integers $d$, the weight $((2d)^j)$ occurs in $\operatorname{Sym}^{2j}(\operatorname{Sym}^d\mathbb C^r)$. Here is an elementary construction. In the first $j$ rows of a matrix of $2j$ vector variables $Z$, let $P_I(Z)$ be the product of the two maximal minors on complementary $j$-subsets $I,I^c$, each internally ordered. Collect all these products in a real vector $P(Z)$. Each is of degree one in each column and highest of weight $(2^j)$. Permuting columns acts on this list by an orthogonal signed permutation.

For each column permutation $\pi$, $P(\pi Z)$ is not identically $-P(Z)$. Otherwise the induced permutation fixes every unordered pair $\{I,I^c\}$. To justify this, products on distinct such pairs cannot agree up to sign. Specialize the columns of one pair to two bases, with two columns in the rival subset from opposite bases assigned the same basis vector. Its product then vanishes while the first one is nonzero. For $j\ge3$, a permutation fixing all pairs must fix every $I$ or interchange every $I$ with its complement. Indeed neighboring $j$-subsets differing in one element have intersection size $j-1$, whereas complementing just one changes this size to one. This adjacency graph is connected by successive replacements. Interchanging all subsets with their complements is impossible since two distinct elements can lie together in a $j$-subset, in particular an element and its image. Fixing every $I$ forces the identity. For $j=2$ the permutations fixing every pairing of four letters are the identity and the three double transpositions, all acting with positive sign on each product. At $j=1$ there is just a symmetric product.

Choose a real $Z_0$ with $P(Z_0)\ne0$ avoiding the finitely many proper equations $P(\pi Z_0)=-P(Z_0)$. Symmetrize the polynomial
\[
                    \langle P(Z_0),P(Z)\rangle^d
\]
over columns. At $Z_0$ every summand has modulus at most $\|P(Z_0)\|^{2d}$. Equality requires equality or opposition of the two vectors. Opposition was excluded, so every maximal summand is positive, including the identity. The finitely many smaller terms are negligible for large $d$. The symmetric highest vector is therefore nonzero for both parities, proving the claim.

Products of these vectors show that any weakly decreasing list $\rho$ of $r$ nonnegative multiples of $2d$ occurs at $m=|\rho|/d$, for all sufficiently large $d$ at fixed $r$. Use $(\rho_j-\rho_{j+1})/(2d)$ copies at height $j$, with $\rho_{r+1}=0$.

## 4. A multiplier at any fixed $d\ge2$

For a fixed $d\ge2$ and each $1\le j\le r$ there exist positive integers $L_j,m_j$ with $j L_j=d m_j$ and a nonzero vector of weight $(L_j^j)$ in $\operatorname{Sym}^{m_j}(\operatorname{Sym}^d\mathbb C^r)$. At $j=1$ take $m_1=1$. At $j>1$ this is the classical discriminant construction (see [Alper–Isaev–Kruzhilin, discussion of the discriminant as a relative invariant](https://maths-people.anu.edu.au/~alperj/papers/duality.pdf#page=19)). For completeness consider the vector space of degree-$d$ forms in $j$ variables, of dimension $H$. Forms whose gradient vanishes at a marked point of $\mathbb P^{j-1}$ give an irreducible incidence space of dimension $H-1$. Indeed at a fixed point these are $j$ independent linear equations by moving the point to the first coordinate axis and using the monomials $x_1^{d-1}x_i$. The projection to the form space is closed by projectivity and has a zero-dimensional fiber at $\sum_{i=2}^j x_i^d$, which has a unique such point. The dimension theorem gives an irreducible hypersurface. Its irreducible equation is homogeneous and its line is preserved by $GL_j$, hence transforms by a determinant power. In the ring of polynomials on forms this is the required vector, with $jL_j=d m_j$ by scalar action. Using the first $j$ coordinates gives the same highest vector in $r$ variables.

Taking a common multiple of the $L_j$ and using products, every partition of length at most $r$ with entries divisible by that multiple can therefore be used in (1). In particular along any sequence with $d\ge2$ we may use a common step size $L(d)$ with $L(d)=O_r(d)$. Use Section 3 at large $d$ and the present construction at the finitely many smaller values.
