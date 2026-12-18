# A terminal estimate by the Weyl character formula

Use the notation of [Small-gap](Small-gap.md). We give a bound for the permutation trace at the end of the balanced restriction. The key regime is a tail of very large variance compared with the remaining rank. The trace argument here only needs a fixed fraction of the pairs of shifted parts to be well separated. Adjacent row gaps need not be large.

## 1. Two spectral groups

Let $\nu$ have rank $r$, variance $x$, and spread at most $C\sqrt{r x}$ for a fixed $C\ge1$. Suppose $x/r$ is sufficiently large depending on $C$. If a unitary $U$ in dimension $r$ has two eigenvalues at chordal distance at least one, then
\[
   \frac{|s_\nu(U)|}{D_r(\nu)}
       \le \max_{1\le l<r}
         \exp\left\{l(r-l)\big(C_1\log(2r)-c_C\log x\big)\right\} .  \tag{1}
\]
Here $C_1$ is absolute and $c_C>0$ depends only on the spread constant.

Project the eigenvalues onto the line joining a pair at distance at least one. There is a gap of at least $1/r$ in the sorted list of projections, since its range is at least one. This splits the eigenvalues into two nonempty groups of sizes $l,r-l$ with cross distances at least $1/r$. Write $a_i=\nu_i+r-i$ and $\Delta(s)=\prod_{1\le i<j\le s}(j-i)$. Expanding the alternant along the first group in the Weyl formula and dividing by the full dimension gives the following bound for the normalized absolute character:
\[
 \sum_{|I|=l}
  \frac{\Delta(r)}{\Delta(l)\Delta(r-l)}
      \frac{r^{l(r-l)}}{\prod_{i\in I,\,j\notin I}|a_i-a_j|}.        \tag{2}
\]
Indeed on each group its smaller alternant divided by its internal Vandermonde is the character with the selected decreasing exponents. These exponents are distinct nonnegative integers so give genuine polynomial labels after subtraction of the smaller staircase. Bound the character by its dimension. The internal differences of the selected exponents then cancel those factors of the full dimension. Repeated eigenvalues within either group are allowed by continuity, or by first canceling each internal Vandermonde.

The quadratic sum $L_\nu=\sum_i(\nu_i-\bar\nu)^2$ is at least $c r^2 x$ since the linear sum is at most $C r^2\sqrt{r x}$, using $x/r$ large. For **every** split of the row indices into $I$ and its complement, the average of $(\nu_i-\nu_j)^2$ across that split is at least $L_\nu/r$. In fact the cross average is the sum of the two within-group variances plus the squared difference of group means. The full variance is a convexly weighted sum of those variances plus at most one quarter of that squared difference. Each squared difference is at most $C^2 r x$. Consequently a fraction at least $c'_C>0$ of the cross pairs has difference of modulus at least $c\sqrt{r x}$. The staircase shift increases absolute differences and every remaining difference is at least one. Finally $\Delta(r)/(\Delta(l)\Delta(r-l))\le r^{l(r-l)}$ by splitting the staircase into consecutive blocks, and $\binom rl\le 2^r\le 4^{l(r-l)}$. Substitution in (2) proves (1).

## 2. Excluding the scalar case in the correction terms

On the full label $(L,\rho)$ let a permutation move $k\ge2$ sites. The signed trace in [Cap-complex](Cap-complex.md) has only terms indexed by stable marked sets $I$ of size $j<n$. Project by Fourier inversion to degrees above $a$ on all marked directions in the splitting $\mathbb C^I\oplus H_{n-j}$. In each character the underlying unitary is a phased permutation on $\mathbb C^I$ plus the unmarked permutation on $H_{n-j}$. Its eigenvalues include two at distance at least one in the following cases.

* A marked nontrivial cycle gives a rotated complete set of roots of unity of its length.
* If only unmarked sites move and there are at least two unmarked cycles, at least one eigenvalue 1 remains after removal of the constant line and a nontrivial root at distance at least one from it is present.
* If the unmarked permutation is a single cycle of length at least three, deleting its constant line leaves two roots at distance at least one. For length three take the two nontrivial roots. For larger lengths one can choose two nontrivial roots differing in index by $\lfloor(n-j)/2\rfloor$.

The remaining possibility is exactly two unmarked sites exchanged, all other sites marked and fixed. Then $j=r-1$, where $r=n-1$. If
\[
                (r-1)G>\xi-\rho_r,\qquad G=a-\xi,                 \tag{3}
\]
the marked projection is zero before taking the permutation trace. Indeed all $r-1$ marked degrees at least $a+1$ leave the final coordinate at most $\xi-(r-1)(G+1)<\rho_r$, impossible in the Schur module.

## 3. Two terminal ranges

Put $M=H^{160}$. Fix constants $\theta\ge1$ and $\delta>0$. For sufficiently large $b$ assume
\[
        w\ge\delta M,\qquad z=G/\sqrt{x}\ge H^{-3}.
\]
Here $w$ may use a width upper bound. Let $\chi,K$ denote the full balanced trace and dimension. Then there is an absolute exponent $A$ depending only on $\theta,\delta$ with the following conclusions.

1. If $k\ge H^2$ and $n\le\theta k M/H^2$, then $|\chi|/K\le e^{-c k M}$ with $c>0$ depending on $\delta$.
2. If $2\le k\le H^2$, $\theta M/3\le n\le\theta M$ and $x\ge H^A$, then $|\chi|/K\le e^{-n\log H}$.

For both conclusions $K/D\ge e^{-C n\log H}$ by (1)–(2) of Small-gap. The absolute cost of summing all Fourier kernels and stable subsets in Section 2 is at most $2^n(C H)^n$, since all degrees are at most $b^2$ and an interval of consecutive circle monomials has normalized $L^1$ norm $O(H)$.

In the first case the phased permutation on the tail has trace of modulus at most $n-k+1$ by counting fixed sites and the deleted constant line. Thus its dispersion in rank $n-1$ is at least $k-2\ge k/2$. By [Relative, (1)](../balanced-flags/Relative.md) each normalized character is at most $e^{-c' k w}$ in modulus. This pays the logarithmic loss $O(n\log H)=o(k M)$.

In the second case the tail spread is at most $2r\sqrt{x/(\delta M)}\le C_{\theta,\delta}\sqrt{r x}$. Also $(r-1)G\ge (r-1)\sqrt x/H^3$ exceeds this spread for large $H$. Thus (3) holds. Every nonzero term meets the hypothesis of (1). As $r\asymp_{\theta} H^{160}$, the right hand side of (1) is at most $e^{-C_2 n\log H}$ for any prescribed fixed $C_2$, provided $A$ is chosen sufficiently large in terms of the preceding fixed constants. Indeed $l(r-l)\ge r-1$, $\log(2r)\le 161\log H$ eventually and $\log x\ge A\log H$. Choose $C_2$ large enough to pay for the Fourier kernels and $D/K$ and leave $e^{-n\log H}$. The choice of $A$ has no dependence on the starting partition.

