# Interpolation at cofactor products

Use $n\ge3$ slots $v_j$ in a space $V$ of dimension $n-1$ and integers $b\ge n$. Put $p_i=(-1)^i\det(v_1,\ldots,\widehat v_i,\ldots,v_n)$ and $y_i=p_i v_i$, so $\sum_i y_i=0$. Write $Q_i=\prod_{j\ne i}v_j$. The interpolation map on polynomial-coefficient symmetric $(n-1)$-linear forms $C$ of coefficient multidegree $(b-1)^n$ sends $C$ to the tuple $C(Q_i)$ of marked degree $b-1$ at $i$, all other degrees $b$. We use the frame method of [Pointed §5](../pointed-interpolation/Pointed.md#5-a-rectangular-obstruction-and-its-symmetry).

## 1. A general frame prescription

Fix integers $r_j\ge-1$ and put $c=1+\sum_jr_j$. Let $R$ have degree $b-c+r_j$ at slot $j$. For any translation-invariant polynomial $P(t_1,\ldots,t_n)$ homogeneous of degree $n-1$, with degree $\le1+r_j$ in each $t_j$, the interpolation image contains
$$
             G_i=b_i p_i\prod_jp_j^{r_j}R,\qquad
          b_i=[\prod_{j\ne i}t_j]P .
$$
If $r_j=-1$ only index $j$ can have nonzero coefficient so the formula remains polynomial.

Indeed write $u=\sum_j t_j y_j$ on the dense open set where all $p_j\ne0$. The only ambiguity is the common translation. Prescribe
$$
     C(u^{n-1})=(n-1)!\prod_jp_j^{1+r_j}R\,P(t).
$$
At the prime $p_j$, solve with $t_l=0$ at a different index $l$. Cramer's rule gives denominator $p_m p_l$ for $t_m$, $m\ne l$, so the cap precludes a pole. These nonassociate irreducible determinants are the only possible poles. Rescaling any point by $h$ changes every $y_j$ by $h$, so reading the expression at fixed $u$ gives coefficient multidegree $(b-1)^n$. The stated value follows by extracting squarefree powers of $t$.

## 2. The exact factor needed for a missing last letter

Suppose $H=(\prod_jp_j)K$ is alternating and has degree $b-1$ in every slot. Then the tuple $(p_iH)_i$ lies in the image.

For odd $n$, take all $r_j=1$ in §1 and use a product of squared differences on a pairing outside $i$. Only the squarefree coefficient missing $i$ occurs, and it is nonzero.

For even $n$, $K$ is alternating as the product of all cofactors is symmetric. Unless $K=0$, its degree $b-n$ per slot is positive. At a fixed marked entry $i$ write $K=\ell(v_i)K'$ termwise and use
$$
                p_i\ell(v_i)=-\sum_{k\ne i}p_k\ell(v_k)
$$
on the $p_i$ factor inside the product of all cofactors. Each new summand of the desired entry has the form of §1 with $r_i=0,r_k=2$ and all other $r_j=1$. Choose distinct $l,m$ outside $i,k$ and use
$$
            P=(t_k-t_l)^2(t_k-t_m)
                \prod_{\{u,v\}}(t_u-t_v)^2 ,
$$
pairing the remaining indices outside $i,k,l,m$. Again only the coefficient missing $i$ occurs, nonzero. This gives the desired lift one entry at a time.

If also $\sum_i p_iD_{\widehat i}H=0$ where $D_{\widehat i}=\prod_{j\ne i}w\cdot\partial_{v_j}$, then $H=0$. Indeed $\sum_i D_{\widehat i}(p_iH)$ equals this expression, since two differentiations of any one minor in the common direction vanish and the terms differentiating a minor once cancel in pairs. Up to a common scalar this sum is the Fischer adjoint of the interpolation map applied to the tuple $(p_iH)_i$. Intersection of the image with the kernel of its adjoint is zero.

## 3. A labelled result at height one less than full

**Theorem.** Let $b\ge n\ge5$. For every letter type $\lambda$ of length $n-1$ with $\lambda_{n-1}\ge n$, every tuple of this type satisfying
$$
                     G_i=G_j\quad\text{upon }v_i=v_j
$$
is in the interpolation image, with the sole exception $b=n$ even and $\lambda=((n+1)^{n-1})$. In the exception the cokernel on compatible tuples is the one-dimensional sign representation of the slot permutations. Consequently interpolation is surjective on invariant tuples in all these types. These conclusions hold in every letter dimension, by stability of the multiplicity maps.

Work on the $n-1$ letter coordinates of the preceding sections, modulo the interpolation image. Write $e=b-n$. A spanning set for the types in the theorem consists of individual entries
$$
 [i;r;R]=\delta_i\,p_i\left(\prod_j p_j^{r_j}\right)R,\qquad
   \sum_j r_j=n-1,\qquad \deg_{v_j}R=e+r_j,                           \tag{1}
$$
where $\delta_i$ indicates entry $i$ alone. Here $r_j\ge0$ except that $r_i=-1$ is allowed if $e>0$. Indeed the matrix Cauchy realization by highest minors and changes of letters and slots gives a spanning set by products with $n$ minors of size $n-1$. Among these minors the count omitting $j$ is $r_j+\mathbf 1_{j=i}$, giving (1) by multidegrees. Conversely products with these minors have at least the indicated last part by their determinant twist. All subsequent equalities between classes are modulo the interpolation image.

A useful instance of (1) has $r_j\ge0$ everywhere. View $R$ as a linear combination of products of $r_j$ linear forms at each slot $j$, times an arbitrary polynomial of multidegree $(e^n)$. Pairing the forms with the $p_j$ factors gives $n-1$ letters evaluated at the vectors $y_j$. We can switch a letter at $j$ to the negative sum over all other indices since $\sum y_j=0$. Each switch changes the profile by moving one unit. Any factor of $R$ at $j$ can be chosen for this use whenever $r_j>0$, by polarization.

## 4. The scalar squarefree coefficients

Call $j$ high if $r_j>0$. We first give a construction on a set $B$ of at least two indices with $r_j\ge0$. Suppose
$$
             \sum_{j\in B}r_j\ge |B|,
$$
there are at least two highs in $B$, and some $r_j\ge2$. Then a product of $|B|$ differences $t_i-t_j$ within $B$ has degree at most $1+r_j$ at every $j$ and nonzero coefficient at $\prod_{j\in B}t_j$. Use a squared difference on two highs, including one with $r_j\ge2$. Attach all other highs in a chain starting at that one, one difference per edge. The high slots have used twice their number of degrees. The remaining capacity there is enough to attach each low as a leaf, since the total capacity on $B$ is at least $2|B|$. To extract the squarefree coefficient, each leaf and then each point on the chain must be taken from its incoming edge. The squared difference gives $-2$ up to sign. We may also use the construction when $B$ consists of an even number of highs all of $r_j=1$, by squared differences on pairs.

On a tree with vertex set $A$, the product of edge differences has nonzero squarefree coefficients at every monomial omitting one point of $A$. Indeed the choice of variables from the edges is unique by rooting at the omitted point and taking each new vertex from its incoming edge. The signs alternate along each edge. This includes the one-point tree with product one. Using such a tree on $A$ and the preceding construction on its complement $B$ yields, by §1 and the capacity bounds, a relation among the classes (1) at marks in $A$ alone. Here $B$ may be empty.

First take all $r_j\ge0$, with at least two highs and some $r_j\ge2$. Every low marked class vanishes, by a one-point tree there. If there are just two highs $h,k$, their classes with the same $R$ are equal. Take a tree joining $h$ to $k$ by an edge and attach the $n-2$ lows as leaves to them, using at most $r_h,r_k$ leaves respectively. This works since $r_h+r_k=n-1$.

With at least three highs, every class vanishes. To see this, first take a mark $h$ with some other $r_k\ge2$. Form a star with center $h$ and $r_h$ low leaves, available since
$$
              r_h\le n-1-(\#\text{highs}-1).
$$
The remaining set $B$ has at least two highs, one with $r_k\ge2$, and its $r$ sum equals its size. All low classes vanish, so the tree relation gives zero at $h$. If instead $h$ is the unique index with $r_h\ge2$, use all lows, now exactly $r_h$ of them. The remaining highs have $r_j=1$. An even number can be paired. At an odd number, at least three, subdivide one edge from the center to a leaf by one of these highs, using two of its degrees, and pair the rest. The extra high already has zero class by the previous case. This proves the assertion.

## 5. The exceptional profiles

If there is just one high index with nonnegative $r$, move one of its $n-1$ letters using $\sum y_j=0$. This gives only two-high profiles. For $r_i=-1$ and at least two highs, use the construction of §4 on the complement of $i$ and the one-point tree at $i$. Indeed the other $r$ sum is $n$. For $r_i=-1$ with a single high, move a letter from that high as in §3. The resulting terms have either two highs and $r_i=-1$, or one high and nonnegative profile. Thus all these cases reduce to two highs.

Suppose now all but one $r_j$ are one, with $r_l=0$. Moving a letter at $j\ne l$ gives the negative of the profile after moving that letter to $l$, with the same marked entry. Indeed every other term has $n-2\ge3$ highs and one $r_k=2$, already zero by §4.

For $e>0$, move a letter if necessary so $l=i$. The entry is then a multiple of $\prod_j p_j$, with residual degree $e$ at $i$. Replace $p_i\ell(v_i)$ there by the negative sum over the other indices, using one residual letter. This produces $r_i=-1$ and at least two highs, hence zero.

For $e=0$, switch two occupied letters by three successive moves through the empty index, leaving the empty index unchanged in the end. The resulting class changes sign. Therefore each class factors through the alternating product of the $n-1$ letters. This reduces it to
$$
                \delta_i p_i \prod_j p_j,
$$
up to a scalar, since $\det(y_j)_{j\ne l}=\pm\prod_jp_j$. This is exactly the rectangle in [Pointed, Theorem 2](../pointed-interpolation/Pointed.md#5-a-rectangular-obstruction-and-its-symmetry). Its tuples are compatible, and that theorem gives the stated exception.

## 6. Compatibility removes the two-high classes

Fix the two highs $h,k$. By §4 only marks $h,k$ need be considered, and these give equal classes for the same $R$. A move from $h$ to $k$ with $r_h\ge2$ changes the sign of the class. Indeed every other destination creates a third high and leaves at least one $r_j\ge2$ since $n-1\ge4$. The same holds in reverse. Thus all two-high profiles for this pair reduce to one fixed profile, say $r_h=n-2$, $r_k=1$, with the fixed mark $h$.

At that profile one can interchange any linear factors at $h,k$ without changing the class. Move the first factor from $h$ to $k$, then the other from $k$ back to $h$. Both moves have the negative sign just proved. Hence the class depends on $R$ only through its restriction to $v_h=v_k$. Indeed interchanges between the two sites and internal symmetry generate all permutations of the letter factors on the pair, so the class factors through multiplication there.

In a compatible tuple the difference of entries $h,k$ is zero at $v_h=v_k$. Every lift has this property. Of the reduced representatives only the chosen pair can contribute to this difference, since at that coincidence all $p_j$ outside $h,k$ vanish. Its contribution is
$$
              p_h^{n-1}p_k\,R\big|_{v_h=v_k}.
$$
The factor of minors is generically nonzero there. Thus the restriction of $R$ vanishes, so this representative vanishes in the quotient. Applying this to every pair leaves just the rectangular possibility from §5. The sign character in the exception contains no invariant vector. This proves the theorem. $\square$
