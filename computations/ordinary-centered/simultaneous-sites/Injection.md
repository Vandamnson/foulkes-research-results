# Simultaneous projection at a full rectangle

Local research draft for independent review, 15 December 2026. Work over $\mathbb C$ for the characteristic-zero characters. Write $1\le a<b$, $q=b-a$, $\lambda\vdash ab$ of length at most $a$, with zeros appended to length $a$. Define the ordered partitions
\[
 \alpha=(\lambda_i-b:\lambda_i>b),\qquad
 \beta=(b-\lambda_i:\lambda_i<b)\text{ in reverse index order}.
\]
Let $M=|\alpha|=|\beta|$, $r=\ell(\alpha)$, $l=\ell(\beta)$. Thus $M$ counts boxes moved from the $a$ by $b$ rectangle. Use
\[
                 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
\]

**Theorem.** Suppose $b$ is even and $M\ge2$. A sufficient condition for $S\le T$ is
\[
                b\ge M+2(q+l)-1,\qquad
                  \text{equivalently}\qquad M+2l\le 2a-b+1 .       \tag{1}
\]
A simpler sufficient condition for even $b$ is
\[
                              2M+2q-1\le b .                       \tag{2}
\]
There is no bound on the number of exceptional rows apart from the indicated numerical conditions. For odd $b$ the source vanishes if $M<a-1$. The injection here is on highest vector spaces for the ordinary comparison.

## 1. Removing source generators of degree one in each alphabet

Use [the mixed character identity](../mixed-center/Mixed.md) at base $b$ and [the harmonic description](../harmonic-products/Algebra.md). We restate the relevant realizations as in [the direct injection](../unequal-rows/Injection.md). Take alphabets $X$ of length $r$ and $Y$ of length $l$. At even $b$ the source is the joint highest space of weights $\alpha,\beta$ in site degree $a$ of the polynomial algebra on the modes
\[
                [Y^\mu X^\nu],\qquad |\mu|=|\nu|=k\ge0 ,
\]
killed by all the derivations induced by $\partial_{Y_j}\partial_{X_i}$ on single modes. Brackets denote **one** generator and are extended linearly in the enclosed polynomial. The total degree in each alphabet is $M$. For odd $b$ the analogous exterior product can use the constant mode at most once, so $M\ge a-1$ is necessary.

At even $b$ specialize $[1]$ to one, then send every mode $[Y_j X_i]$ to zero. This is injective on the source highest space. Indeed setting $[1]=1$ is injective at fixed site degree, by restoring its missing exponent in each monomial. The commuting derivations descend under this specialization, and their exponentials independently translate the degree-one modes by arbitrary constants. Although they also change higher modes, any numerical point can be translated to the slice with all degree-one modes zero. A joint invariant is determined by its restriction to that slice. Only modes through degree $M$ are needed for this argument.

These operations are equivariant for both letter groups. Decompose the resulting polynomial by its number $t$ of factors. Every factor uses $k\ge2$ letters in each alphabet, so $t\le\lfloor M/2\rfloor$. For each $t$ symmetrize these factors over $b$ sites with $b-t$ constant factors, by the symmetric tensor identification. This gives an injective equivariant realization as a polynomial $P(X,Y)$ in two arrays with $b$ columns each, symmetric under simultaneous permutations. Each monomial has the same total $X$ and $Y$ degree at each site, and this degree is zero or at least two. In particular a fixed monomial of the $X$ array has a coefficient $f(Y)$ involving only its occupied set $I$ of at most $t$ sites. Whenever nonzero, $f$ is highest of weight $\beta$ in $Y$.

The same argument proves $S=0$ for even $b$ and $M=1$ or $\max(r,l)>\lfloor M/2\rfloor$. Indeed each product of $t$ symmetric powers has length at most $t$ by horizontal Pieri. This vanishing is independent of (1), using the abstract factor decomposition before adjoining any constant sites. At $M=0$ use [the ground invariant lemma](../unequal-rows/Ground.md), as the source is one and the target has positive multiplicity. These observations also imply (2) from (1). If $S>0$ and $M\ge2$, then $l\le\lfloor M/2\rfloor$, so $M+2(q+l)-1\le 2M+2q-1$.

## 2. The target and its two projections

Add $q$ initial positive letters denoted by $A$, retaining $Y$ as the other positive letters and $X$ as deficit letters. Write the arrays of these variables as $A,Y,X$. The required positive weight is $(b^q,\beta)$, the deficit weight is $\alpha$, the site count is $b$, and at each site the positive degree exceeds the deficit degree by $q$. This follows by reversing alphabets in the mixed identity at negative site degree $-q$. The length condition is $q+l+r\le b$, true because $r+l\le a$.

Take a symmetric polynomial $D(A)$ of degree $q$ at every site, transforming as $\det^b$ for the $q$ letters. Its choice is made in Section 3 independently of $P$. Start with $D(A)P(X,Y)$. The site degrees and the weights are correct. There are two projections still needed.

* Let $R$ be the factorial-inner-product orthogonal projection onto the joint kernel of the raising operators from the $Y$ rows to the $A$ rows. Equivalently these are the polynomials invariant under $Y\mapsto Y+L A$ for arbitrary constant $l$ by $q$ matrices $L$.
* Let $H$ be the orthogonal projection onto the joint kernel of the contractions between the positive rows and $X$ rows.

Both projections respect the site degrees, site permutations, and the actions of the three separate letter groups. For the latter, the subspaces are invariant under their compact unitary subgroups and hence the orthogonal projections intertwine those actions and their complexifications. The second projection intertwines the entire positive letter group, so it preserves the additional raising equations imposed by the first. It follows that $H R(DP)$ belongs to the target highest space. We show it is nonzero whenever $P\ne0$, with the same $D$ for all $P$.

## 3. Ordered blocks and survival of the raising projection

Since $l\ge1$ and (1) holds, $b\ge M+2q$. Partition the $b$ sites in order into blocks of even lengths $m$ with $q\le m\le2q$. Indeed use blocks of the least even length $e\ge q$ and add the final even remainder to the last block. Its length is at most $2e-2\le2q$. On each block $B$ of length $m$ choose a nonzero symmetric polynomial $D_m(A_B)$ of site degree $q$ and determinant weight $m$, by [Ground](../unequal-rows/Ground.md). Let $D$ be the full average over site permutations of
\[
                                  D_*=\prod_B D_m(A_B).
\]
The average is nonzero since in the symmetric tensor identification it is the product of nonzero elements in the polynomial algebra on $\operatorname{Sym}^q\mathbb C^q$. Also
$\langle D,D_*\rangle=\|D\|^2$ since averaging is orthogonal projection. The same pairing holds for any relabeling of the ordered blocks.

Fix a nonzero coefficient $f(Y)$ of an $X$ monomial in $P$. The operator $R$ acts on the coefficient separately, since it acts only on positive letters. Put the occupied sites first in the order used for the blocks. Every monomial of $f$ has the same degree $k_i$ at site $i$, positive on the occupied initial segment and zero afterwards. Put $t$ for the length of that segment. We only need $k_i\ge1$ for $i\le t$ in this step.

Assign each of the $M$ occurrences of a $Y$ letter to a block **strictly later** than its site, with capacity $m$ for a block of length $m$. To do so, take the occupied sites backwards. For $i\le t$ the blocks following the block containing $i$ have combined capacity at least
\[
                       b-(i+2q-1)\ge M-i+1\ge\sum_{j=i}^t k_j .
\]
Every already assigned occurrence uses capacity in these same later blocks. This proves that the assignment can be completed. No condition on $\beta_1$ is needed.

For each monomial of $f$, we construct a raising-invariant polynomial with leading term $D_*$ times that monomial. The meaning of leading is the **smallest** value of $\sum_i i\,\deg_{Y_i}$, with $Y_i$ here denoting the whole column. Work one block $B$ of length $m$ at a time. Use $q$ dummy columns $Z$ with $q$ by $q$ top block $Z_A$ and remaining rows $Z_Y$. For every occurrence at $(j,i)$ assigned to $B$ take the corresponding factor in
\[
                  \det(Z_A)^m
                   \prod_{(j,i)\ \mathrm{assigned\ to}\ B}
                             \big(Y_{ji}-(Z_Y Z_A^{-1} A_i)_j\big).    \tag{3}
\]
Here $A_i$ is the initial part of column $i$. The expression is polynomial since there are at most $m$ denominators. It is invariant under simultaneous additions of $L A$ to $Y$ and $L Z_A$ to $Z_Y$. In the dummy columns it transforms by the $m$th determinant power under right multiplication.

The space of these relative invariants in $Z$ alone is an irreducible positive-letter module of label $(m^q)$ by Cauchy, with highest vector $\det(Z_A)^m$. Map it equivariantly to the positive polynomials on $B$ of site degree $q$, sending this vector to $D_m(A_B)$. This exists by semisimplicity because $D_m(A_B)$ is itself highest of this label in the full positive alphabet. Apply the map to the dummy coefficient space in (3), leaving the letters on the earlier sites as they are. This gives a raising-invariant polynomial. The term of zero $Z_Y$ degree becomes $D_m(A_B)$ times the product of the original letters. A term using $j'>0$ substitutions loses $j'$ letters of $Y$ on strictly earlier sites and gains exactly $j'$ letters of $Y$ inside $B$ by equivariance for the row torus. Its weighted sum of $Y$ degrees therefore strictly increases.

Multiply these polynomials over all blocks and then sum with the coefficients in $f$. All site degrees are correct, since replacing a letter $Y_{ji}$ by a coordinate of $A_i$ leaves the total positive degree there unchanged. The contribution at the original weighted sum is exactly $D_* f$ and every other term has strictly greater weighted sum. Even when a block supplies positions for earlier sites and also has its own occupied positions, all the changes have the same strict direction. Pairing this invariant with $D f$ thus gives
\[
                                \|D\|^2\,\|f\|^2>0 .
\]
Different values of the weighted sum are orthogonal in the monomial inner product. Consequently $R(D f)\ne0$. The choice of ordering in this test can depend on the chosen coefficient, since the symmetric polynomial $D$ was fixed once and for all.


## 4. Survival of harmonic projection

Let $F=R(DP)\ne0$. It remains a polynomial of $X$ degree $M$ without singleton sites, since $R$ acts only in the positive variables. Fix numerical $A,Y$ such that the matrix
\[
                           C=\begin{pmatrix} A\\Y\end{pmatrix}
\]
has every $q+l$ columns independent and $F$ is nonzero as a polynomial in $X$. This is possible by the intersection of nonempty Zariski open sets. Condition (1) permits [the restriction lemma](Restriction.md) with $h=q+l$, $n=b$. Hence $F$ is nonzero at some point of $CX^\top=0$.

All multiples of the entries of $CX^\top$ vanish on that set. They span the orthogonal complement of the joint harmonic kernel in each bidegree, by adjointness of multiplication and differentiation. Thus $H F\ne0$. This argument only needs the implication from membership in the ideal to vanishing on the set. The same linear map works on every vector of the source, proving injectivity and the comparison.
