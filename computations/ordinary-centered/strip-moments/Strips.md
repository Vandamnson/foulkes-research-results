# A falling factorial bound for a sequence of strips

We use this estimate in [the ordinary comparison](Proof.md). It concerns ordinary symmetric group dimensions and does not require any of the preceding comparison results.

## 1. A dimension ratio

Let $\mu\subseteq\nu$ with $D=|\nu|\ge1$, $h=D-|\mu|$, and $H\ge\max(\nu_1,\ell(\nu))$. Write $f^\nu$ for the number of standard tableaux of shape $\nu$ and $d_\nu=f^\nu/D!$. Suppose $\nu/\mu$ can be removed by $r$ successive strips, each either horizontal or vertical. A horizontal strip has at most one box in each column and a vertical strip at most one in each row. Allow empty strips. Write $(D)_h=D!/(D-h)!$.

**Lemma 1.** For every integer $K\ge1$ there is the bound
$$
 \boxed{\quad
       \frac{d_\mu}{d_\nu}\frac{D^h}{(D)_h H^h}
          =\frac{f^\mu}{f^\nu}(D/H)^h
       \le \exp\!\big(C(K^2+K\sqrt D+rD/K)\log(2D)\big) .\quad}                \tag{1}
$$
Here $C$ is absolute. The full falling factorial is relevant even when $h$ is close to $D$. In particular, if $D\le a(\log a)^{10}$ and $r\le a^{.01}$, the right side is at most $\exp(a^{.8})$ for sufficiently large $a$ with $K=\lceil a^{1/4}\rceil$. This last statement includes $D=0$ by taking the left side to be one.

**Proof.** Separate the diagram into the intersection of the first $K$ rows and columns, the horizontal portions to its right in the first $K$ rows, the vertical portions below it in the first $K$ columns, and the remaining southeast diagram. Use the same cut for both shapes. Denote the lengths of the $2K$ portions by $n_i$ in $\nu$, $n_i-h_i$ in $\mu$. Put $l=\sum h_i$.

The southeast diagram of $\nu$ has both sides at most $D/(K+1)$. Each strip removes at most that many boxes there. Thus $h-l\le K^2+rD/(K+1)$. By the hook formula $d_\mu/d_\nu$ is the original hook product divided by the smaller one. At the intersection the ratio costs at most $(2D)^{K^2}$. The southeast hook products are exactly those for the two southeast subdiagrams. Branching gives $f^{\rm smaller}\le f^{\rm larger}$, so their ratio costs at most $D^{rD/(K+1)}$.

On a horizontal portion of length $n$, the product of row hooks alone is $n!$. The full hook product in $\nu$ exceeds this by at most a factor $\exp(C_1\sqrt D\log(2D))$. Indeed for $n\le\sqrt D$ bound each ratio by $2D$. For larger $n$, number the cells $j=1,\ldots,n$ from the cut. On the first half the log cost is at most $2D/n$ by summing all added leg lengths over distinct columns. On the second half the height of each column is at most $2D/n$, giving log cost at most $(2D/n)\sum_{i\le n}1/i$. In $\mu$ keep just the lower bound $(n-h_i)!$. The identical argument in the transposed diagram treats the vertical portions. This proves
$$
        \frac{d_\mu}{d_\nu}\le
          \exp\!\big(C_2(K^2+K\sqrt D+rD/K)\log(2D)\big)
                                        \prod_i(n_i)_{h_i}.                   \tag{2}
$$

Add one bin of size $D-\sum n_i$ with removal zero and omit empty bins. For $0\le v\le1$ put $I(v)=v+(1-v)\log(1-v)$ with $I(1)=1$. Uniformly for $0\le j\le n$,
$$
             \log((n)_j/n^j)=-n I(j/n)+O(\log(2n)).
$$
This follows by the two factorial estimates, also at $j=n$. Convexity of $I$ gives $\sum n_i I(h_i/n_i)\ge D I(l/D)$. Since $n_i\le H$ on the portions with removals, we obtain
$$
      H^{-h}\prod_i(n_i)_{h_i}
              \le \exp(O(K\log(2D)))\frac{(D)_l}{D^l}.
$$
Extending $l$ to $h$ on the right costs at most $D^{h-l}$. With (2) this gives (1). $\square$

**Remark.** If one uses only $H$ per removed box, then at $h=D$ the missing factor $D!/D^D$ can cost an exponential in $D$. Estimate (1) absorbs this loss up to the displayed error, uniformly in the mixture and order of the strips.

## 2. Application to inverse moments

Use the notation and hypotheses of [the coefficient estimates here](Coefficients.md), with the exact construction of [the previous coefficient calculation](../cycle-roots/Marks.md#3-normalization-and-centers). In a large color use $D$ for its size, $x^*=t/D$ with $t$ of density $e^{-t}t^D/D!$, and $r_1=a^{-100d}$. We have $D\ge\tfrac12a^{1-d}$. Each crossing factor is elementary or complete with center of modulus at least $(1+2\tau)H$ at $x^*=1$. Its homogeneous term of degree $j$ uses $(1/x^*)^j$. At most $a^{3\sigma}$ factors act on either shape, with $\sigma\le10^{-7}$, $\tau=a^{-\eta}$, $\eta=\sigma/10^{22}$, and $\sigma/10^{18}\le d\le\sigma/10^6$.

**Lemma 2.** The outside contribution to the normalized expectation in [the inverse moment formula (4)](../cycle-roots/Marks.md#3-normalization-and-centers) from any $|x_i^*-1|>r_1$ has absolute value at most $\exp(-a^{1-300d})$. The same bound holds with all phases arbitrary and the positive small-sign normalization. Require the site coefficient bound (6) of [the previous tail estimate](../cycle-roots/Marks.md#4-site-estimates-and-the-tails-of-the-integrals) on the inverse disks $|1/x_i^*|\le a^{100d}$ on every subshape. The bound is checked in [the coefficient calculation](Coefficients.md).

**Proof.** Expand strips by Pieri and take absolute values after summing the site terms at each remaining multidegree. For a small sign the sum of the crossing majorants with dimension ratios costs at most $\exp(a^{5\sigma})$ by [the positive Schur bound](../cycle-roots/Characters.md#5-from-a-taylor-polynomial-to-the-whole-scalar), since the number of factors times $D/(\tau H)$ is $O(a^{4\sigma+\eta}(\log a)^{10})$. For a large sign consider one chain of strip removals of combined degree $h$. The number of chains is at most $\exp(a^{.6})$ for large $a$. Indeed at each stage a subshape is specified by its first $\lceil\sqrt D\rceil$ rows and columns, each of length at most $D$. This accounts also for choices of strip degrees since a chain specifies them.

The strip term including its dimension ratio and full moment $D^h/(D)_h$ costs at most
$$
                       \exp(a^{.8}-\tau h)                                   \tag{3}
$$
by Lemma 1. This is where we permit chains occupying a macroscopic part of the diagram. At additional site degree $l\le D-h$, apart from the common site cost $\exp(a^{1-15000d})$ from the hypothesis, the additional full moment with its Cauchy saving is at most
$$
           a^{-100dl}\frac{D^l}{(D-h)_l}
          \le\left(\frac{\exp(1)D a^{-100d}}{D-h}\right)^l .                   \tag{4}
$$
Use the geometric mean of the largest $l$ factors of $(D-h)!$, and take value one for $l=0$. When $h\le D/2$, (4) is at most $(2\exp(1)a^{-100d})^l$. When $h>D/2$, its log is at most $Da^{-100d}$ by maximizing $s\log(\exp(1)D a^{-100d}/s)$ over positive $s$ and allowing the value zero. This is $o(\tau D)$, absorbed by (3). This latter absorption is performed separately on each color.

For the outside coordinate, $h\ge Dr_1/4$ now saves at least a constant times $\tau D r_1$ in the exponent, apart from the common errors. If $h<Dr_1/4$ and $l\ge Dr_1/4$, use (4). If both degrees are smaller, the relative tail after both moments is that of a gamma law of shape $D-h-l+1$ outside $D[1-r_1,1+r_1]$. Exponential moments at $\pm r_1/8$ give a loss of at least a constant times $D r_1^2$. All three savings dominate $a^{1-300d}$, $a^{1-15000d}$, the strip errors and the count of terms in logarithm. This proves Lemma 2. The same proof without an outside constraint bounds the absolute full sum after grouping site coefficients by $\exp(a^{1-14000d})$. $\square$
