# A bound on the heights seen by a random set of sites

This supplement gives a dimension-free bound for a fixed vector, including entangled tensors and arbitrary spectator spaces. All representations are unitary over $\mathbb C$. This is a research draft awaiting independent review.

## 1. Result

Partition $N$ tensor positions into $n\ge 2$ sites of at most $B$ positions each, allowing empty sites. Work in any representation of the symmetric group on the positions. Suppose the vector $f$ uses only partitions of length at most $p$. Sample $m\le n$ sites uniformly without replacement. For a sample $S$ let $I(S)$ be its set of positions, and let $Q_S$ be the orthogonal projector onto the types of the symmetric group on $I(S)$ of length greater than
$$
                         mp/n+3\delta m .
$$
For $0<\delta\le1,\ m\delta^2\ge4B,\ B\ge1$, we have
$$
             \boxed{\displaystyle
             \mathbb E_S\|Q_S f\|^2
                   \le \frac{6 B^3}{m\delta^3}\|f\|^2 .}              \tag{1}
$$
It suffices to consider positive $N$. The same result holds for first row lengths by twisting with sign. In applying Schur–Weyl duality one can group the tensor positions in symmetric powers before sampling. The group on all sampled positions need not preserve the symmetries within the sites, but its central projectors do.

## 2. A marked position

We use the [Jucys–Murphy content identity, equation (1.3)](https://arxiv.org/pdf/0907.2719#page=2). In a partition $\nu$ of size $s$ the sum of the transpositions of the last position with all other positions has eigenvalues $\nu_j-j$ at removable rows $j$, with multiplicity $f^{\nu-e_j}$, the tableau count after that removal. This follows by ordering the marked position last and counting standard tableaux. Write $f^\nu$ for the full tableau count.

Fix a position $i$, condition on the selection of its site, and use the operators
$$
   A=-\sum_{\substack{k\in I(S)\\k\ne i}}(i\,k),\qquad
   C=-\frac mn\sum_{k\ne i}(i\,k).
$$
Restrict to the full isotypic summands of height at most $p$. These are preserved by both operators, and $C\le cI$ with $c=mp/n$ by the content identity.

For any fixed vector $u$ one has, under this conditioning,
$$
                \mathbb E\|(A-C)u\|^2\le6m B^2\|u\|^2.                \tag{2}
$$
Indeed the site sums of negative transpositions applied to $u$ have norm at most $B\|u\|$. The marked site's coefficient changes by $1-m/n$, and each other coefficient in the mean changes by $(m-1)/(n-1)-m/n$. The total absolute change is at most two. The variance of the sum sampled from the remaining sites is at most $2(m-1)B^2\|u\|^2$. For example subtract the mean of those vectors. Distinct centered draws have nonpositive expected inner product since the centered sum is zero, so even $(m-1)B^2\|u\|^2$ suffices.

Let $P_{i,S}$ project onto $A\ge c+\delta m$. The operators need not commute. Instead integrate the negative derivative of $e^{-t(A-c)}P_{i,S}e^{t(C-c)}$ to obtain
$$
 P_{i,S} f=\int_0^\infty e^{-t(A-c)}P_{i,S}(A-C)e^{t(C-c)}f\,dt .
$$
The left exponential on this projection has norm at most $e^{-t\delta m}$. The input to $A-C$ is deterministic and has norm at most $\|f\|$. Taking the norm in the space of square-integrable random vectors inside the integral as an upper bound, (2) gives
$$
     \mathbb E\big[\|P_{i,S}f\|^2\mid i\in I(S)\big]
                      \le\frac{6 B^2}{m\delta^2}\|f\|^2 .             \tag{3}
$$

## 3. How much of a tall type is visible

For a fixed sample write $s=|I(S)|\le m B$. The sum of the $P_{i,S}$ over $i\in I(S)$ is central in the sampled group algebra, since conjugation permutes the summands. On a type $\nu$ of height $l>c+3\delta m$, consider its last $q=\lceil\delta m\rceil$ rows. Each of these rows has index $j>c+2\delta m$, since $j\ge l-q+1$. Its width is at most $s/j\le B/(2\delta)$, so $j-\nu_j\ge c+\delta m$.

We give the dimension estimate explicitly. For removable row $j$, the tableau ratio is
$$
 \frac{f^{\nu-e_j}}{f^\nu}=\frac{b_j}{s}
           \prod_{k\ne j}\left(1-\frac1{b_j-b_k}\right),
             \qquad b_j=\nu_j+l-j.                                   \tag{4}
$$
For completeness, the formula $f^\nu=s!\prod_{i<j}(b_i-b_j)/\prod_i b_i!$ follows by the branching recurrence. Its value at zero is one, with zero rows allowed. The proposed ratios in (4) vanish at nonremovable or zero rows and sum to one. To see the sum, expand
$x\prod_j(1-1/(x-b_j))$ at infinity. The coefficient of $1/x$ is $\binom l2-\sum b_j=-s$, which is the sum of its finite residues, the negatives of the candidate ratios times $s$.

For the last $q$ rows discard in (4) the factors with $k\le l-q$. They are greater than one. The remaining expression is the tableau ratio for the bottom subpartition multiplied by its size divided by $s$. Thus the retained rows have total probability at least $q/s$. By the marked-position spectrum and the trace, the central sum on this type has scalar at least $q\ge\delta m$. On all other types it is positive semidefinite. Consequently
$$
          \delta m\, Q_S\le\sum_{i\in I(S)}P_{i,S}.
$$
Every position has inclusion probability $m/n$. Summing (3) with this factor and using $N\le nB$ gives (1). $\square$

## 4. Two alphabets

If the same sites carry two alphabets with tensor positions of their own, apply (1) to each and use the sum of the two losses. The two isotypic projections commute. On a subspace of dimension $D$, summing over an orthonormal basis shows that some sample retains rank at least $(1-12B^3/(m\delta^3))D$ on the simultaneous good projection. If the two original heights have sum at most $n(1-8\delta)$, the sum of the two sampled heights there is at most $m(1-2\delta)$.

For an irreducible full type $\lambda$ and a remaining type $\mu$, a sampled type of height $j$ implies $l(\lambda/\mu)\le j$ in the notation of the [restoration theorem](Proof.md#1-statement). Indeed a nonzero Littlewood–Richardson coefficient gives a skew tableau with at most $j$ different entries, strictly increasing down each column. Thus the height slack is exactly of the kind needed there.
