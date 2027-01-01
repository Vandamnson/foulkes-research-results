# Ordinary Foulkes below the sharp threshold for the unrestricted increment

Work in characteristic zero. For $b\ge a\ge4$ let
$$
 \begin{gathered}
  \lambda_b=(ab-B-p,B,\nu),\qquad p=|\nu|,\quad q=\nu_1,\\
  S_b=[s_{\lambda_b}]h_a[h_b],\qquad
  T_b=[s_{\lambda_b}]h_b[h_a].
 \end{gathered}
$$
Use zero for missing parts and for multiplicities at an illegal label. Keep $a,B,\nu$ fixed when changing $b$. Write
$$
 K=B-a-1,\qquad N=a-1,\qquad E=N-q,\qquad
        h=\frac{\sqrt{6K}}{\pi},\qquad L=\log h .
$$
Our results are asymptotic as $K\to\infty$. Logarithms are natural.

**Proposed Theorem 1.** For every fixed $\epsilon>0$, uniformly at every height and every gap, for all sufficiently large $K$,
$$
       \boxed{\qquad E\ge(\sqrt2+\epsilon)hL
                     \quad\Longrightarrow\quad S_b\le T_b.\qquad}     \tag{1}
$$
Thus the leading coefficient in a sufficient condition on $E$ in units of $\sqrt K\log K$ is at most $\sqrt3/\pi$. For example, for any fixed $0<c<\pi^2/12$ one may take
$$
                 K\le c\, E^2/(\log E)^2
$$
as $K,E\to\infty$. Indeed $hL\le(\sqrt{6c}/\pi+o(1))E$ on this range.

For many boxes below the second row there is a further improvement. The [joint orbit estimate](Dense.md) gives $S_b\le T_b$ for
$$
                   E\ge(1+\epsilon)hL,\qquad p\ge10^5 hL^3          \tag{1a}
$$
for all sufficiently large $K$, with $\epsilon>0$ fixed. The numerical multiplier in this size assumption is a sufficient choice.

To see why the distinction between two increments matters, let $V_N$ be the sum-zero representation of the permutation group on $N$ letters and put
$$
       J=T_{a+1}-S_a,\qquad
       I_N(K,\nu)=\dim\big(\operatorname{Sym}^K V_N^*
                    \otimes S_\nu V_N^*\big)^{\mathfrak S_N}.
$$
The [marked-site theorem](../marked-restriction/Proof.md#1-the-restriction-theorem) gives $S_{a+1}-S_a\le I_N(K,\nu)$ in the range used below. So $J\ge I_N(K,\nu)$ is stronger than the ordinary comparison at the adjacent step. The two inequalities have different ranges.

**Proposed Theorem 2.** Fix $K$. Call $E_*(K)$ the least nonnegative integer $u$ such that for every $E\ge u$ and every partition $\nu$ of width $q\ge2$ with $\ell(\nu)\le a-2$, we have $J\ge I_N(K,\nu)$ at
$$
                        a=E+1+q,\qquad B=a+1+K .
$$
Only $a\ge4$ and legal diagonal labels are required in this definition. For large $K$ this threshold exists and is attained by $\nu=(2)$. More precisely, put $v=3L-\log 2$. Then
$$
 \boxed{\quad
 E_*(K)=\left\lceil hv-\frac{3v^2}{2\pi^2}
                    -2+\frac{9}{\pi^2}
                     +O\left(\frac{L^3}{\sqrt h}\right)\right\rceil .
 \quad}                                                            \tag{2}
$$
At $E=E_*(K)-1$ only the two-box partition violates the estimate. The error inside the ceiling can have either sign. The formula need not decide the rounding for a particular $K$.

The leading constant $3\sqrt6/(2\pi)$ for this stronger question is therefore sharp. Theorem 1 gives a smaller sufficient constant for the ordinary conjecture. We do not claim optimality in (1) or give a numerical onset. The unrestricted comparison remains open here.

## 1. Main ingredients

1. When $p/h\to\infty$, the [large-partition argument](Large.md) proves the stronger adjacent inequality already at the scale of (1) if $K-E\ge2$. The [support decomposition](Singleton.md) separates labels occurring once from those occurring more often. It gives a product of two scalar generating functions. [Growth](Growth.md) uses that product to compare different degrees and ranks. A [partition estimate](Gain.md) gives a relative saving of order $1/h$ at each shape. Finally [balanced weights](Weights.md) absorb the supports too small to use the product estimate.
2. When $p=O(h)$, deleting two specific entries from a standard tableau gives a gain of order $p$ over the earlier positive-site estimate. The [horizontal-pair argument](Pair.md) proves the stronger inequality for $E\ge h(3L-\log p+C)$, where $C$ depends only on the bound on $p/h$.
3. For fixed $p$, the [transition calculation](../logarithmic-barrier/Proof.md) locates the sign change using the actual mixed-site series of both spaces. The [constant term](../logarithmic-barrier/Constant.md) gives the precision in (2). For Theorem 1 at $p=O(h)$ we use the earlier ordinary comparison at small transverse area, which allows $E$ below this change of sign.

## 2. Proof of the ordinary comparison

The diagonal gives equality. If $\ell(\nu)>a-2$, the source vanishes by Pieri. If $q\le1$ use the [binary and column cases](../polarized-quotient/Comparison.md#5-endpoints). Otherwise the diagonal is legal since
$$
       a^2-2B-p\ \ge\ a(E-1)+2q-2K-2>0
$$
for large $K$ under (1), by $p\le(a-2)q$.

It suffices to work along arbitrary sequences of parameters. Any infinite sequence of violations would have a subsequence with $p/h$ bounded or one with $p/h\to\infty$.

If $p/h$ is bounded, then $a\ge E\ge(\sqrt2+\epsilon)hL$ gives $p/a\to0$ and $B=o(a^2)$. Apply [the linear area comparison, Theorem 2](../linear-area/Area.md#1-results), whose hypotheses $p\le a/64$ and $B=o(a^2)$ hold eventually without a bound on the gap.

Suppose $p/h\to\infty$. For a step $i=a+1+j\le B$ put $B'=B-j$ and $K'=K-j=B-i$. If $K'-E\le1$, then $K'+q\le a$, so
$$
                   T_i-T_{i-1}\ge S_i-S_{i-1}                        \tag{3}
$$
by the [first-difference theorem](../last-power/Proof.md). Otherwise $K'\ge E+2\to\infty$. With $h'=\sqrt{6K'}/\pi$ we have
$$
              E\ge(\sqrt2+\epsilon) h'\log h',\qquad
                            p/h'\ge p/h\to\infty .
$$
Thus [the large-partition estimate](Large.md) applies at the shifted adjacent step with tail $(B',\nu)$. This works simultaneously for every such $j$ for large $K$, since a choice of failing shifts would itself give a sequence satisfying the hypotheses.

As in [positive-site propagation](../growing-row-sum/Proof.md#4-propagating-the-difference), multiplication by the $j$th power of the first linear bracket preserves the positive-site kernel and carries these classes to the step at $i$. The diagonal legality check also holds at $B'$. The result and the marked-site bound give
$$
              T_i-T_{i-1}\ge I_N(K',\nu)\ge S_i-S_{i-1}.
$$
For $i>B$ the source stays constant and the target is nondecreasing, by the same propagation argument. Summing from the diagonal proves (1). $\square$

## 3. Proof of the sharp threshold

Throughout this section assume $q\ge2$ and $\ell(\nu)\le a-2$. In the whole range
$$
                          E\ge h(3L-1)                              \tag{4}
$$
the diagonal legality check above holds for large $K$. If $K-E\le1$, we have $K+q\le a<a+1$. At the cap $a+1$ the unmarked degrees in the marked-site theorem are therefore strictly below the cap, so there are no matching conditions. The padded gap is at least $a$. Thus $S_{a+1}-S_a=I_N(K,\nu)$, and the first-difference theorem proves $J\ge I_N(K,\nu)$.

For $K-E\ge2$, suppose the stronger estimate fails infinitely often in (4) with $\nu\ne(2)$. If $p/h$ is unbounded take a subsequence tending to infinity and apply [the large-partition estimate](Large.md), since (4) implies its lower bound on $E$. With $p/h$ bounded, any subsequence with $p\to\infty$ is handled by [the horizontal-pair estimate](Pair.md), since eventually $\log p\ge C+1$. We may therefore fix $\nu$ along a subsequence, with $p\ge3$.

Let $f^\eta$ be the number of standard tableaux of a straight or skew shape $\eta$. By the same deletion of the entries in $(1,1),(1,2)$ used in [Pair](Pair.md),
$$
   A_\nu=\frac{f^{\nu/(2)}}{(p-2)!},\qquad C_\nu=\frac{f^\nu}{p!},
                 \qquad A_\nu/C_\nu\ge p .
$$
Indeed the first deleted entry is one and the second has at most $p-1$ possibilities. Now $\xi=h^3\exp(-a/h)\le\exp(1)<3$ by (4). The [fixed-partition difference, equation (2)](../logarithmic-barrier/Proof.md#1-a-ratio-and-a-smaller-difference) gives, with $\mathsf p(K)$ denoting the partition number,
$$
          \frac{J-I_N(K,\nu)}{h^{p-3}\mathsf p(K)}
                            =A_\nu-C_\nu\xi+o(1)>0
$$
eventually, a contradiction. Thus in (4) only $\nu=(2)$ can fail for large $K$.

At $\nu=(2)$ we have $a=E+3$ and $A_\nu/C_\nu=2$. In $|a/h-v|\le1$ the difference increases strictly with $a$ by the [single-step calculation](../logarithmic-barrier/Proof.md#6-locating-the-change-to-within-bounded-error). The first nonnegative value occurs at
$$
    a=\left\lceil hv-\frac{3v^2}{2\pi^2}+1+\frac9{\pi^2}
                  +O\left(\frac{L^3}{\sqrt h}\right)\right\rceil
$$
by the [constant correction](../logarithmic-barrier/Constant.md). Both this integer and its predecessor satisfy (4), since $1-\log 2>0$. Above the window $\xi\le2/\exp(1)$, so the fixed-partition difference again gives a positive result uniformly for large $K$. Subtracting three proves (2), including the asserted witness to failure just below it. $\square$
