# When a row or a column almost reaches a crossing factor

This is the character estimate for [the ordinary comparison](Proof.md). The problem is to include factors from both long rows and long columns **on the same alphabet**, with a gap in side lengths much smaller than the side length itself. The area may exceed the common side scale by a power. We work with class averages as in the [two-color recurrence](../fixed-sites/Marks.md#21-the-expansion). The new estimate assigns a weight to each cycle and another weight to each of its remaining positions.

## 1. Statement

Fix $0<\sigma\le10^{-5}$ and
$$
 \sigma/10^{18}\le d\le \sigma/10^6,\qquad
 \eta=\sigma/10^{22},\quad \theta=\sigma/10^{25},\quad
 \tau=a^{-\eta},\qquad a^{1-\sigma}\le H\le 2a^{1-\sigma}.
$$
Use at most two independent alphabets, with power sums $q_{ij}$ of degree $j$ in color $i$. Each color is designated large or small. Use shapes $\nu_i$ of sizes $D_i$, with both sides at most $(1-4\tau)H$, and with
$$
 D_i\le B_i/8,\qquad
 B_i=\begin{cases}8a(\log a)^{10}&\text{large},\\
                   8a^{1-10^5d}&\text{small}.\end{cases}
$$
This includes all subshapes with the designations unchanged. Write $d_\nu=f^\nu/|\nu|!$ for the dimension of the Specht module divided by the factorial, and put
$$
 \mathcal P_{\boldsymbol\nu}(F)=
 \left(\prod_i d_{\nu_i}^{-1}[s_{\nu_i}]\right)\exp\left(\sum_i q_{i1}\right)F .
$$

Use a log $G=\sum_{l\ge2}G_l$ of homogeneous power-sum polynomials of total degree $l$. Assume
$$
           \|G_l\|_1\le a^{1-l+200dl},                                        \tag{1}
$$
where the norm sums absolute coefficients. Singletons $q_{i1}$ in $G$ are allowed only on small colors. We also allow a separate term of degree two of norm at most $a^{-2+400d}$ with arbitrary singletons. In the application this includes the degree-two contraction.

Let $R$ be a product of at most $a^{2\theta}$ factors of either form, in either alphabet $X_i$,
$$
             \prod_{x\in X_i}(1-x/C), \qquad
             \prod_{x\in X_i}(1+x/C)^{-1},\qquad |C|\ge(1+2\tau)H .
$$
Repetitions and empty products are allowed. For a series $F$, let $F[z]$ multiply degree $l$ by $z^l$.

**Lemma 1.** For all sufficiently large $a$, with these complex parameters,
$$
 \begin{aligned}
  \log\mathcal P_{\boldsymbol\nu}(e^G R)&=J_0+J_R,\qquad
               J_0=\log\mathcal P_{\boldsymbol\nu}(e^G),\\
  |J_0|&\le a^{1-16000d},\qquad |J_R|\le a^{2\sigma}.                         \tag{2}
 \end{aligned}
$$
These are holomorphic logs from zero coefficients and zero reciprocal centers. For removal of a corner of either color, holding the arrays and centers fixed, each log changes by at most $a^{-8000d}$. At real parameters the logs are real. There is no lower bound on either area.

## 2. Permutations with a distinguished letter

For each subset $A$ of the labels of the two shapes put $S_A$ equal to the group algebra element for
$$
                    \exp(\textstyle\sum q_{i1}+G[u]) R[z].
$$
Take the prescribed degree in each color given by the label counts in $A$, multiply by their factorials and send power sums to uniform class averages. In products, distribute the labels into disjoint subsets. The first exponential of singletons represents unused labels. In the remaining log each monomial $g_\lambda q_\lambda$ specifies a block, with a typed list of cycles $\lambda$, including possible fixed points. Its weight on a prescribed set of labels is $g_\lambda$ times the product of the color factorials times the joint class average. Here $g_\lambda$ includes its powers of $u,z$. For the root log the only types are individual cycles and we write the coefficient as $r_{il} z^l$, so that
$$
                 l|r_{il}|\le a^{2\theta}((1+2\tau)H)^{-l}.                   \tag{3}
$$
Represent in the unitary tensor product of the two Specht representations. By the Frobenius formula $S_A$ acts on each restricted type by the normalized coefficient of that type. At the full set the scalar is $\mathcal P_{\boldsymbol\nu}(e^{G[u]}R[z])$.

For a permutation $\pi$ on typed ordinary positions and possibly one distinguished label $i$ outside $A$, put
$$
 M_\pi(A)=\sum_\phi \pi_\phi S_{A\setminus\operatorname{im}\phi}S_A^{-1}
$$
where $\phi$ runs over color-preserving injections of the ordinary positions into $A$. We use inverses either when proved to exist or as Taylor series at zero with constant term the identity. For a closed pattern, meaning no distinguished letter, the normalized trace at the full set is the insertion of its power sums divided by the scalar before insertion. On adding one new label $i$ of color $k$, the ratio $S_{A+i} S_A^{-1}$ is the identity plus the sum over blocks and choices of a cycle of color $k$ in each block. The term is $l' g_\lambda M_\pi(A)$, where the chosen cycle of length $l'$ uses the distinguished $i$, all other positions being ordinary. This follows by counting orders with a prescribed member of the cycle.

For a moving distinguished letter $i$, remove its predecessor $x$ from the pattern, so $\pi=(i\,x)\pi^-$ with $x$ omitted from $\pi^-$. With $J_i=\sum_{b\in A,\ \mathrm{color}(b)=k}(i\,b)$,
$$
 M_\pi(A)=J_i M_{\pi^-}(A)
       -\sum_b M_{(i\,b)\pi^-}(A)
       -\sum_{\lambda}\sum_{l'} l'g_\lambda M_{\pi^-(\lambda,l')}(A).          \tag{4}
$$
The first sum uses ordinary positions of color $k$ in $\pi^-$. The last sum splices the chosen cycle into the distinguished cycle of $\pi^-$, adding the other cycles separately. To see this, multiply on the left by $J_i$. A transposition can strike an unused letter, a named letter, or the disjoint block containing the struck letter. The last case orders that block with a marked member in its chosen cycle, giving exactly $l'$ as above. This is [the marked recurrence (6)](../fixed-sites/Marks.md#22-a-maximum-argument). The proof allows fixed points inside blocks. The content formula gives $\|J_i\|\le(1-4\tau)H$ by placing $i$ last in the restriction order.

## 3. First bound with the crossing factors absent

Take $z=0$, $|u|\le2$, and put $\rho=a^{-10000d}$. We prove
$$
 \|M_\pi(A)\|\le \rho^{v(\pi)}\prod_k B_k^{j_k},\qquad
           \|S_{A+i}S_A^{-1}-1\|\le a^{-17000d}.                              \tag{5}
$$
Here $v$ counts all moving positions including the distinguished one, while $j_k$ counts ordinary positions of color $k$ and $j=\sum j_k$.

As in [the original maximum argument](../fixed-sites/Marks.md#22-a-maximum-argument), assume inverse ratios have norm at most two up to a given subset size. Take the maximum of one and the first normalized norms in (5) over those subsets and all patterns with nonempty injection sets. Fixing an ordinary singleton first costs at most $2D_k/B_k\le1/4$ times that maximum, by restoring the deletion ratio on the right. For a nonempty closed pattern fix an image first, making it distinguished on the smaller set, with the same cost. A fixed distinguished letter can be omitted. Thus at a maximum above one we may suppose all positions move and there is a distinguished letter.

For $j\ge a^{1-\sigma/2}$, condition on the image sets by color and the set used for the distinguished cycle. This averages classes on at most three disjoint sets of total size $j+1$. A cycle containing a particular prescribed letter is uniform on its set. On every restricted shape the [diagonal hook estimate](../fixed-sites/Marks.md#1-a-bound-from-diagonal-hooks) and entropy bound the product of their norms by
$$
                      (3C H/(j+1))^{(j+1)/2}.
$$
The deletion ratios cost at most $2^j$ and there are at most $\prod D_k^{j_k}$ injections. This gives a normalized bound below one since $H/(j\rho^2)=o(1)$.

For smaller $j$ the first two costs in (4), relative to the maximum, are bounded together by
$$
            H/(B_k\rho^2)+ j/(B_k\rho^3)=o(1).
$$
Indeed deleting $x$ loses at most two moving positions, and a collision loses at most three compared to the original pattern. For a block of degree $l$ the inserted positions except for the struck letter supply $l-1$ factors $B_k$ of their respective colors in the weight ratio. Each of those positions either moves, supplying $\rho$, or is a small singleton, supplying the stronger saving $B_{\rm small}/a$. The struck letter replaces $x$ in a moving cycle even when the struck cycle is a singleton. Thus the total cost from the ordinary array in (1) is bounded by
$$
              \sum_{l\ge2} l\, a^{201dl}(a^d\rho)^{l-1}=o(1).
$$
We used $8(\log a)^{10}\le a^d$ for sufficiently large $a$. The separate degree-two term costs $O(a^{-1+402d})$. This excludes a maximum above one.

In the forward ratio an entire block with no singletons supplies $\rho^l$ in place of $\rho^{l-1}$. If it has a singleton besides the distinguished position there is the stronger saving $a^{-10^5d}$ there. If only the distinguished position is fixed, the other $l-1$ positions move and $l\ge3$. These bounds give the second inequality in (5), closing the induction from the empty set. The successive ratios act by the scalar quotients on branching edges. Taking logs near one and summing gives the first log bound in (2) on $|u|\le2$ with room to spare.

## 4. Weights for short patterns in the full series

Put $H_0=(1-2\tau)H$, $L=\lceil a^{10\sigma}\rceil$ and $K=2L+1$. Work first with formal Taylor coefficients in $u,z$. Use the sum of their operator norms weighted by $2^p(1+\tau)^q$ at bidegree $(p,q)$, truncating at total degree $K-j$ for a pattern of $j\le K$ ordinary positions. Products obey the usual convolution bound when both series are known through the required order.

Assign the following weight $w(\pi)$ by multiplication over cycles.

* A closed cycle of color $k$ and length $l$ contributes $B_k H_0^{l-1}$.
* The distinguished cycle contributes $H_0^{l-1}$ for length $l$, including the distinguished letter in $l$.

We claim the truncated norm of $M_\pi(A)$ is at most $w(\pi)$. Assume single-deletion inverse ratios have norm at most two through degree $K$ up to a given subset size, taking the maximum as before but with $j\le K$. For a closed pattern, making one label distinguished removes precisely $B_k$ from the weight, so costs at most $1/4$ of the maximum including the inverse ratio. The shorter pattern is available to one more order. Empty patterns and a fixed distinguished letter are handled as before. In (4), shortening a moving distinguished cycle removes exactly $H_0$. A collision inside that shortened cycle splits off a closed cycle, changing the weight relative to the original by $B_k/H_0^2$. A collision with a closed cycle joins it to the distinguished cycle and costs $1/B_k$. Thus the first two terms cost at most
$$
  \frac{(1-4\tau)H}{H_0}+
             K\max_k(B_k/H_0^2+1/B_k)\ \le\ 1-2\tau+o(\tau)                   \tag{6}
$$
times the maximum. The split formula still applies if either resulting cycle has length one.

For a block of size $l$ with $b$ cycles the spliced pattern has $j-1+l$ ordinary positions, at Taylor cost $l$. It therefore stays inside the available truncation whenever the term is needed. The weight ratio is
$$
                 H_0^{l-b}\prod_{\text{unstruck cycles}} B_{\mathrm{color}} . \tag{7}
$$
The same expression applies to an attachment at a new letter in the forward ratio. Dividing (7) by $a^{l-1}$ supplies $H_0/a\le a^{-\sigma+d}$ per excess position of a cycle over one. For an unstruck singleton the factor is $B_{\rm small}/a\le a^{-10^5d+d}$. For each unstruck nonsingleton absorb the factor $B_k/a\le a^d$ into its excess positions. Thus each of the $l-1$ factors on average saves at least $a^{-20000d}$, in the sense that the product is at most $a^{-20000d(l-1)}$. The separate degree-two term again costs $O(a^{-1+402d})$. The ordinary array costs at most
$$
                \sum_{l\ge2} l a^{201dl} a^{-20000d(l-1)}
                          \le a^{-19000d}.
$$
Finally a root block has just one cycle. The cost from (3) is at most
$$
            a^{2\theta}\sum_{l\ge1}
              \frac{(1+\tau)^l H_0^{l-1}}{((1+2\tau)H)^l}
                  \lesssim \frac{a^{2\theta}}{\tau H}=o(a^{-19000d}).           \tag{8}
$$
These costs are $o(\tau)$, proving the weight bound by (6).

In the forward ratio the pattern for a block of size $l$ has $l-1$ ordinary positions and needs order $K-l$. Hence (7)–(8) give a norm bound $a^{-18000d}$ through degree $K$ for its difference from one. The truncated geometric series for the inverse proves the induction hypothesis at the next size. This proof does not suppose that the full series is already nonzero.

For the scalar of the full shape let $J_R^*$ be the Taylor polynomial through total degree $K$ of the formal log difference between full and site-only scalars. In the logarithmic derivative $z\partial_z$, a term $l r_{il} z^l$ multiplies the normalized trace of $M_{(l)}$ of that color, needed only through degree $K-l$. Since every retained term has positive $z$-degree, division by that degree costs at most one. By (8) we get
$$
                   \|J_R^*\|\lesssim\sum_i B_i\frac{a^{2\theta}}{\tau H}
                                    \le a^{3\sigma/2}.                        \tag{9}
$$
The norm here uses the same radii $2,1+\tau$. Its variation along each branching edge is at most $4a^{-18000d}$ by the truncated forward ratios, once with and once without roots.

## 5. From a Taylor polynomial to the whole scalar

On $|u|\le2$, $|z|\le1+\tau$ consider
$$
          F(u,z)=\frac{\mathcal P_{\boldsymbol\nu}(e^{G[u]}R[z])}
                           {\mathcal P_{\boldsymbol\nu}(e^{G[u]})}.
$$
Section 3 proves analyticity. Expand the root factors in Schur functions and bound the skew coefficients in absolute value by using $|z|$ and replacing each reciprocal center by the negative of its modulus. This makes the elementary and complete expansions positive by Pieri. For a subshape obtained by deleting $h$ boxes the normalized site scalar divided by the full normalized site scalar costs at most $\exp(2h a^{-17000d})$ by (5). The remaining dimension factors are exactly the ratios of $d_\nu$ in $\mathcal P$ with the site log omitted. Thus we can include this cost by multiplying the absolute reciprocal centers by $\exp(2 a^{-17000d})$. Even after including $|z|$, the effective denominators are at least $(1+\tau/2)H$.

For one complete series with denominator $C'>0$ the normalized value on a subshape $\xi$ is at most $\prod_j(1-\xi_j/C')^{-1}$ by [the single inverse factor estimate](../short-suffix/Dual.md#2-a-single-inverse-factor). For an elementary series apply this to the transpose. Each bound is at most $\exp(D_i/(\tau H))$ by summing lengths divided by the gap. They multiply as upper bounds, by expanding the first part of the product at all subshapes before applying the next factor, as in [the Schur majorant](../durfee-interval/Roots.md#2-a-uniform-majorant). We obtain
$$
                         |F|\le\exp(a^{3\sigma/2}).
$$
The same bound holds for $\exp(J_R^*)$ by (9). The two agree through total degree $K$ at zero. On $|u|,|z|\le1$ their absolute difference is therefore at most
$$
          2\exp(a^{3\sigma/2})\sum_{p+q>K}2^{-p}(1+\tau)^{-q}
                              \le\exp(-a^{9\sigma}).
$$
This remains negligible after division by $\exp(J_R^*)$. Taking the log of the quotient near one proves (2) and the corner estimate by (9) and the edge estimate just after it. Real parameters give real Taylor logs and a positive quotient. This proves Lemma 1. $\square$

**Why two bounds are needed.** The first bound permits large patterns and controls the denominator on the full parameter disk. The second uses the side length itself for each additional position in a cycle. Its collision cost grows with the number of named positions, which is why the Taylor cutoff precedes the use of those weights.
