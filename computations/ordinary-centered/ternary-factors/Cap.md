# A cap on the transverse degrees of highest vectors

Let $v_i=u_i+z_i$ with $u_i\in U$, $z_i\in Z$, $\dim U=l$, and let $f(v_1,\ldots,v_a)$ be nonzero, homogeneous of degree $b$ in each argument and total degree $t$ in the $Z$-letters. No symmetry in the slots is needed. Assume
$$
          \sum_i (L u_i)\cdot\partial_{z_i} f=0
                    \quad\text{for every }L:U\to Z.               \tag{1}
$$
This holds for a highest vector with the first $l$ coordinates in $U$. A profile records the separate $Z$-degrees $k_i$ of a nonzero multihomogeneous component of $f$.

**Theorem.** Let $0\le K<b$. If every profile has a slot of degree greater than $K$, then
$$
            t \ \ge\ \frac{b}{b-K}
                  + l b\sum_{m=b-K+1}^{b}\frac1m .               \tag{2}
$$
Also $t\ge(l+1)K+1$. In finite transverse dimension $R=\dim Z>0$ we additionally have
$$
           t\ \ge\ \prod_{m=b-K}^{b-1}
                       \left(1+\frac{1+l/R}{m}\right).            \tag{3}
$$
The estimates are simultaneous. Any one strict reverse inequality guarantees a profile with all $k_i\le K$.

## 1. Truncation on a minimizing profile

For $0\le x\le K$ put
$$
             E(x)=\min_{\mathbf k}
                         \sum_i(k_i-x)_+                         \tag{4}
$$
over profiles of $f$. This is continuous and piecewise affine. At a point of differentiability strictly between successive integers, let $j=\lceil x\rceil$ and choose a minimizing profile. Set $S=\{i:k_i\ge j\}$, $s=|S|$. Then $E'(x)=-s$ by comparison with the affine function for this profile.

Take the coefficient of a single monomial in all coordinates of the slots outside $S$ and differentiate exactly $j$ times in the $Z$-coordinates at each slot in $S$. Choose the monomial and differential multi-indices so that a witnessing monomial of the selected component survives. Distinct monomials that survive have distinct outputs, so this gives a nonzero polynomial $g$ in the $S$ slots. It has degree $B=b-j$ per slot and total $Z$-degree
$$
                     e=\sum_{i\in S}(k_i-j)
                       = E(x)-(j-x)s .
$$
Under the hypothesis $e\ge1$, since at least one $k_i>K\ge j$.

Crucially $g$ still satisfies (1) on $S$. These extractions commute with the terms of (1) indexed by $S$. A surviving outside contribution from $i\notin S$ would require a profile of $f$ with outside degrees $k_h+\mathbf1_{h=i}$, all inside degrees at least $j$, and their sum one less than before. Its cost in (4) would be smaller by
$$
                    1-(k_i+1-x)_+>0
$$
because $k_i<x$. Thus there is no such contribution.

## 2. The available weights

Take a nonzero full highest vector in the span of the $\mathrm{GL}(U)\times\mathrm{GL}(Z)$-orbit of $g$. Indeed (1) is preserved by this group. Among the nonzero weight components in the span, one of lexicographically largest weight is killed also by the upper transfers internal to each block.

Its weights form a weakly decreasing sequence by the two-letter $\mathfrak{sl}_2$ strings. At most $s$ entries are positive. To see this directly when the coordinate rank exceeds $s$, take the first $s$ coordinate rows of the matrix of the $s$ vectors to be independent. The highest equations allow adding arbitrary combinations of them to any later coordinate row. Thus the polynomial is independent of those later rows on this dense set.

Since the $Z$-weight $e$ is positive we have $s\ge l+1$. The first $l$ entries of this weight sum to $sB-e$ and the remaining at most $\min(R,s-l)$ entries sum to $e$. Comparison of averages gives both
$$
                   e\le(s-l)B,\qquad
                   e\le \frac{R}{R+l}sB.                         \tag{5}
$$
Already $j=K$ gives $t\ge(l+1)K+1$ when $K>0$. The case $K=0$ is immediate.

## 3. Integration

The first bound in (5) yields, almost everywhere,
$$
 E(x)\le -(b-x)E'(x)-l(b-\lceil x\rceil),
\quad
 \frac{d}{dx}\!\left(\frac{E(x)}{b-x}\right)
            \le-\frac{l(b-\lceil x\rceil)}{(b-x)^2}.
$$
Using $E(0)=t$, $E(K)\ge1$ and
$$
       \int_{j-1}^j \frac{b-j}{(b-x)^2}\,dx=\frac1{b-j+1}
$$
gives (2).

For the second bound set $\alpha=R/(R+l)$. Throughout $j-1<x<j$ the second part of (5) gives
$$
        -\frac{E'(x)}{E(x)}
                    \ge \frac1{\alpha(b-j)+j-x}
$$
wherever the derivative exists. Hence $E(j-1)\ge E(j)(1+1/(\alpha(b-j)))$. Multiplication proves (3).

In fact the proof of (3) only needs $e$ supported on at most $R$ rows of the highest weight in Section 2. One may take $R$ to be the number of letters of $Z$ appearing in the original highest vector, regardless of ambient dimension.
