# A binary pencil for two equal bottom weights

Companion to [the ordinary comparison](Proof.md). All spaces are complex. Fix $d\ge5$, $p\ge d$, $F=\mathbb C^d$, $P=\operatorname{Sym}^p F$. Let $A$ be the span of the mixed monomials in $P$, deleting the $d$ pure powers in a fixed basis. Write $e=d-1$.

## 1. Three rectangular multipliers

For each
$$
                   1\le h\le\binom{p+e-1}{e-1}-e
$$
there is a common positive integer $w$ such that $\mathbb S_{(w^h)}P$ contains highest vectors of the following three core weights, each with nonzero image in $\mathbb S_{(w^h)}A$ under coordinate projection. Put $N=phw$. The three weights are
$$
 \begin{aligned}
 &((N/d)^d),\\
 &((N/e)^e,0),\\
 &((N/e)^{d-2},(N/(2e))^2).
 \end{aligned}                                                     \tag{1}
$$
Here exponents on parts denote repetitions. The common $w$ can also be used for any finite list of admissible $p,h$ at fixed $d$. Thus at this column height we can select a drop of $0$, $N/e$ on the last letter or $N/(2e)$ on the last two letters.

Realize the rectangular Schur space in the polynomials on ordered tuples of $h$ forms, of determinant character $\det^w$ under mixing the forms. This is matrix Cauchy. Coordinate projection on $P$ means testing on forms zero on the pure powers. The domain property allows powers and products, adding the corresponding weights.

The first two lines follow from [the mixed-plane construction](../pair-compression/Counts.md#3-keeping-the-rank-at-small-spread) in dimensions $d$ and $e$, respectively. For the second use only the first $e$ letters. To include dimension four, recall the argument in dimension $m\ge4$, $p\ge\max(m,5)$. For $D=\binom{p+m-1}{m-1}$ the number of monomials of short cyclic period is at most
$$
       \lfloor m/2\rfloor
        \binom{\lfloor p/2\rfloor+\lfloor m/2\rfloor-1}
                    {\lfloor m/2\rfloor-1}.
$$
Indeed a proper period divides $m$ and the sum on a period is at most $\lfloor p/2\rfloor$. The bound is at most $D/3$ by splitting the letters and degree into lower and upper halves. The complementary binomial is at least $3m/2$ for $m\ge5$ and also for $m=4,p\ge 10$. For $m=4$ and $5\le p<10$ the bound $2(\lfloor p/2\rfloor+1)\le D/3$ is direct.

At least half the mixed monomials are thus in orbits of full size, since $D\ge3m$. For a height at most half the mixed dimension, write it as $um+v$, $1\le v\le m$. Use $u$ full mixed orbits and $v$ orthonormal Fourier vectors on another, reserving for the latter the orbit of $(p-2,2,0,\ldots,0)$. There are enough full orbits, and no two monomials in the reserved one differ by a single replacement. These subspaces in the dual are balanced, meaning that all traceless infinitesimal Hermitian actions have compressed trace zero. Indeed diagonal entries are balanced by cyclic averaging, and off-diagonal entries have zero trace by the replacement test. For larger heights take orthogonal complements in the mixed subspace, which is itself balanced. The [balanced-plane criterion](../exterior-rectangle/Comparison.md#6-balanced-planes-of-forms) gives an invariant on the Plücker vector nonzero at that plane. Pulling it back to frames proves the two assertions.

## 2. Varying the hyperplane

For the last line start with a nonzero rectangular polynomial $f$ from the second construction on $h$ degree-$p$ forms on $\mathbb C^e$, of core character $\det^l$ for some $l>0$. We can take $l$ even by squaring. The chosen $f$ is nonzero somewhere on the mixed subspace. Write $F=F_0\oplus B$ with $F_0$ spanned by the first $d-2$ basis letters and $B$ by the last two. For a tuple $Q$ of forms on $F$ form the binary polynomial
$$
                  f_Q(z)=f(Q|_{F_0,z}),\qquad z\in B,               \tag{2}
$$
using the ordered first $d-2$ letters and $z$ as the $e$ columns for restriction. This has degree $l$ in $z$. The operation is unchanged when a vector from $F_0$ is added to $z$, by the determinant character.

We claim that for generic $Q$ vanishing on the $d$ pure powers, the binary form in (2) is nonzero with all root multiplicities at most $l/2$. The first $d-2$ letters in (2) must stay fixed for the highest condition and for the mixed-coordinate test used later. For this reason we factor on a smaller space.

Let $D_0$ denote the space of tuples in dimension $e$ vanishing at the first $d-2$ pure powers, with **no constraint** on the last pure power. The restriction $f|_{D_0}$ is nonzero by the mixed test. In its polynomial factorization every irreducible factor is homogeneous for each of the $e$ letter degrees. Indeed this torus preserves $D_0$ and fixes the product up to character, so by connectedness it preserves each factor up to scalar.

Every factor of positive last degree occurs with multiplicity at most $l/2$. Otherwise there is a unique factor of positive last degree with multiplicity greater than $l/2$. Its last degree must be one, since the total last degree is $l$. Each of the other letter degrees is at most one as well, by the same bound in each letter. This would give a nonconstant polynomial of total core degree at most $e<p$, impossible since each tuple entry has core degree $p$.

On the open pencil $z=x_{d-1}+t x_d$ with $t\ne0$, restriction from tuples with all $d$ pure powers deleted onto $D_0$ is a split surjection over $\mathbb C[t,t^{-1}]$. Indeed for a monomial test on $F_0,z$ using between one and $p-1$ copies of $z$ we may use just the term with all these copies equal to $x_{d-1}$. The pure $z^p$ evaluation can use $x_{d-1}^{p-1}x_d$ with coefficient $pt$, a unit. The other surviving coordinates on $F_0$ are unchanged. Thus after an invertible linear change of the tuple coordinates over this Laurent ring, the restricted tuple entries are independent variables.

Consequently distinct factors stay coprime and each stays irreducible in the Laurent polynomial ring in $t$ and the variable mixed tuple. Passing to the fraction field of the tuple coordinates can only turn some factors into units or retain the distinct irreducibles up to associates. By characteristic zero the nonunit factors there have simple roots away from zero and infinity and distinct factors have disjoint roots. These properties persist for generic complex tuples, by the finitely many nonzero leading coefficients, discriminants and resultants. Factors of last degree zero are constant along this pencil. At each endpoint the restriction ranges over all mixed tuples on the corresponding $e$ letters, so $f$ is generically nonzero at both endpoints. This proves the claim.

## 3. Returning to the highest weight

A nonzero binary form of even degree $l$ with all multiplicities at most $l/2$ has a homogeneous special linear invariant of some positive degree $j$ nonzero on it. Here is an elementary argument. Factor the form into $l$ linear factors. Order proportionality classes consecutively and match the first half to the second half in order. Every bracket on this matching is nonzero. Form the products of brackets for all permutations of the list. Some positive even-power sum of those products is nonzero, since a finite list of squares with one nonzero member cannot have every positive power sum zero by Newton identities. This is symmetric in the factors and has the same degree $j$ in each. It descends to a polynomial of degree $j$ on binary forms. Indeed the pullback on that degree is injective by factorization, and the dimensions on both sides are $\binom{l+j}j$. The polynomial is invariant by equivariance and injectivity.

Choose such an invariant at one of the mixed tuples supplied by Section 2, and apply it to (2) with $Q$ variable. It is nonzero on the mixed space. Its tuple determinant exponent is $j$ times the original one. On $F_0$ the character is $\det^{lj}$. On $B$ it is $\det^{lj/2}$ by the invariant and scalar degree. Replacements from $B$ to $F_0$ vanish since adding any vector from $F_0$ in (2) makes no change. This is a highest vector of the third weight in (1), with $N=elj$. Taking common powers proves the assertion. $\square$
