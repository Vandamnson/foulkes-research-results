# Relative evaluation when the transposition parameter grows

Keep the hypotheses (2) of [Integral](Integral.md), in particular $P=O(n^{2/5})$, $\omega=O(\sqrt n)$, $\omega P^2=O(n)$ and $\beta_1=O(n)$. Define $H_2$ by replacing $X$ with $X^2$ in the upper contour, and put $z=H_2/H^2$, so $|z|\le C/B$. On each weight space $V_K$ let
\[
    T_K=\sum_{\substack{i<j\\K_i=K_j}}\pi_{ij}|_{V_K},
    \qquad
    Z_N(z)=\sum_K\operatorname{Tr}_{V_K}\exp(z T_K).
\]
Here $\pi_{ij}$ interchanges coordinate letters. $T_K$ is self-adjoint with norm at most $N^2/2$. The sum of these block operators is the compression of the transposition sum to equal weights, with all off-diagonal weight blocks discarded. The trace is **unnormalized**.

Put
\[
    \mathcal F(w)=\frac{n! R(X)}{H(w)^n \prod X_i^\mu}.
\]
On the fixed complex neighborhood of the real limiting tilt from Integral we claim
\[
   |\mathcal F(w)|\le C Z_N(\operatorname{Re} z(w)),\qquad
   \mathcal F(w)\ge c Z_N(z(w))\quad(w\text{ real}) .              \tag{1}
\]
This form keeps contributions that may be exponentially small relative to the unsigned identity count. In particular for real $w$ and complex $w'$ nearby in this neighborhood,
\[
         |\mathcal F(w')|\le C Z_N(z(w))e^{C\omega\|w'-w\|},         \tag{2}
\]
since $z$ has first derivatives $O(1/B)$ by the contour estimates and Cauchy's formula. The product $\mathcal F$ is analytic from its definition.

## 1. A class sum bound

For $m'\le n$ letters take complex weights $u_l$ with $u_1=1$, $|u_l|\le C^l B^{1-l}$ for $l\ge2$. Form in the complex group algebra
\[
    Y_{m'}=\sum_{\pi\in S_{m'}} \pi \prod_{c\text{ cycle}}u_{|c|}.
\]
This is central, and for $n/B$ small we have
\[
           Y_{m'}=\exp\left(u_2\sum_{i<j\le m'}(ij)+E\right),
                \qquad \|E\|_1\le C' (m')^3/B^2 .                 \tag{3}
\]
The norm is the sum of absolute coefficients and dominates every unitary operator norm. For real weights $E$ can be taken self-adjoint.

For any subset $I$ form $Y_I$ on its letters, $Y_\varnothing=1$. Inductively the ratios $R_{I,i}=Y_I Y_{I\setminus i}^{-1}$ exist and satisfy $\|R_{I,i}-1\|_1\le C' |I|/B<1/2$. Indeed split by the cycle $c$ containing $i$. Its term for length $l\ge2$ in the ratio is
\[
              u_l\,c\,Y_{I\setminus c}Y_{I\setminus i}^{-1}.
\]
The last product telescopes through $l-1$ inverse ratios of smaller sets, so its norm is at most $2^{l-1}$. There are at most $|I|^{l-1}$ such cycles. The resulting geometric bound proves the induction, including invertibility by the Neumann series. Lengths at least three cost $O((|I|/B)^2)$. At length two the last product differs from one by $O(|I|/B)$ by the same induction. Expanding the log of the ratio near one leaves $u_2\sum_{j\in I\setminus i}(ij)$ with error of norm $O((|I|/B)^2)$. Along a nested chain the $Y_I$ commute by centrality in the larger subgroup. Summing the logarithms proves (3). For real weights each $Y_I$ is self-adjoint by inversion and the commuting ratios have self-adjoint logarithms. This proves the real assertion.

## 2. Restriction to typical contents

Use the ordinary rank-$N$ content law with probabilities $\dim V_K/J$. Write $v_i=|K_i-\mu|/n$. For a sufficiently large fixed $L_0$ and a sufficiently small fixed $\eta>0$, call the following contents good:
\[
            \sum_i v_i^2\le L_0,\qquad
            \max_i v_i\le \min(n^{-1/8},\eta\log n/P).             \tag{4}
\]
We can choose $\eta$ after fixing the contour constants. The exceptional probability is at most
\[
            e^{-c n}+C n\exp[-c_\eta\min(n^{3/4},n\log^2 n/P^2)] . \tag{5}
\]
For the first estimate use [the linear concentration lemma](../linear-tails/Weights.md). Its Gaussian integration proof gives $\mathbb E e^{c n\sum v_i^2}\le e^{C n}$ at a small fixed $c$ since $\beta_1=O(n)$ and the mean shift is $O(1)$. Take $L_0$ large and use Markov. The second estimate is the single-coordinate tail and union bound. Because $P\le C n^{2/5}$ and $\omega P^2=O(n)$, the exponent in (5) dominates $\omega+\log n$ by a diverging factor.

We give the absolute estimate that permits this restriction in the simplex integral. Set $t_*=\sum t_j$ and $b_i^*=e^{C P v_i}-1$, taking $C$ sufficiently large for (3) of Integral. For the fixed factors
\[
       |q_{K_i}(t)|\le
           (1-t_*/2)\exp(C v_i^2+C P v_i\mathbf1_{v_i>\epsilon})
                                      (1+2 t_* b_i^*) .           \tag{6}
\]
Indeed the centered positive term differs from one by $O(v_i^2)$ at $v_i\le\epsilon$ by the absolute exponential moment of [Contour, (5)](../intermediate-rows/Contour.md), and costs at most $C e^{CPv_i}$ otherwise. Each subtracted term after removing its constant differs by at most $b_i^*$. Now $1-t_*/2\ge1/2$. The exponential factor, enlarged if needed, dominates twice the error of the positive term plus one. This proves (6).

For a given permutation with fewer than $n/4$ moved points multiply (6) over its fixed coordinates. The product of exponentials has bounded moments of every fixed order by Weights and [Lower, (3)](../intermediate-rows/Lower.md). Expand $\prod_i(1+2t_* b_i^*)$. For an assigned subset of $k$ terms, the expected product, including those exponentials and the indicator of any exceptional event $\mathcal E$, is bounded by
\[
                   C(C P/\sqrt n)^k\Pr(\mathcal E)^{1/3}
\]
by Hölder and $b_i^*\le (C' P/\sqrt n)e^{c_1\sqrt n v_i/4}$ with $c_1$ as in (2) of Lower. Integrating the fixed-point decay $e^{-c n t_*}$ on the simplex with $t_*^k$ and multiplying by $n!/N!\le n^r$ costs at most $C^{1+k} k! n^{-k}$, by the integral in the scalar $t_*$ with density $t_*^{r-1}/(r-1)!$. Since $\binom Nk\le n^k/k!$ the resulting series is bounded. For moved cycles $|g_l(K_i)|\le C^l B^{1-l}$, and the absolute character is at most $\dim V_K$. Profile summation costs $e^{C(1+\omega)}$ as in Integral. Larger supports were already negligible there. Thus the contribution of bad contents divided by $J$ is $o(e^{-C'\omega})$ for any fixed $C'$ by (5). Also the part with $t_*\ge n^{-3/8}$ is negligible by saving half the fixed-point decay before integrating. These absolute errors are negligible relative to $Z_N(\operatorname{Re}z)/J\ge e^{-C\omega}$. Bad contents make a negligible contribution to that reference trace itself by (5).


## 3. Positive relative estimate on each good weight

Take $t_*\le n^{-3/8}$ and a good $K$. Choose $\eta$ so small that $\max b_i^*\le n^{1/32}$ in (4). Also
\[
       \sum b_i^*\le C P n^{1/32}\sum v_i
                            \le C P n^{1/32}\sqrt n=o(n).
\]
The fixed factors are $q_{K_i}=1-t_*+O(v_i^2+t_* b_i^*)$, uniformly tending to one, and are positive at real tilts. Consequently
\[
       \left|\prod_i q_{K_i}\right|\le C e^{-n t_*/2},
      \qquad
              \prod_i q_{K_i}\ge c>0
                  \quad(w\text{ real},\ t_*\le1/n).               \tag{7}
\]
Use the bounds on $\sum v_i^2$ and $\sum b_i^*$ in the logarithms.

Factor out $\prod_i q_{K_i}$ in (4) of Integral. The remaining operator on $V_K$ is the product of class sums (3) on disjoint groups of coordinates with a common content $k$, with $u_l=g_l(k)/q_k^l$ for $l\ge2$. This obeys the required bound. By [Extension, Section 2](../volume-gain/Extension.md) the moved rule at length two differs from $H_2$ by at most $C B v_i$ for $K_i=k$. The centering exponential in $g_2$ changes it by at most this much before normalization. Thus
\[
                   |u_2-z|\le C B^{-1}(v_i+t_* n^{1/32}).
\]
The product of the class sums is therefore
\[
     \exp(z T_K+E_K),\qquad
     \|E_K\|\le C\left(\omega^2/n+\omega/\sqrt n+
                                          \omega t_* n^{1/32}\right).
                                                                    \tag{8}
\]
Indeed the sum of cubes of the group sizes is at most $n^3$, and the sum of the $v_i$ contributions over all same-content pairs is at most $n\sum v_i\le C n^{3/2}$. The correction commutes with $T_K$, which is central in this stabilizer algebra. For real tilts it is self-adjoint. In particular the trace is positive at every real tilt in this part of the integral.

For complex tilts the absolute trace in (8) is bounded by
$e^{\|E_K\|}\operatorname{Tr}_{V_K}e^{(\operatorname{Re} z) T_K}$
by diagonalizing $T_K$ and bounding the other operator on its eigenspaces. Since $\omega=O(\sqrt n)$, the first two errors in (8) are $O(1)$, and the last is $o(n t_*)$ uniformly. Thus (7) yields the required upper bound after integration, with the $n!/N!$ factor canceled in order by the volume $O(n^{-r})$. For real tilts keep the region $t_*\le1/n$, of volume $n^{-r}/r!$. On this region $\|E_K\|=O(1)$, so the trace is bounded below by $e^{-O(1)}\operatorname{Tr}_{V_K} e^{z T_K}$. All other retained good terms in the integral are positive. Finally $e^{a_0 r\mu}$ is bounded and uniformly positive at real tilts. Section 2 pays all discarded costs relative to the trace, both in modulus for the complex estimate and from below for the real one. This proves (1).


## 4. A decomposition on a fixed complex neighborhood

For Fourier extraction at $\omega=O(\sqrt n)$ we use a stronger form of (1). Index by good $K$ and by eigenvalues $\xi$ of $T_K$ on $V_K$. Let $d_{K,\xi}$ be their multiplicities. We have on the **fixed** complex neighborhood of the limiting tilt
\[
     \mathcal F(w)=\sum_{K\text{ good},\,\xi}
              d_{K,\xi} e^{z(w)\xi}\,A_{K,\xi}(w)+\mathcal R(w),     \tag{9}
\]
where the amplitudes are holomorphic and symmetric within each scale group and satisfy
\[
          |A_{K,\xi}(w)|\le C,\qquad
                        A_{K,\xi}(w)\ge c>0\quad(w\text{ real}).
\]
The remainder has modulus at most $C_L J n^{-L}e^{-L\omega}$ for every fixed $L>0$, by (5), the support and simplex tails in Section 2, and Integral (4). The omitted bad contents have the same negligible bound after multiplying by $e^{z_*\xi}$ at any real tilt, by the weight probability estimate (5).

Indeed restrict to $t_*\le n^{-3/8}$ and good weights, project the operator in (8) onto the $\xi$-eigenspace and take its trace divided by $d_{K,\xi} e^{z(w)\xi}$. Multiply by $\prod_i q_{K_i}$ and integrate with the factors $(n!/N!)e^{a_0 r\mu}$ in Integral. This defines $A_{K,\xi}$. It is analytic, since the eigenspaces are independent of $w$ and the integrand is a finite sum of analytic cycle products times the exponential. Symmetry follows by permuting the subtracted letters and their simplex variables together, since the cut on $t_*$ is symmetric. The upper and lower estimates in Section 3 apply to this individual eigenspace with the factor $e^{z(w)\xi}$ taken out. In particular (8) need only give a bounded error when $t_*\le1/n$, even when the quadratic correction in (3) has a nonzero limit. This proves (9).

