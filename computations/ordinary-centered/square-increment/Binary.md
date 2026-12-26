# Separating a short interval of binary words

We record two elementary tools for [the coalesced lemma](Words.md). A binary column $(x,y)$ means the monomial $u^xv^y$ in the symmetric power of degree $x+y$. Multiplication and the [order-$k$ transvectant](../bounded-exceptions/Monomials.md#1-columns-and-projections) are equivariant for the diagonal $\mathrm{SL}_2$. We use order zero for multiplication.

## 1. Initial orders

Take two columns of fixed degrees $n,m$ and fixed total first exponent $D$. Their first exponents are $r,D-r$, where
$$
         \max(0,D-m)\le r\le\min(n,D).
$$
Let $P_k(r)$ be the scalar of the order-$k$ transvectant on this word. All output monomials at order $k$ are the same, with exponents $D-k,n+m-D-k$. Put $h=\min(n,m,D,n+m-D)$. The interval has $h+1$ entries.

**Lemma 1.** For $0\le k\le h$, $P_k(r)$ is the restriction of a polynomial of exact degree $k$. Hence the first $l$ orders, starting at zero, distinguish any $l$ distinct entries of this interval.

**Proof.** The total binary operators $E=u\partial_v$, $F=v\partial_u$ act by the sum on the two factors. On the indicated weight space the transpose action of $EF-D(n+m-D+1)$ on functions of $r$ is
$$
 \begin{aligned}
  \mathcal L f(r)
  &=(n-r)(D-r)(f(r+1)-f(r))\\
  &\quad+r(m-D+r)(f(r-1)-f(r)).
 \end{aligned}
$$
The missing boundary coefficients vanish. Equivariance gives $\mathcal L P_k=-k(n+m+1-k)P_k$, by applying $EF$ to the output monomial. The functional $P_k$ is nonzero since the order-$k$ map onto the irreducible of degree $n+m-2k$ is surjective and this output weight exists. On degree-$i$ polynomials the two forward terms of degree $i+1$ cancel, leaving leading multiplier $-i(n+m+1-i)$. These multipliers are distinct for $0\le i\le h$. Interpolation on the interval now gives the exact degrees. The evaluation matrix for orders $0,\ldots,l-1$ is a change of basis from a Vandermonde matrix. $\square$

## 2. One exceptional first exponent

**Lemma 2.** Consider binary columns of equal exponent sums $W\ge23$. Assume

* at least two first exponents are two, and all but possibly one first exponent are at most three,
* every first exponent is at most $B$, where $B\ge3$ and $3B+4\le W$,
* any two first exponents sum to at most $W/2$,
* no column degree exceeds $W$.

The projection to the binary invariant space is nonzero if $W$ is even or some column is off the diagonal $x=y$.

**Proof.** Discard zero columns. A subset of degree $W$ gives a scalar by multiplying within the two groups and contracting them fully. Assume no such subset exists. Order by decreasing degree $n_i=x_i+y_i$.

If $n_2+n_3>W$, the first three columns use more than $3W/2$ letters, with at most $3W/4$ first letters by the pair bound. Choose $a>3$ with $x_a>y_a$. The excess $c=n_2+n_3+n_a-W$ satisfies
$$
        c<x_2+x_3<y_2+y_3,\qquad n_2,n_3\ge c .
$$
Indeed $y_1>W/2-x_1\ge x_a$, and $n_2+n_a\le W$ by comparison with the disjoint pair $1,3$. Apply order $c$ to $2,3$ if its scalar is nonzero. Otherwise order $c-1$ has nonzero scalar by the [adjacent-order lemma](../bounded-exceptions/Monomials.md#2-adjacent-orders). Its output has more second than first letters, so order one against $a$ then works. In each case the subset of degree $W+c$ has been reduced by $(c,c)$. Multiply in that subset and in its complement and apply the final complementary contraction.

Suppose $n_2+n_3\le W$ and the positions after the first are not all proportional, or the whole list is diagonal with $W$ even. Use the [three-group proof](../three-groups/Three.md#3-the-projection-criterion), starting at the choice of the reserved pair. To detail the application, in the nondiagonal case reserve two nonproportional positions after the largest, choosing a diagonal and a nondiagonal one if any diagonal is present there. Otherwise in the all-diagonal case reserve any two. Put the largest in the complement and greedily add unreserved positions to the complement whenever its degree stays at most $W$. The remaining positions have sum $W+c$ with $c>0$. Every unreserved remainder has degree greater than $c$ and any two positions in the remainder leave degree at least $c$. At least three remain. For $c=1$ keep the reserved pair and merge the rest, using order one on the pair. A diagonal list has even $c$. With three positions each has degree at least $c$. With four or more and $c\ge2$, take two unreserved singletons and merge the rest, choosing an off-diagonal singleton if available. If all the unreserved positions in the remainder are diagonal, the reserved pair has off-diagonal sum in the nondiagonal case. The [three-group reduction](../three-groups/Three.md#1-orders-on-three-columns) applies since both exponent sums in the remainder are at least $c$. This argument allows zero first entries.

Finally let the positions after the largest be proportional in a nondiagonal word. Both exponent sums there are positive since $n_1<W$. Their ratio of second to first is less than $3/2$ since $W>3B$. At least one first entry there equals two. Ratio one would imply the full word was diagonal, so the ratio is $1/2$. Apart from the possible exceptional column all remaining columns are $(2,1)$. Their total degree including the exception is $3(W-x_1)/2\ge W+2$. Take the exception first if present, then ordinary columns until reaching $W+2$. The exception contributes at most $3B/2\le(W-4)/2$, so the excess $c$ is between two and four. At least six ordinary columns are available in the selected set, since $W\ge23$. Make three groups each of degree at least four, keeping the common unequal ratio. The same three-group reduction and final contraction apply. $\square$
