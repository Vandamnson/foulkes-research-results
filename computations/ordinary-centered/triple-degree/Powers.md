# Relations among powers at two overlapping sites

Local draft in characteristic zero, pending independent review. We use paired derivatives as in [the four-site argument](../next-derivative/Four.md), but here no positivity is assumed in the first two sections. All statements allow arbitrary fixed auxiliary coefficient spaces. They apply to any finite-dimensional space of vector arguments.

## 1. A test using paired derivatives

For $s$ arguments $v_1,\ldots,v_s$ with $\sum v_i=0$ let $J_i$ be the ideal of the coordinates of $v_i$ in this polynomial ring. Call a polynomial high for exponent $N$ if it belongs to $\sum_i J_i^N$. A derivative on an oriented edge $ij$ adds a specified vector at $i$ and subtracts it at $j$. Its direction is arbitrary. A graph evaluation in degree $C$ takes $C$ such derivatives, with an independent choice of direction on every labeled edge. The valence counts multiplicities.

**Lemma.** Suppose $s\ge4$, $N\ge6$ and $0\le C\le N+1$. A form of degree $C$ is high if and only if every graph evaluation with all valences below $N$ vanishes.

One implication follows since one required coordinate survives. Conversely the edge directions span the centered space, so all evaluations together detect a form. The claim follows immediately for $C<N$. We consider $C=N+1$ first.

Suppose a vertex $i$ has valence $N$, and all other valences are below $N$. There are $N$ spokes oriented from $i$ and one edge $jk$ off $i$. For fixed directions the value is independent of how the other ends of the spokes are assigned, within the stated valence restrictions. To move one end from $u$ to $w$, use $iu=iw+wu$. In the correction term the valence of $i$ is $N-1$, and those at $u,w$ are respectively the old and new valences there. So the correction is zero.

All allowed assignments are connected by these moves. Each target has capacity $N-1$ less its incidence with the fixed off-edge. The total capacity exceeds $N$. First match the desired counts by moving from surplus to deficit. At fixed counts any transposition between two occupied targets can be performed using a vacant place. If one of those targets has a vacancy, move the other spoke there first. Otherwise use a third target as temporary storage.

The value is symmetric in the spoke directions, by independence of the assignments and commutation of derivatives. As a function of the off-edge it is linear in the edge direction and satisfies the oriented triangle relations. Indeed assign the spokes with at most $N-2$ at any endpoint, which works simultaneously for any off-edge. The identities $jk=jl+lk$ then give the assertion. Thus the value is a symmetric $N$-linear form of the spoke directions with values in linear functionals on variations fixing $i$. These variations are spanned by the off-edges, with the triangle relations sufficient since the edges to a fixed vertex give a basis in the position space.

Extend the linear functionals to the centered tuple and evaluate the symmetric slots on $v_i$, dividing by $N!$. This produces an element of $J_i^N$ realizing exactly the given evaluations. All spokes must hit those $N$ slots since the off-edge fixes $i$. Subtract these polynomials for all $i$. No graph with every valence below $N$ has been affected. Graphs with just one vertex of valence $N$ and all others smaller now give zero. When two vertices have valence $N$ and the maximum is $N$, they share at least $N-1$ edges. Split one common edge through a third vertex. In each summand only one vertex of valence $N$ remains, since the third now has valence at most three. Thus all evaluations of maximum valence at most $N$ vanish.

The only remaining graphs are stars with $N+1$ spokes, possibly all parallel. The same edge change shows their evaluations are independent of the targets when the other valences are at most $N$. Subtract a pure $(N+1)$st power tensor at the center, with normalization $1/(N+1)!$, for each possible center. The all-parallel case follows by splitting one edge through another vertex. This proves the lemma. For $C=N$ one needs only the star step with $N$ spokes and target valences at most $N-1$.

## 2. All relations are pairwise through degree $2N+1$

Let $s\ge5$, $N\ge6$ and $d\le2N+1$. On $s$ centered arguments suppose $\sum_i A_i=0$, with $A_i\in J_i^N$ of degree $d$. Then
\[
             A_i=\sum_{j\ne i}P_{ij},\qquad
             P_{ij}=-P_{ji},\qquad P_{ij}\in J_i^N J_j^N .        \tag{P}
\]
These pair terms are unique. In particular the powers are direct through degree $2N-1$.

Fix $i$ with $A_i\ne0$. Take its least degree $b\ge N$ at $v_i$. The leading coefficient on the other $s-1$ centered arguments has degree $C=d-b\le N+1$. It is independent of the elimination choice since changing the compensation only adds terms of higher degree at $i$. Take $C$ derivatives fixing $i$, with each remaining valence $c_t<N$. The only possible contribution of $A_i$ is now a degree-$b$ form at $i$. We can use $b$ more derivatives from $i$ to other positions within the remaining capacities because
\[
              \sum_{t\ne i}(N-1-c_t)
                    \ \ge\ 4(N-1)-2(d-b)\ \ge\ b .
\]
At total order $d$ every other summand vanishes. The last directions are arbitrary so the leading coefficient vanishes on the graphs of Section 1. It therefore belongs to the sum of the other powers on their centered tuple.

Lift each of these leading terms to the original tuple while keeping the indicated other power. For a term at $j$ use coordinates retaining $i,j$ and eliminate a third position. Include the $b$ letters at $i$. The lift belongs to $J_i^N J_j^N$. Subtract the lift from $A_i$ and add it to $A_j$. This raises the least degree in $A_i$ or eliminates it. Repeat to eliminate $A_i$ entirely.

For a fixed $i$ the sum $\sum_{j\ne i}J_i^N J_j^N$ is direct in these degrees. In a putative relation take the lowest common degree in $v_i$. Its coefficient is a relation among the other $J_j^N$ of degree at most $N+1$ on $s-1\ge4$ centered positions. Those powers are direct by S Section 4.1 since $N+1\le2N-2$, where S denotes [Separating high degrees](../cap-separation/Separation.md). This excludes any nonzero relation.

To obtain (P) simultaneously, apply the single-index elimination separately to the original relation for each $i$. It gives the unique decomposition $A_i=\sum_{j\ne i}P_{ij}$ into pair spaces. For skew symmetry we must still show that distinct **unordered** pair spaces are independent. Suppose their sum is zero. At $d=2N$ each term is a form of degrees $(N,N)$ at its pair. Take $N$ paired derivatives hitting each indicated position, compensating across three other vertices each touched fewer than $N$ times. Only the indicated pair can survive, and these derivatives fully polarize it.

At $d=2N+1$ a pair term is of degrees at least $(N,N)$ times at most one additional letter. For fixed $i,j$ first take a paired derivative between two other positions $u,w$. Also take $N$ derivatives hitting each of $i,j$, compensated at the other $s-2\ge3$ positions. Keep all counts away from $i,j$ below $N$. This is possible since $3(N-1)\ge2N+2$. Again only the specified pair can survive. The derivative fixing $i,j$ leaves degrees exactly $(N,N)$ or zero. Thus all derivatives of its pair term fixing $i,j$ vanish, so it depends only on $v_i,v_j$. For the two possible bidegrees $(N+1,N)$ and $(N,N+1)$ use the corresponding valences, keeping all other counts below $N$. These tests separate both bidegrees and prove independence. Applying this to $\sum_{i<j}(P_{ij}+P_{ji})=0$ proves (P).

## 3. Removing a possible high remainder

Let $s\ge7$, $N\ge6$, $d\le2N+1$ and $N+2(s-2)>d$. If a high form $W$ vanishes to order two at every zero site, it is zero. We will also use that if $W$ merely vanishes at all those sites then its first transverse derivative at a zero site is high on the other centered arguments.

Write $W=\sum_i A_i$ with $A_i\in J_i^N$. At $v_l=0$ the remaining terms sum to zero, so (P) gives unique skew pair terms $P_{ij}^{l}$ on that face. For two omitted positions $l,t$ the terms agree on the intersection when $i,j\notin\{l,t\}$. This follows from uniqueness on $s-2\ge5$ positions, since pair terms involving a zero site vanish there.

For each fixed $i,j$ the compatible terms have a common lift $P_{ij}\in J_i^N J_j^N$. Eliminate one position $k$ outside the pair. In these independent coordinates the pair powers leave at most one letter outside $i,j$. Thus the coefficients on the faces $l\notin\{i,j,k\}$ specify each monomial by choosing a face which does not remove any position of that monomial. Compatibility makes this well defined. To check the remaining face $k=0$, the difference restricts to zero on every further face outside $i,j,k$. There, after eliminating one more index outside the pair, every monomial still uses at most one other position. Thus this difference is zero by the same coefficient argument. Choose the lifts skew by using one order per pair.

Replace each $A_i$ by $A_i-\sum_{j\ne i}P_{ij}$. Their sum is unchanged, and each now vanishes at every zero site. At $v_l=0$, differentiate transversely. The derivative of $A_l$ vanishes and each other derivative retains its $N$th power by compensating at a position different from $i,l$. The result is independent of the compensation since the restriction vanishes.

If $W$ vanishes to order two these derivatives form a relation of degree $d-1\le2N$. The only possible terms in (P) are of degree $(N,N)$ on their pair. The derivative of each adjusted $A_i$ vanishes at every further zero position, by compensating away from that position. Hence each pair term is zero by restricting to one more zero position outside its pair and using uniqueness there. The pair term uses only the pair, so this restriction is faithful. Each adjusted $A_i$ therefore vanishes twice at every other zero site. Using $s-1$ independent arguments including $v_i$ would require degree at least $N+2(s-2)>d$. This proves both claims.
