# A relative exceptional-set estimate for the signed simplex integral

Local research draft, 15 December 2026. Keep the setup of [Integral](../signed-integral/Integral.md), changing (2) there to
\[
              P=o(\sqrt n),\qquad \omega=n^2/B=O(\sqrt n).       \tag{1}
\]
In particular $\beta_1=O(n)$ and $r$ is fixed. We no longer require $\omega P^2=O(n)$. We prove the [upper extraction formula](../signed-integral/Fourier.md) under (1).

## 1. Terms that can still be estimated absolutely

The approximation (4) of Integral holds with the same $O(e^{-c n})$ normalized error. In its proof the use of the previous power bound on $P$ is limited to estimates with $C P<c_1\sqrt n$ eventually for any fixed $C$, including the high-degree circles with fixed radius. The exponential moments for subset errors and the cap savings persist unchanged. The profile majorant depends only on $n$ and $B$. This also applies to the compact and large angle estimates in [Fourier](../signed-integral/Fourier.md).

Use $v_i=|K_i-\mu|/n$ and $b_i^*=\exp(C_2 P v_i)-1$, with $C_2$ chosen large enough in [Trace, (6)](../signed-integral/Trace.md). Retain from the signed integral only
\[
       \sum_i v_i^2\le L_0,\qquad
                 \max_i v_i\le n^{-1/8},\qquad
                          y=\sum_{j=1}^r t_j\le n^{-3/8}.          \tag{2}
\]
Here $L_0$ is sufficiently large and fixed. By the dimension law estimate of Trace, the first two restrictions cost at most $e^{-cn}+C n e^{-c n^{3/4}}$ in probability. The estimate after (6) there still applies to these events because $P/\sqrt n=o(1)$ suffices in the geometric sum. For the simplex cutoff retain half the fixed-point decay, giving $e^{-c n^{5/8}}$. The profile factor $e^{O(1+\omega)}$ is harmless for all three. Thus these discarded terms, in the normalization $\mathcal F=n!R/(H^n\prod X_i^\mu)$ of Trace, cost at most $O_L(J n^{-L}e^{-L\omega})$ for every fixed $L$. Large supports are used only in these bounds. We keep the **entire** permutation sum at weights and simplex points satisfying (2).

Throughout the fixed complex neighborhood of the limiting tilt use $s=\operatorname{Re} z$, $z=H_2/H^2$, and $Z_N(s)$ as in [Transfers](Transfers.md). Then $|s|\le C n^{-3/2}$ by (1). For real tilts $Z_N(z)\ge J e^{-C\omega}$. The same lower bound holds for $Z_N(s)$.

## 2. An operator bound before discarding exceptional weights

At fixed $K,t$ in (2) put
\[
 U_K(t)=\sum_{\pi\in S_K}\pi|_{V_K}
              \prod_{i:\pi i=i}q_{K_i}(t)
                      \prod_{c:|c|\ge2}g_{|c|}(k_c)
\]
using [Integral, (3)](../signed-integral/Integral.md). We claim the following estimate for all these weights, including those at which an individual subtracted exponential may be large:
\[
   |\operatorname{Tr} U_K(t)|\le
       C e^{-c n y}\operatorname{Tr}_{V_K}e^{s T_K}
                                 \prod_i(1+C y b_i^*).             \tag{3}
\]
To prove it, put each equal-content group into one of two classes. A coordinate is exceptional when $y b_i^*>\tau$, where $\tau>0$ is a small fixed constant. All coordinates in its group have the same status. Let $m_0$ be the total number of exceptional coordinates.

On ordinary groups the expansion at (2) gives
\[
      q_{K_i}=1-y+O(v_i^2+y b_i^*),\qquad |q_{K_i}|\ge1/2 .
\]
The modulus of the product of ordinary $q$'s is at most
$C e^{-(N-m_0)y}\prod_{\rm ord}(1+C y b_i^*)$
by $\sum_i v_i^2\le L_0$ and $1-y\ge1/2$. Factor this product out and apply [the class sum estimate](../signed-integral/Trace.md) on these groups, with $u_l=g_l(k)/q_k^l$ for $l\ge2$. Its total higher-order log error is $O(n^3/B^2)=O(1)$. The length two coefficient at an ordinary index differs from $z$ by at most $C B^{-1}(v_i+y+y b_i^*)$ by the centered rule in Trace. Hence the norm of the log error on replacing the ordinary transposition coefficient by $z$ is bounded by
\[
         C\frac nB\sum_{\rm ord}(v_i+y+y b_i^*)
          \ \le\ C'+C\omega y+C\frac nB\sum_{\rm ord}y b_i^*.      \tag{4}
\]
Here $\sum v_i\le\sqrt{N L_0}$. Since $y b_i^*\le\tau$ on these groups, the exponential of the last term is bounded by $\prod_{\rm ord}(1+C' y b_i^*)$.

On an exceptional group do not divide by any $q$. The fixed factors obey $|q_{K_i}|\le C(1+y b_i^*)$ by (2). Moved factors are bounded by $C^l B^{1-l}$. Bounding absolute coefficients of the permutation sum over all exceptional groups of total size $m_0$ gives at most
\[
                       C^{m_0} e^{C m_0^2/B}
                                     \prod_{\rm exc}(1+y b_i^*).
\]
Indeed one can sum over the whole symmetric group on those $m_0$ letters as in [Lower, (9)](../intermediate-rows/Lower.md). The exponential series for the profiles has parameter sum $O(m_0^2/B)$ since $n/B=o(1)$. The omitted transpositions in $zT_K$ cost at most another factor $e^{C m_0^2/B}$ in norm after extracting $e^{z T_K}$.

All ordinary and exceptional group operators commute across groups, and $T_K$ is central in the stabilizer algebra. On taking the trace the extracted exponential costs $\operatorname{Tr}e^{sT_K}$ times the norm of the remaining factor. The exponential $e^{C\omega y}$ can be absorbed in $e^{-N y}$ with half the decay retained. The factors $e^{m_0 y+C m_0^2/B}C^{m_0}$ are bounded by another constant to the power $m_0$, hence absorbed by enlarging $C$ in each exceptional factor $1+C y b_i^*$ because $y b_i^*>\tau$. On ordinary groups any product of a fixed number of these factors per index also costs at most $1+C' y b_i^*$ by boundedness of their arguments. This proves (3).

## 3. Returning to a positive trace

In addition to (2), retain only weights with
\[
                    \max_i b_i^*\le n^{1/32},\qquad
                       \sum_i b_i^*\le\epsilon n                  \tag{5}
\]
for a sufficiently small fixed $\epsilon>0$. This is a tilt-independent set since $P,C_2$ are fixed across the neighborhood. By [Transfers, (8)](Transfers.md), the excluded probability under $\Pr_s$ is $O_L(n^{-L})$ for every $L$, uniformly in the neighborhood. Summing (3) over the excluded weights and applying (7) there gives a cost at most
\[
        C_L n^{-L} Z_N(s)\exp(-c n y+C n y P/\sqrt n)
                 \ \le\ C_L n^{-L} Z_N(s)e^{-c n y/2}
\]
for each $L$, taking the probability estimate at $2L$. The volume integral is $O(n^{-r})$ and cancels the order of $n!/N!$. Thus the error is $O_L(n^{-L}Z_N(s))$ in $\mathcal F$. This relative estimate is the reason to retain the trace in (3).

On (2) and (5) there are no exceptional groups for large $n$. Now $\max_i y b_i^*=o(1)$, every $q$ is positive at real tilts and
\[
       \left|\prod q_{K_i}\right|\le C e^{-n y/2},\qquad
       \prod q_{K_i}\ge c>0\quad\text{at real tilts if }y\le1/n.
\]
These follow by summing the log errors $O(v_i^2+y b_i^*)$ and choosing $\epsilon$ small. The class sum log after extracting $zT_K$ costs $O(1+\omega y)$ by (4) and (5). It commutes with $T_K$ and is self-adjoint for real tilts. Hence the proof of [Trace, Section 4](../signed-integral/Trace.md) gives the same decomposition
\[
       \mathcal F(w)=\sum_{K\ {\rm retained},\,\xi}
                     d_{K,\xi} e^{z(w)\xi} A_{K,\xi}(w)
                           +O_L(n^{-L} Z_N(\operatorname{Re}z(w))) \tag{6}
\]
for every fixed $L$. Here the weights in the sum satisfy the first two conditions of (2) and both of (5). The amplitudes, defined by integrating over the last condition of (2), are holomorphic and bounded on a fixed neighborhood, symmetric within each scale group, and bounded below by a positive constant on the real locus. For the lower bound use $y\le 1/n$ and the positivity throughout the retained region. The real trace omitted by the weight restrictions is $O_L(n^{-L} Z_N(z))$ by (2), (5) and the two corresponding probability bounds.

For clarity, the error in (6) need only be small relative to the **local** trace, also at complex arguments. At an angular displacement $\theta$ in the scaled gauge from the real saddle $w_*$,
\[
      Z_N(\operatorname{Re} z(w_*+i\theta))
               \le Z_N(z(w_*)) \exp(C\omega\|\theta\|).
\]
This follows by the eigenvalue bound and the first derivatives of $z$. Multiplying by the real Gaussian decay $e^{-c n\|\theta\|^2}$ gives a uniformly bounded factor since $\omega=O(\sqrt n)$. Thus the integrated error remains negligible after every fixed polynomial loss for the measure and alternant. All terms of the retained sum obey [Fourier, Section 2](../signed-integral/Fourier.md), including the bounded linear phase and the alternating error division. This proves the upper extraction formula there under (1).
