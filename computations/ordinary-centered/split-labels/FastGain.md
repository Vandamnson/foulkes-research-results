# The gain at the actual support

Keep the notation of [Gain](../sharp-increment/Gain.md). In particular $h=\sqrt K/\sigma$, $\sigma=\pi/\sqrt6$, $L=\log h$. For simplicity suppose $K\to\infty$, $m\ge (1+\epsilon)hL$ with any fixed $\epsilon>0$, and $e\ge Mh$ with a sufficiently large absolute constant $M$. Set
$$
 D_j=\langle P_j(m),W\rangle_m,\qquad
    Z=\sum_{u=0}^K\langle J_{e+u+1}(K-u,m),W\rangle_m
$$
for any genuine $\mathfrak S_m$-module $W$. We claim
$$
 Z\ \le\ (1-c\min(1,h^{-1}\exp(\beta e/h)))D_{K-1}.           \tag{1}
$$
Here one may always take $\beta=1$. More generally, take any fixed $\beta\ge1$ for which the following single estimate holds, with an implied constant uniform over the family of modules in use and $a_0=\lceil hL\rceil$,
$$
        D_{K-1-a_0}\ \le\ O(1)\exp(-\beta a_0/h)D_{K-1}.       \tag{2}
$$
The constant $c>0$ can depend on $\beta$ and the implied constant in (2). The proof uses the lengths of the partitions after the transposition in Gain, Section 3. No estimates for partitions at restricted length other than a union bound are necessary.

## 1. Partition bounds

Write $p(n)$ for unrestricted partitions and $q_0(n)$ for partitions without ones. From [Pair, Section 4](../sharp-increment/Pair.md#4-alternative-with-an-exact-exponential-rate) and the same estimate without $1-z$,
$$
        p(n)\asymp(n+1)^{-1}e^{2\sigma\sqrt n},\qquad
                     q_0(n)=O(p(n)/\sqrt{n+1}).
$$
Put $S=\sqrt X/\sigma$ for an integer $X\to\infty$. Uniformly for $|w|\le C S\log S$ with any fixed $C$, it follows that
$$
 p(X+w)\asymp p(X)e^{w/S},\qquad
 p(X+w-j)\le O(1)e^{-j/S}p(X+w)\quad(j\ge0).                   \tag{3}
$$
The constants here can be taken absolute for $X$ sufficiently large depending on $C$. The first statement follows by Taylor expansion with error $O_C((\log S)^2/S)$ in the exponent. For the second, at $Y=X+w$ use
$$
  2\sigma(\sqrt Y-\sqrt{Y-j})=
     \frac{j}{\sqrt Y/\sigma}
      +\frac{\sigma(\sqrt Y-\sqrt{Y-j})^2}{\sqrt Y}
           \qquad(0\le j\le Y).
$$
The second term absorbs the polynomial prefactor if $j>Y/2$, and that prefactor is bounded otherwise. To replace $\sqrt Y/\sigma$ in the first denominator by $S$ costs at most $O_C(j\log S/S^2)$, absorbed up to $o(1)$ by half the quadratic remainder, which is $\gg j^2/S^3$. This proves (3) with the convention of zero for negative indices.

By removing a part above $k$ and summing (3), the fraction of partitions of $X+w$ with largest part above $k$ is at most $O(S e^{-k/S})$. The same holds for length by conjugation. Fix a sufficiently large absolute $A$ so that each of these fractions is at most $1/4$ whenever $k\ge S\log S+AS$. We use $C=6$ throughout, except for (2) where a fixed larger constant depending on $\beta$ can be used.

## 2. Each standardization

At each standardization in [Gain, Section 1](../sharp-increment/Gain.md#1-full-tableaux-and-a-fixed-cutoff), discard $v>K$ since its contributions vanish, and use the actual $e$, so $X=K-v$ and $d=e-\tau\ge e-2h$. With $\mathsf p_m$ denoting partitions of length at most $m$, the supply at this standardization is $\mathsf p_m(X-1)$, and the difference between supply and charge is
$$
       [z^X]Q_d-\big(\mathsf p_m(X)-\mathsf p_m(X-1)\big),
\qquad
 Q_d=\sum_{\ell(\gamma)\le m} z^{|\gamma|+(\gamma_1-d)_+}.      \tag{4}
$$
When $X\le d$ this difference is the full supply. Assume henceforth $X>d$, so $S=\sqrt X/\sigma\to\infty$ uniformly, $S\le h$, $d\ge (M-2)h$. We show that (4) is at least
$$
              c_0\min(1,S^{-1}e^{d/S})\,\mathsf p_m(X-1)          \tag{5}
$$
for an absolute $c_0>0$. Since $m\ge (1+\epsilon)hL$, we have $m\ge S\log S+AS+2$ for all sufficiently large $K$.

If $d>S\log S+AS$, use only $\gamma$ at weight $X$ of length at most $m$ and largest part at most $d$. These contribute at least $p(X)/2$ by Section 1. Suppose instead that $d\le S\log S+AS$. Transpose $\gamma$ and add one to every part. This gives a partition $\eta$ with parts in $[2,m+1]$, and its weight in $Q_d$ is $|\eta|-\min(d,\ell(\eta))$. Use only terms with $|\eta|=X+d$ and
$$
           S\log S+AS\ \le\ k=\ell(\eta)\
                             \le S\log S+(A+1)S.
$$
All these lengths are at least $d$. After removing two from each part we need a partition at weight $X+d-2k$ with length at most $k$ and largest part at most $m-1$, with zeros restored as necessary. By Section 1 there are at least
$$
 \tfrac12 p(X+d-2k)\gg p(X)e^{d/S}/S^2
$$
choices for each $k$, with a fixed constant depending only on $A$. Summing over $k$ gives $\gg p(X)e^{d/S}/S$ choices.

In both cases the subtracted difference $\mathsf p_m(X)-\mathsf p_m(X-1)$ is at most $q_0(X)\ll p(X)/S$, by conjugation and cancellation of the factor for ones. Since $d/S\ge M-2$, choosing $M$ sufficiently large preserves at least half the preceding lower bound. This proves (5).

## 3. Retaining the faster rate after summation

For $\beta=1$, (5) implies (1) immediately because $S\le h$, $d\ge e-2h$. Suppose $\beta>1$ satisfies (2). In summing over all standardizations and Specht copies of $W$, at most half of $D_{K-1}$ can come from the range
$$
                     S>h/(\beta-B/L)                               \tag{6}
$$
with $B$ a sufficiently large fixed constant. Indeed there $S\asymp_\beta h$, and Section 1 applied to $X-1-a_0$ gives
$$
  \mathsf p_m(X-1-a_0)\gg_\beta e^{-a_0/S}\mathsf p_m(X-1)
        \ge \exp(-\beta a_0/h+B)\,\mathsf p_m(X-1)
$$
up to a fixed positive factor. The length restriction here loses at most $1/4$ by Section 1. Summing the left side over these standardizations costs at most $D_{K-1-a_0}$. By (2), (6) therefore contributes at most $O_\beta(e^{-B})D_{K-1}$ as claimed.

Away from (6), we have
$$
 \min(1,S^{-1}e^{d/S})
       \gg_\beta \min(1,h^{-1}\exp(\beta e/h))
$$
with a constant also depending on $B$. For $e\le2hL$ use
$d/S\ge(\beta-B/L)(e/h-2)\ge\beta e/h-2\beta-2B$.
For $e>2hL$ the left side is already one for large $h$. Standardizations with $X\le d$ retain the entire supply. This proves (1).

## 4. Application to both scalar charges

Use the framework of [Large](../sharp-increment/Large.md). Assume $E\ge(1+\epsilon)hL$ with fixed $\epsilon>0$, $Mh\le e\le(1+\epsilon/2)hL$, $m=N+1$, $W=A_e(m)$. Suppose (2) holds at rate $\beta$ and the same growth rate applies to the scalar estimates of Large at both ranks. Write $D_e(n)=\langle P_{K-1}(n),A_e(n)\rangle_n$ as there. The relative rank correction is
$$
 O(\exp(-\beta(E-e)/h))
                   =o\big(\min(1,h^{-1}\exp(\beta e/h))\big),
$$
even at $\beta=1$, by the two lower bounds on $E$ and $E-e$. Thus (1) pays for the rank correction with at least half its saving left at rank $N$.

The two terms of $\mathcal B$ cost at most $O(hL\exp(-\beta(1+\epsilon)L))D_e(N)$ together. Hence the saving also pays both terms uniformly if
$$
                \beta(1+\epsilon+e/(hL))\ \ge\ 2+\delta             \tag{7}
$$
for some fixed $\delta>0$. At $\beta$ arbitrarily close to $\sqrt3$ this covers $e\ge(2/\sqrt3-1)hL$ with any fixed $\epsilon>0$. At $\beta$ arbitrarily close to $\sqrt2$ it covers $e\ge(\sqrt2-1)hL$. The argument applies verbatim on any fixed summand or family of profiles for which the indicated scalar and rank estimates hold. $\square$
