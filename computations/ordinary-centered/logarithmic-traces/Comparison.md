# Ordinary Foulkes comparison with a squared logarithm

Research draft for review, 14 December 2026. Work over characteristic zero. This is a sufficient condition on individual partitions. The unrestricted conjecture remains open in this work.

For $1\le a<b$ and $\lambda\vdash ab$ with $\ell(\lambda)\le a$, pad $\lambda$ by zeros to $b$ parts. Define
\[
 u_b=
 \frac{\sum_{i=1}^b(\lambda_i-a)^2+\sum_{1\le i<j\le b}(\lambda_i-\lambda_j)}
 {(b^2-1)\max(1,(\lambda_1-a)/b)^2}.
\]
**Theorem.** There is an absolute $A>0$ such that, for sufficiently large $b$, the condition
\[
                            u_b\ge A(\log b)^2                       \tag{1}
\]
implies
\[
       [s_\lambda]h_b[h_a]\ \ge\ b^{b-a}[s_\lambda]h_a[h_b],
                  \qquad [s_\lambda]h_b[h_a]>0.                    \tag{2}
\]
We have not computed numerical values for the absolute constant or the onset in $b$. Neither $a$ nor the gap is fixed in advance.

## Examples and limitations

* If $\lambda_1\le C b$, then $u_b\ge c_C b^{-1}\sum_i|\lambda_i-a|$ by the triangle inequality applied to the average of $\lambda_i-\lambda_j$. Thus the condition holds for large $b$ when that sum is at least a sufficiently large multiple of $b(\log b)^2$. In particular the trailing zeros contribute $(b-a)a$ to the sum.
* On a rectangle of height $r\le\min(a,b/2)$ dividing $ab$, the quadratic sum alone gives $u_b\ge r/2$, because $\sum(\lambda_i-a)^2/b^2=a^2(1/r-1/b)$ and the width factor is at most $(a/r)^2$. Thus the theorem applies from a sufficiently large multiple of $(\log b)^2$ up to $b/2$ within this family.
* At $b=a+1$, the rectangle $((a+1)^a)$ has $u_b=2(a+1)/(a+2)$, bounded. A single row also has bounded $u_b$, and both of its multiplicities are one. The factor $b^{b-a}$ is necessarily restricted to a subfamily. No implication about injectivity of a prescribed map is claimed.

## Proof

For each rank $j$ from $a$ to $b$ write $D_j$ for the Schur dimension, $K_j^*$ for the largest weight multiplicity and $v_j$ for the variance parameter as in [Lower](Lower.md), with mean $d_j=N/j$, $N=ab$. At either endpoint let $M_j=[s_\lambda]h_j[h_{d_j}]$. It is the dimension of the coordinate permutation invariants in the balanced weight space. Put $q=b-a$, $P=1+\lambda_1/b$, $H=\log(4b+4)$. All lower bounds on the absolute constant in (1) can be met simultaneously.

The width $B_b$ is between $P/3$ and $P$. Using $\sum\lambda_i^2\le N\lambda_1$ and $R_j\le jN$, we get
\[
             v_b\le C aP,\qquad
             u_b\le C a/P,\qquad
             v_j/d_j^2\le C(\lambda_1/N+1/d_j)\le C'/u_b.          \tag{3}
\]
In particular $a$ tends to infinity. The estimates of [Trace](Trace.md) apply at $b$ since $B_b\le1+a$. Thus $M_b>0$, $M_b=(1+o(1))K_b^*/b!$ and
\[
                           \log M_b\ge\log D_b-C b H.              \tag{4}
\]
By Weyl dimension, each added coordinate contributes at least $\sum_{i=1}^a\lambda_i/(b+\lambda_1)=a/P$ to the logarithmic growth. Hence
\[
                         \log(D_b/D_a)\ge q a/P.                   \tag{5}
\]

If $q\ge a/2$, then $q\ge b/3$ and (3) gives $q a/P\ge c b u_b$. If $q<a/2$ and $q\ge P H^2$, then $q a/P\ge a H^2$. In both cases (4) and (5) suffice even using $M_a\le D_a$.

Suppose henceforth $q<a/2$ and $q<P H^2$. Then $a>2b/3$, $B_a\asymp B_b$ and $\log(2+a+B_a)\le H$. Here $B_a\ge\max(1,P-2)$, and the upper bound follows from $a>2b/3$. The numerator of $v_j$ increases between the endpoints by exactly
\[
                     N^2(1/a-1/b)+qN=2qN.
\]
Thus $v_a\ge v_b-Cq\ge v_b/2$ by $v_b\ge u_b P^2/9$ and the restriction on $q$, choosing $A$ sufficiently large. Also $v_a\le C v_b$ by numerator monotonicity. Thus $u_a\asymp u_b$, so Trace applies also at $a$. Moreover the numerator is increasing at every intermediate rank, so $v_j\ge c v_b$ there.

If $P\le H^{7/4}$, use the logarithmic weight bounds at the endpoints. They give
\[
 \log(M_b/M_a)
 \ge q a/P-C q H-C b/H^2-C u_b/\sqrt H-C b q/v_b.                               \tag{6}
\]
Indeed $\log(b!/a!)\le q\log b$, $\log(2\pi v_b)=O(H)$, and $\log(v_a/v_b)\ge-C q/v_b$. The four losses are $o(q a/P)$ by the bound on $P$, $u_b\le C a/P$ and $v_b\ge c P^2 H^2$. Therefore (6) is larger than $q\log b$ for large $b$.

Finally if $P>H^{7/4}$, at every intermediate step
\[
                   v_j\ge c u_b P^2\ge c' H^{11/2},
                   \qquad v_j/d_j^2\le C/H^2.
\]
The [enlargement lemma](Enlargement.md) then gives $K_{j+1}^*\ge b^{10}K_j^*$ for each step once $b$ is large. Hence $M_b/M_a\ge(1-o(1))b^{10q}a!/b!$, proving (2).

