# Restricting polynomials with no terms of degree one at a site

Local research draft, 14 December 2026. Independent review pending. Work over the complex numbers.

Let $n>t\ge1$, let $D$ be a $t$ by $n$ matrix with all maximal minors nonzero, and put $K=\ker D\subseteq\mathbb C^n$. Let $y_i$ be a vector in a fixed finite-dimensional space $Y$ for $1\le i\le n$. A polynomial in these $n$ vectors is called supported on at most $l$ sites if each of its monomials uses at most $l$ indices $i$. The set of indices may vary among the monomials. The degree at a site is the total degree in that site's coordinates.

**Lemma 1.** Suppose every monomial of $G$ is supported on at most $l$ sites, and every site degree in every monomial is either zero or at least two. If
\[
                         n\ge 2t+2l-1,                            \tag{1}
\]
then restriction to $K\otimes Y$, given by $\sum_i D_{ji}y_i=0$ for every $j$, is injective on this space of polynomials. The degree of $G$ is unrestricted.

**Proof.** It suffices to prove that if $G$ vanishes on $K\otimes Y$ then it is zero. Take its homogeneous part of degree $m$, and let $T$ be its symmetric multilinear polarization. Each argument is in $\mathbb C^n\otimes Y$. If the arguments are supported on individual sites, $T$ vanishes whenever a site occurs exactly once or when more than $l$ distinct sites occur. These assertions follow by expanding coordinate monomials. By polarization $T$ vanishes on $(K\otimes Y)^m$. Take $l$ to be the actual largest support size among the monomials in this homogeneous part. We may suppose it is positive, so $m\ge2l$.

Fix $l$ labels $S$ and choose $t$ pivot labels $P$ disjoint from $S$. There is a basis $v_i$ of $K$ indexed by $i\notin P$, with $v_i-e_i$ supported on $P$. Indeed solve using the invertible submatrix $D_P$. Let $K_S$ be the span of $v_i$ for $i\in S$. Projection to the coordinates in $S$ gives an isomorphism $K_S\to\mathbb C^S$.

Fix $m-l$ arguments in $K_S\otimes Y$. The remaining $l$ arguments can be taken arbitrarily, and the evaluation is still zero. To see this, free the $l$ positions one at a time. Initially all are in $K\otimes Y$. At each step, by multilinearity take previously freed arguments at single sites and the other still constrained arguments of the form $v_i\otimes y$. Fix a vector $y$ in the position being freed and view the value there as a linear functional of its $\mathbb C^n$ factor. It kills $K$ by induction. Its support is contained in $S\cup P$ together with at most $l-1$ further labels, since an index outside that union could occur only once. The complementary set has at least $t$ labels by (1). Every functional annihilating $K$ is in the row space of $D$, in which a functional vanishing on $t$ distinct columns must be zero. This proves the inductive step.

Now use one of the freed arguments at each label of $S$. In the remaining $m-l$ positions any term involving an outside label would use more than $l$ labels and is zero. Only the projections to $S$ matter. These projections are arbitrary by the isomorphism for $K_S$. Thus all components of $T$ using exactly $S$ vanish. Varying $S$ eliminates the largest support, and descending on support size proves the assertion. The constant term follows by evaluating at zero. $\square$

The first $m-l$ arguments were restricted to a space of dimension $l$ in the site coordinates. Freeing all $m$ positions without this step would require $n\ge 2t+m-1$, which is much stronger for large site degrees.

## An alternative when every occupied site has high degree

**Lemma 2.** Let $G$ have all site degrees either zero or at least $h\ge2$, with maximum support $l>0$. Restriction is also injective if
\[
                   n\ge l+t+\max\{t,\lceil lt/(h-1)\rceil\}.      \tag{2}
\]

Use $S,P$ and the $m-l$ arguments as above. For each $i\in S$ choose a set $P_i$ of $t$ labels outside $S\cup P$, so that each outside label occurs at most $h-1$ times among these sets. This is possible by cycling through the available labels in consecutive blocks of length $t$. In the remaining $l$ positions take the arguments at labels $i\in S$ corrected into $K$ using $P_i$ as pivots, one position for each $i$. Any summand using a pivot in some $P_i$ is zero, since that label occurs at most $h-1$ times even after counting the other positions, which are supported on $S\cup P$. Thus only the uncorrected arguments at all $l$ labels remain. The rest follows as in Lemma 1. The same condition works at each smaller support. $\square$

Neither criterion asserts necessity. For example, when $t=1$, $n=3$ and all $y_i$ are scalar, the polynomial $2\sum_i y_i^4-(\sum_i y_i^2)^2$ vanishes on the plane $\sum_i y_i=0$. Its support bound is two, and (1) would require five sites.


### A necessary bound for uniformity in degree

If $n\le 2l+t-1$, there is always a nonzero kernel polynomial of degree $2l+1$ with support at most $l$, even for scalar variables. Choose a nonzero row combination $u$ of $D$ vanishing at $t-1$ specified labels. Its support has size $n-t+1\le 2l$. Set $p_j=\sum_i (u_i y_i)^j$. Consider
\[
        G=[z^{2l+1}]\exp\left(\sum_{j\ge2}
                    \frac{(-1)^{j-1}}{j}p_j z^j\right).
\]
Each monomial has the stated support and no site of degree one. On $K$ we have $p_1=0$, so that the exponential becomes $\prod_i(1+u_i y_i z)$ and the requested coefficient is zero. Keeping only a single nonzero coordinate with $u_i\ne0$ gives the coefficient of $z^{2l+1}$ in $(1+u_i y_i z)\exp(-u_i y_i z)$, which is nonzero. In particular the uniform threshold (1) is sharp at $t=1$. For larger $t$ this leaves a gap of $t-1$ sites. This obstruction concerns the restriction lemma alone.

## A different criterion allowing degree one and large supports

The following generalizes the sum-zero argument in [Bounded.md, Section 1](../dual-count/Bounded.md). Suppose $Y$ has dimension $s>0$.

**Lemma 3.** For any $G$ homogeneous of fixed total degree in the site vectors $y_i$, suppose every nonzero multidegree component has its maximum degree repeated at least $ts+1$ times. Then restriction to $K\otimes Y$ is injective on their direct sum. No invariance under the permutations or degree condition at the other sites is required.

**Proof.** Let $G\ne0$. Among all occurring multidegrees take the lexicographically smallest sorted list in increasing order. Relabel the sites and the corresponding columns of $D$ so that this list occurs in that order. Write $q=ts+1$, and call the first $n-q$ entries $\alpha$. The chosen multidegree is the unique one with prefix $\alpha$. Otherwise the last $q$ entries would still have the same total but would include a value below their previous common value, contradicting minimality after sorting. Nor can there be a lexicographically smaller prefix, since sorting only decreases lists lexicographically.

Take arbitrary vectors at the first $n-q$ sites and multiply them by independent variables $z_i$. Start the last $q$ vectors at a tuple satisfying the equations on those sites alone. Add linear corrections in $z$ on any $t$ of the last $q$ sites so that the full tuple satisfies the equations. This is possible by the minor hypothesis. In $[z^\alpha]$ only the chosen component survives, evaluated with the last $q$ vectors uncorrected.

For generic last vectors, the $q$ tensors $D_i\otimes y_i$ in dimension $ts$ have any $ts$ of them independent. Indeed for any prescribed $ts$ indices one can put each of the $s$ basis vectors at $t$ sites and use the maximal minor hypothesis on each group. The simultaneous nonvanishing then follows from density. Thus there is a linear dependence among all $q$ tensors with every coefficient nonzero. Rescaling by those coefficients puts the last vectors on the required locus. Since the chosen component is multihomogeneous there, its vanishing on that locus forces its identical vanishing, a contradiction. $\square$

This lemma can apply even when all sites are occupied. It cannot simply be combined additively with a lower bound from Lemma 1, since independent restrictions on two separate spaces need not be independent on their sum.

