# A first-row bound for ordinary Foulkes comparison away from adjacent degrees

Research draft, 1 January 2027. All representations are in characteristic zero. Independent mathematical review and formal verification are pending. The argument uses earlier research drafts listed below.

## 1. Statement

Let $b\ge a$ be positive integers, $\Lambda\vdash ab$, and write
$$
         S=[s_\Lambda]h_a[h_b],\qquad T=[s_\Lambda]h_b[h_a].
$$

**Theorem.** For all sufficiently large $a$, uniformly over $b\ge a+2$ and all heights,
$$
                  \boxed{\quad
               \Lambda_1\ge a+a^{.999}\quad\Longrightarrow\quad S\le T .
                         \quad}                                      \tag{1}
$$
There is no explicit onset. In particular a failure at these gaps would eventually have first row $a+o(a)$ along any sequence with $a\to\infty$.

The bound combines the following local assertion with three previous estimates. Write $g=b-a$. Pad the partition to $a$ rows when the height is at most $a$. For a row length $c$, let $\omega$ be the positive deficits $c-\Lambda_i$ in decreasing order, and let $\nu$ be the positive excesses $\Lambda_i-c$. Supply any missing parts by zero.

**Local assertion.** Assume $a\to\infty$ and
$$
       2\le g=a^{o(1)},\qquad
       \sum_{i\le a}|\Lambda_i-a|\le a^{1+o(1)},\qquad
              \#\{i\le a:\Lambda_i=c\}\ge a^{1-o(1)}.                \tag{2}
$$
Suppose there are indices $h,j$ with
$$
 \begin{split}
 500\le h\le a^{o(1)},\quad \omega_h\ge .6a,\qquad&
                      \omega_h-\omega_{h+1}\ge a^{1-o(1)},\\
 1\le j\le a^{.003},\quad \nu_j\ge a^{.998},\qquad&
                      \nu_j-\nu_{j+1}\ge a^{.997}.
 \end{split}                                                         \tag{3}
$$
Then eventually
$$
                          T\ge \exp(a^{.52})\, S .                     \tag{4}
$$
The gain in (4) is asserted under (2)–(3). Only the weak comparison in (1) is deduced for the entire first-row range.

## 2. From the local assertion to the theorem

Suppose (1) fails along a sequence with $a\to\infty$. By Pieri the source vanishes at height greater than $a$, so we may pad to $a$ rows. We use the following earlier results.

* The [polynomial gap estimate](../corner-response/Proof.md#1-statements) forces $g=a^{o(1)}$.
* The [distance bound](../leading-rows/Proof.md#the-proposed-bound) forces $\sum_{i\le a}|\Lambda_i-a|\le a^{1+o(1)}$.
* The [fixed-distance row estimate](../fixed-rank-polynomials/Proof.md#the-result) with distance $499$ now gives $\Lambda_{a-499}\le a^{o(1)}$.

At least half the rows have absolute deviation from $a$ at most twice the average. The number of integer lengths in that interval is at most $a^{o(1)}$. A most frequent length $c$ therefore has frequency at least $a^{1-o(1)}$ and $1+|c-a|\le a^{o(1)}$. This proves (2), and $|\omega|+|\nu|\le a^{1+o(1)}$.

The first $500$ parts of $\omega$ equal $a+O(a^{o(1)})$. Let $r$ be the number of parts at least $.6a$, so $500\le r\le a^{o(1)}$. The successive drops indexed from $500$ to $r$ sum to at least $.3a$ eventually. At least one provides the first cut in (3).

For the second cut, $\nu_1\ge a^{.999}-a^{o(1)}$. Let $p'$ be the number of parts at least $\nu_1/2$. Here $1\le p'\le a^{.001+o(1)}$, and the drops indexed from $1$ to $p'$ have total at least $\nu_1/2$. The largest drop is at least $a^{.998-o(1)}$, and the corresponding part is at least $\nu_1/2$. This proves (3). Equation (4) contradicts the assumed failures. $\square$

## 3. Proof of the local assertion

Assume $S>0$. We detail the split of the source because it is important that no condition on its occupations remains in (4). Set $\epsilon=(-1)^c,\ d=c-b,\ \alpha=(c^g,\omega),\ \beta=\nu$. The [determinant twist](../harmonic-restoration/Proof.md#6-what-remains-for-the-ordinary-comparison) gives
$$
             S=H_a^\epsilon(\omega,\nu;d),\qquad
             T=H_b^\epsilon(\alpha,\beta;d+g).
$$
These are dimensions of harmonic row highest spaces with the specified signed degrees and site character. Write $y$ for the $j$-th excess letter, $t_i$ for its degree at site $i$, and $K_i$ for the combined positive and negative degree at that site. Use the normalized monomial basis.

Apply the [occupation bound](../site-occupation-bounds/Proof.md#1-a-small-number-of-ordered-sites) with $\xi=.535,\ \eta=.005,\ C=110$. The size and rank assumptions follow from (2), since $a-\ell(\omega)-\ell(\nu)$ counts the rows of length $c$. The result is a space of dimension at least $S/2$ with the same harmonic highest conditions and signed degrees, the required character on all but $\lceil a^{.465}\rceil$ sites, and squared norm at most $a^{-110}$ in the region $\max K_i>a^{.54}$ on every unit vector.

Compress to this space the orthogonal projection onto the event
$$
                      \#\{i:t_i>a^{.437}\}>a^{.17}.
$$
Either the spectral space of eigenvalues at most $a^{-101}$ has dimension at least $S/4$, or the complementary space does. In the former case the union with the first bad event has squared norm at most $a^{-100}$ on unit vectors. The [sparse excess theorem](../sparse-excess-channel/Proof.md#1-statement) proves (4).

On the complementary space use [differentiation at the concentrated sites](Donors.md). This removes about $a^{.57}$ excess cells and creates a matching signed surplus on a small set of sites. The [quadratic transfer](QuadraticTransfer.md) moves two units at a time to a single new permutation class. Each transfer acts on the old site representation, preserving the harmonic equations. The [merging argument](Merge.md) then inserts the new deficit letters, recovers the required character on all sites and proves (4). This covers the second spectral space and proves the local assertion. $\square$

## 4. The adjacent gap

The construction uses nonnegative degrees $g$ and $g-2$ in the new letters on two classes of sites. Their distance of two prevents a single transfer from connecting the two classes inside the compressed operators. At $g=1$ the second degree would be negative. Using degrees one and zero would require a new estimate for the resulting transitions. The sparse case itself still applies at $g=1$. Neither the adjacent gap nor the unrestricted ordinary conjecture is resolved here.
