# Both parities of the two ternary weight differences

Companion to [the quadratic-core comparison](Proof.md). Let $F=\mathbb C^3$. For a polynomial type $\gamma$ let
$$
       u=\gamma_1-\gamma_2,\qquad v=\gamma_2-\gamma_3.
$$
The spread is $u+v$. We need many copies of a type in which one difference is sufficiently large and the two parities can be prescribed.

## 1. The estimate

Consider any sequence $a\to\infty$ of finite lists of positive degrees $p$ and nonempty partitions $\nu$ of sizes $n$. Degrees may repeat. Assume
$$
   \ell(\nu)\le p,\qquad \max p=o(a),\qquad
      \sum np\asymp a,\qquad \sum_{p<4}np=o(a) .                    \tag{1}
$$
Assume also that at each fixed degree $p$, apart from a bounded number of factors, those of degree $p$ have combined size $o(a)$. This is automatic in (3) of [the main proof](Proof.md#2-reduction-to-free-spaces) since at any fixed $p$ all factors except the pure one have at most $E$ sites in total.

Write
$$
            D_{\rm old}=\prod\dim\mathbb S_\nu\mathbb C^p,\qquad
            U=\bigotimes\mathbb S_\nu(\operatorname{Sym}^p F).
$$
For any nonnegative integer $m=o(a)$ and any fixed $\epsilon>0$, eventually $U$ contains at least $a^5 D_{\rm old}$ copies of one type satisfying
$$
             u+v\le\epsilon a,\qquad u\ge m,\qquad
                  u\equiv m\bmod2,\qquad v\equiv0\bmod2 .           \tag{2}
$$
Thus each copy contains spin $m$ by [the restriction argument](Proof.md#3-keeping-the-rotations).

Assume failures along a sequence. Pass to a subsequence on which either some single factor has constant $p\ge4$ and $n\asymp a$, or the total contribution from each fixed $p$ is $o(a)$. We will first construct, at reduced labels or reduced degrees, a submodule of spread at most $\epsilon a/2$ and dimension at least
$$
                          c a^{11}D_{\rm old} .                    \tag{3}
$$
At this stage the total core degree is common and is $O(a)$. There are $O(a^2)$ ternary types at a fixed total degree and each has dimension $O(a^3)$ by Weyl's formula. Thus a single type contributes at least $c' a^6D_{\rm old}$ independent highest vectors. We will inject its highest space into the original product, adding one fixed highest weight of spread at most $\epsilon a/2$, to impose (2). The choice of that weight may depend on the selected type.

## 2. A fact about planes of ternary forms

Fix $p\ge4$, $1\le h\le p$ and set $D=\binom{p+2}2$. There is an integer $w>0$ such that
$$
                  \mathbb S_{(w^h)}(\operatorname{Sym}^p F)
$$
contains each of the four special linear types with successive differences
$$
                         (0,0),\ (3,0),\ (0,3),\ (3,3).           \tag{4}
$$

We include the orbit details. We work on $h$-planes of ternary forms of degree $p$, in the dual of $\operatorname{Sym}^p F$. Start with the Fermat form and use $h-1$ further orthonormal vectors on mixed monomials, omitting also all six of pattern $(p-1,1,0)$. Use full cyclic orbits of size three and, for a remainder of one or two, Fourier combinations on the reserved orbit of $(p-2,2,0)$. There are enough orbits. Apart from the nine discarded monomials, at most one further monomial has shorter orbit. The number available in full orbits is at least $D-10\ge p-1$ and is a multiple of three. If there is no remainder the reserved orbit may be used in full.

The diagonal trace is constant across the three letters. Each off-diagonal unit has zero trace by the monomial test and because the terms in each Fourier vector differ by more than one replacement. Thus the Plücker vector is balanced. A traceless infinitesimal matrix preserving the plane must send the Fermat form into the plane. Comparing the six excluded coefficients and then the pure powers makes the matrix zero. Hence the projective infinitesimal stabilizer vanishes.

The projective stabilizer can be reduced to the center by a small perturbation followed by balancing. To justify avoiding finite symmetries, fix a nonscalar finite-order element of $\mathrm{SL}_3$. Each eigenspace on forms misses at least
$$
                        \sum_{j=0}^p\lfloor(j+1)/2\rfloor
$$
dimensions by varying exponents on two distinct eigenvalues with total $j$. The sum is at least nine for $p\ge5$. At four it is six, which exceeds the conjugacy class dimension four for a repeated eigenvalue. For three distinct eigenvalues at four, each of the ten cubic monomials extends to at most one quartic of the prescribed eigenvalue. Counting distinct cubic divisors, at most three quartics are pure and the rest have at least two divisors, so any eigenspace has dimension at most six out of fifteen.

The codimension of the fixed locus on the Grassmannian is at least the minimum missed dimension by [the complete multipartite graph estimate](../all-pairs/Orbit.md#1-a-choice-of-point). Thus in every case it exceeds the class dimension, which is at most six. Countably many proper closures suffice to cover the exceptional finite-order classes. Near the balanced plane the derivative of the balancing equations is positive definite on traceless Hermitian directions by the infinitesimal test. As in [the perturbation argument](../paired-sites/Pairs.md#1-a-balanced-choice), solve again after perturbation by the implicit function theorem. The projective stabilizer after balancing is compact by polar decomposition and norm minimality, hence finite by infinitesimal injectivity. Avoiding the indicated classes before balancing gives precisely the center. The nonzero balanced Plücker vector $z$ has closed affine orbit.

Here are details about degrees. The affine stabilizer of $z$ is a subgroup of the center. Every special linear type in (4) has trivial central character. Thus its matrix coefficients are regular on the orbit, by the algebraic homogeneous space description of the orbit as $\mathrm{SL}_3/\operatorname{Stab}(z)$. In particular each indicated type occurs under translation in the coordinate ring of the orbit, using the dual representation if necessary. Closedness allows extension by polynomials in the ambient Plücker space. By complete reducibility and homogeneous decomposition, one obtains a copy nonzero on the orbit in some homogeneous degree for each type. Pullback to ordered frames lands in the rectangular Schur module of that degree by matrix Cauchy.

The degrees of invariant polynomials nonzero at $z$ generate $q\mathbb Z$, where $q=3/\gcd(3,ph)$. Indeed their common scalar symmetry group is exactly the scalings of $z$ from its projective stabilizer, by closed orbit separation, as in [the bidegree argument](../paired-sites/Pairs.md#2-bidegrees-and-evaluation). There is a positive such degree and their additive semigroup contains every sufficiently large multiple of $q$. The four degrees obtained above are also divisible by $q$ by the central character. Multiplying by these invariants therefore gives a common $w$ for all four copies. The products on frames are in a domain. This proves (4). For a finite check at $p=4$ the [rectangular character computation](planes.py) gives the following multiplicities in the order of (4).

| $h$ | $w$ | $(0,0)$ | $(3,0)$ | $(0,3)$ | $(3,3)$ |
|---:|---:|---:|---:|---:|---:|
| 1 | 3 | 1 | 0 | 0 | 1 |
| 1 | 6 | 2 | 0 | 0 | 4 |
| 1 | 9 | 4 | 0 | 1 | 16 |
| 1 | 12 | 7 | 3 | 3 | 45 |
| 2 | 3 | 1 | 5 | 6 | 18 |
| 3 | 3 | 8 | 76 | 75 | 290 |
| 4 | 3 | 72 | 584 | 570 | 2716 |

In particular, divisibility by the central period alone does not give all four copies at the first step.

## 3. A linear number of sites in a fixed degree

Suppose one factor has $p\ge4$ fixed and $n\asymp a$. Write $\nu$ for its label. For some $h\le p$ the number $b_h=\nu_h-\nu_{h+1}$ of columns of height $h$ is of order $a$, passing to a subsequence. With $w$ as in Section 2 put
$$
                   l=1+\lceil m/3\rceil .
$$
Remove $wl=o(a)$ columns of height $h$ from this factor, obtaining $\nu^-$. We keep the same number of labels, replacing just this label temporarily. In the new dimension $D=\binom{p+2}2$,
$$
 \dim\mathbb S_{\nu^-}\mathbb C^D\ge c_1\dim\mathbb S_\nu\mathbb C^D,\qquad
 \frac{\dim\mathbb S_\nu\mathbb C^D}{\dim\mathbb S_\nu\mathbb C^p}
  =\prod_{i=1}^p\prod_{j=p+1}^{D}\left(1+\frac{\nu_i}{j-i}\right)
            \ge (1+n/D)^{D-p}.
$$
The first inequality follows by Weyl dimension since each successive difference retains at least half its value. In the product use $\prod_i(1+\nu_i/D)\ge1+n/D$. Here $D-p\ge11$ already at $p=4$. All other factors have at least their old dimension.

We check that spread at most $\epsilon a/2$ retains a constant fraction of this dimension. Degrees $p<4$ cost $o(a)$ even in full. On degrees $p\ge I$ for large fixed $I$ apply [the Casimir trace estimate](../full-rows/Spread.md#1-a-trace-estimate-with-a-restriction) with $B=\binom{p+2}2$. The sum of first terms is $O(\sum np(p+3))=o(a^2)$ by (1). The remaining terms are $O((\sum np)^2/I^2)$. Choose $I$ large enough for half the dimension at spread $\epsilon a/6$ on this product. On degrees $4\le p<I$ omit from the spread reduction all but the bounded number of factors per degree in Section 1, at cost $o(a)$ in spread. For each of the latter use the [successive-difference argument](../full-rows/Spread.md#2-fixed-dimension-and-bounded-pure-degrees), with its required invariant for every height at most $p$ supplied by (4). Explicitly leave fraction $\theta$ of each column count, rounding the number removed down to a multiple of the invariant width. The smaller label has size at most $\theta n+O(1)$ and dimension at least $\theta^{D(D-1)/2}$ times the initial ternary Schur factor dimension by Weyl's formula. Multiplying back the invariant columns is an injection equivariant for the special linear group in the matrix Cauchy domain. A fixed $\theta>0$ sufficiently small gives total spread at most $\epsilon a/2$ as claimed. This proves (3).

Take a type with the large multiplicity from Section 1. Restore the removed $wl$ columns by multiplying in the same matrix Cauchy domain, on the designated factor. Each block of $w$ columns can add any one of (4) to the two differences, using a core highest vector. Take $(3,0)$ for the first $l-1$ blocks. This ensures $u\ge m$. Use the last block to fix both parities. The added spread is $O(m+1)=o(a)$. Multiplication by the fixed product is injective on the whole factor and hence also after tensoring. It takes the chosen highest vectors to highest vectors since multiplication is equivariant. This proves (2) in the first case.

## 4. A linear total degree moving to large degrees

Now suppose each fixed degree contributes $o(a)$. Choose a threshold $I\to\infty$ sufficiently slowly that the sum below $I$ is still $o(a)$, by a diagonal choice. Call the remaining factors large. Write $N=\sum_{\rm large} n$ and $H=\sum_{\rm large} np$. Then
$$
                  H\asymp a,\qquad N=o(a),\qquad N\to\infty ,
$$
using $\max p=o(a)$ for the last assertion.

In each large factor reserve $k_p=4+\lfloor q p\rfloor$ core letters per site, for a small fixed $0<q<1/4$. Temporarily replace $p$ in the symmetric power by $p'=p-k_p$ without changing the label. Take $q$ so small that
$$
                 Q=\sum_{\rm large}n k_p=qH+O(N)
                      \le\epsilon a/2,\qquad Q\asymp a .
$$
This is possible on the chosen sequence. The new alphabet dimension $B=\binom{p'+2}2$ is at least a fixed positive multiple of $p^2$, so $B\ge2p$ eventually. On these modified factors the trace estimate of Section 3 gives $o(a^2)$ since the minimum $B$ tends to infinity. At least half the dimension has spread $o(a)$. All untouched factors have total degree $o(a)$.

### Dimension gain

The product of the ratios $\dim\mathbb S_\nu\mathbb C^B/\dim\mathbb S_\nu\mathbb C^p$ over large factors exceeds $a^{11}$ eventually. We detail uniformity when $I$ grows very slowly. Each ratio is at least $(1+n/B)^{B-p}$ by the preceding product formula.

* If any such $n\ge a^{1/4}$, the term of degree $50$ in the binomial expansion alone is at least a fixed positive constant times $n^{50}$ since $B\to\infty$ and $B-p\ge B/2$.
* Otherwise, if at least $H/2$ comes from $p<\sqrt a$, those large factors have total size at least $H/(2\sqrt a)$. Each ratio is at least $1+n/2$ by the linear term. The logarithm of their product is bounded below by a positive constant times $\sum n/a^{1/4}$ since $n<a^{1/4}$. This suffices.
* In the remaining case the factors with $p\ge\sqrt a$ have total size at least $H/(2\max p)\to\infty$. By the hook-content formula each box $(i,j)$ in such a label contributes $(B+j-i)/(p+j-i)\ge (B-p)/(p+n)\ge a^{1/3}$ eventually, since $n<a^{1/4}$.

This proves (3) on the reduced product.

### Restoring the reserved letters

We use four types in $\operatorname{Sym}^4(\operatorname{Sym}^4 F)$,
$$
         (16,0,0),\quad (13,3,0),\quad (11,4,1),\quad (10,5,1).     \tag{5}
$$
For completeness their multiplicities can be computed from
$$
  W(z_1,z_2,z_3)=[t^4]\prod_{i+j+k=4,\ i,j,k\ge0}
                       (1-t z_1^i z_2^j z_3^k)^{-1}.
$$
Extract $z^\gamma$ from $W\prod_{i<j}(1-z_j/z_i)$ for each of (5). For the four types in order the sums of signed coefficients are
$$
      1,\qquad 3-2,\qquad 10-5-7+3,\qquad 13-7-10+5 .
$$
Thus each multiplicity is one, also checked by [exact expansion](quartics.py). Their successive differences have the four different parities.

Regard the large factors as subspaces of polynomials in $N$ separate vector slots via a Young idempotent per group of $n$ slots. We use the ordinary tensor realization here, with no symmetry between different groups required. In $\operatorname{Sym}^N(\operatorname{Sym}^4 F)$ multiply each highest vector from (5) by the $(N-4)$th power of the highest quartic. This is multiplication in the symmetric algebra on quartics and is injective. Polarize to get a nonzero polynomial separately of degree four in all $N$ slots, symmetric in them. Multiply it further by the highest pure power of degree $k_p-4$ in each slot of its group.

The resulting polynomial is symmetric within every group. Its weight is obtained from (5) by adding $Q-16$ to the first part. **Pointwise multiplication** in the slot polynomial ring now takes the reduced product into the required product. Indeed it commutes with each group of slot permutations, so with each chosen Young idempotent. It is injective because the full polynomial ring is a domain. The untouched tensor factors are carried by the identity. This is a second multiplication, distinct from the earlier multiplication in the symmetric algebra on quartics.

Select one of the four possibilities to set the two parities of the chosen highest space from (3). The first difference increases by at least $Q-16$, which eventually exceeds $m$. The added spread is at most $Q\le\epsilon a/2$. This proves (2) also in the second case and completes the estimate. $\square$
