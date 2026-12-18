# A pointwise Foulkes inequality from a balanced trace estimate

Research draft, 14 December 2026. Over characteristic zero. Independent mathematical review and formalization pending. The theorem is a sufficient condition and leaves the unrestricted ordinary conjecture open.

For $a<b$, $\lambda\vdash ab$ with $\ell(\lambda)\le a$, pad to $b$ slots with zeros. Define
\[
   u_b=
 \frac{\sum_i(\lambda_i-a)^2+\sum_{i<l}(\lambda_i-\lambda_l)}
      {(b^2-1)\max(1,(\lambda_1-a)/b)^2}.                            \tag{1}
\]
The definition uses the fact that $a/b\le1$.

**Theorem.** Uniformly for sufficiently large $b$, if
\[
                              u_b\ge(\log b)^{801},                 \tag{2}
\]
then
\[
   [s_\lambda]h_b[h_a]\ \ge\
           b^{\,b-a}[s_\lambda]h_a[h_b],\qquad
                   [s_\lambda]h_b[h_a]>0 .                         \tag{3}
\]
The exponent 801 was chosen for slack. The statement permits long top rows. For instance it applies at all gaps to rectangular partitions of height $r$ dividing $ab$ with $(\log b)^{802}\le r\le b/2$ and $r\le a$. Indeed the quadratic term alone divided by $b^2$ equals $a^2(1/r-1/b)$ and the denominator correction is $\max(1,a/r-a/b)^2\le (a/r)^2$. Thus $u_b\ge r/2$. At the adjacent pair, a rectangle with $r$ much smaller than $a$ has width much larger than $a$.

For comparison, if $\lambda_1\le C a$, then $u_b\ge c_C b^{-1}\sum_i|\lambda_i-a|$. If the width is much larger than $a$, the condition can fail when only a few rows account for most of the quadratic term and the linear term does not make up the difference. The single row has $u_b$ bounded and is outside the theorem, even though its ordinary multiplicities both equal one.

## Proof

Use $D_j,K_j^*,v_j,B_j,u_j=v_j/B_j^2$ as in [Ordered.md](Ordered.md) and [Scale.md](Scale.md), padding with zeros in dimensions $a\le j\le b$. Put $N=ab$, $q=b-a$, $P=1+\lambda_1/b$. We have $P/3\le B_b\le P$ and
\[
                 v_b\le C a P,\qquad u_b\le C a/P,
\]
by $\sum_i\lambda_i^2\le\lambda_1 N$ and the linear bound $R_b\le b N$. Consequently $a\ge c u_b$, $\lambda_1/N\le C/u_b$, and for $d_j=N/j$,
\[
                  v_j/d_j^2\le C(\lambda_1/N+1/d_j)\le C'/u_b.     \tag{4}
\]
Take $H=(\log(4b+4))^4$. Since $B_b\le 1+\lambda_1/b\le1+a$, the theorem of Scale applies at $b$ by (2). In particular the target is positive, its multiplicity is $(1+o(1))K_b^*/b!$, and its logarithm is at least $\log D_b-O(b\log b)$.

Set $s=\lceil\log b\rceil$. For every $a\le j<b$ with $v_j\ge s^{100}$, [the ordered comparison](Ordered.md) applies by (4) and $d_j\ge a\ge c u_b$. Thus
\[
                        K_{j+1}^*\ge b^{10}K_j^*.                  \tag{5}
\]
Without this variance condition we always have $K_{j+1}^*\ge K_j^*$ by adding a coordinate of weight zero and rebalancing. This uses stability of the old weight multiplicity on appending a zero, followed by the two-coordinate strings.

### Larger gaps

If $q\ge a/2$, then $q\ge b/3$. Since $R_j=R_a+(j-a)N$, we have $v_j\ge(j-a)N/j^2$. This is at least $(j-a)/4$ for $j\le 2a$, and at least $a/2$ for $j\ge 2a$. Thus at most $4s^{100}+1=o(q)$ steps lack (5). Using the target estimate and the source upper bound $K_a^*$, we get (3) since $b!\le b^{3q}$.

### Smaller gaps

Suppose $q<a/2$. By Weyl dimension,
\[
                 \log(D_b/D_a)\ge qab/(b+\lambda_1)=qa/P .
\]
If $q\ge P (\log b)^2$ this gain dominates $O(b\log b)$ and $q\log b$, so comparison to $D_a$ alone proves (3).

Finally let $q<P(\log b)^2$. We have $B_a\le C B_b$ since $a>2b/3$. The change of the numerator of $v_j$ from $a$ to $b$ is
\[
                          N^2(1/a-1/b)+qN=2qN.
\]
Hence $v_a\ge v_b-O(q)\ge v_b/2$ for large $b$ by (2) and $v_b\ge u_b P^2/9$. Thus $u_a\ge c u_b$. We have $\log(2+a+B_a)\le\log(4b+4)$, so Scale applies at $a$ with the same $H$. Its numerator monotonicity gives $v_j\ge (a^2-1)v_a/(j^2-1)\ge c' v_b$ at every intermediate dimension, so every step satisfies (5). The ratio of the target and source multiplicities is at least $(1-o(1)) b^{10q} a!/b!\ge(1-o(1))b^{9q}$. This proves (3).

