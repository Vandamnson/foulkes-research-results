# Lowering the grade by using several block sizes

This refinement of [Batches](Batches.md) controls the actual level cost when $m$ is only of order $a$. Keep its assumptions and $p\ge a/200$. Let $K=\lceil\log a\rceil$. The constants below are independent of $a$, with no attempt at a reasonable numerical onset.

## 1. An internal cycle calculation

Fix a constant $H>2$ and use any $K\le k\le HK$. The estimate (2) of Batches applies in this range by its same proof, since $(HK)^2a^{-\epsilon/2}=o(1)$. When $n\ge2a^{1-\epsilon/2}$ positions are free one may now take
\[
               d=\left\lfloor\frac{\alpha n}{k^2}\right\rfloor
\]
blocks of size $k$ at a time for a sufficiently small absolute constant $0<\alpha<1/4$ independent of $H$. We show that (4) of Batches still holds.

On the space $W_0$ there, the character bound has base at most $\beta=1/(128k)$ for any permutation supported on the $kd$ positions. Indeed $kd\le\alpha n/k$, $a^{1-\epsilon}/n\le a^{-\epsilon/2}/2$, and $n-kd\ge n/2$. Take $\alpha$ small enough for the absolute constant of the [Féray–Śniady estimate](https://annals.math.princeton.edu/2011/173-2/p06). For fixed $H$ the other bound holds eventually.

Consider a cycle of length $t\ge2$ of the block permutation. Composing the cycle with internal permutations, the cycles on the $kt$ tensor positions correspond to the cycles of the product $\theta$ of the $t$ internal permutations around that cycle. Thus the transposition length on these positions is
\[
                            k(t-1)+|\theta|.
\]
Under uniform independent internal choices $\theta$ is uniform on $S_k$, independently for distinct block cycles. In the normalized trace bound of Batches, Section 3, the cost of passing from $W_0$ to $PW$ is at most $(2\,k!)^t$ per such cycle. Including the internal average gives the upper bound
\[
 \begin{aligned}
     (2\,k!)^t\,\beta^{k(t-1)}
               \frac{\sum_{\theta\in S_k}\beta^{|\theta|}}{k!}
       &=2^t (k!)^{t-1}\beta^{k(t-1)}
                    \prod_{j=0}^{k-1}(1+j\beta)\\
       &\le 2^t\,128^{-k(t-1)}e^{k/256}
          \ \le e^{-2kt}
 \end{aligned}
\]
for all large $k$ and all $t\ge2$. The product follows by inserting the last point as a new cycle or after an existing point. The length is additive across the cycles. With $u$ moved blocks the normalized absolute trace is therefore at most $e^{-2ku}$. Summation over all nonidentity block permutations costs at most $\sum_{u\ge2}(d e^{-2k})^u=o(1)$, since $d\le a\log a$. This proves the asserted average bound.

## 2. Using the negative level

At each chosen size $k$ perform the batch above on the remaining $n$ positions, stopping as soon as $n<2a^{1-\epsilon/2}$. Each batch consumes a fraction between $\alpha/(2k)$ and $\alpha/k$ while active. At one fixed level the $K$ sizes $K,\ldots,2K-1$ thus consume at least the fraction
\[
                         c=1-e^{-\alpha/4}
\]
of the positions free at their start if the run has not stopped earlier.

At level $-1$ use successively all sizes $K,\ldots,\lfloor HK\rfloor$, or stop if the criterion is met. In the first $K$ sizes at least $cp$ positions are consumed, including in the event of an early stop since the stopping threshold is $o(p)$. Each block among those first sizes consumes at most $2K$ positions. Thus their total contribution to the grade is at most $-cp/(2K)$. Choose $H$ once and for all so large that, if still active after this level, the number $n_1$ of free positions satisfies $n_1\le c^3p/16$. This is possible since
\[
          n_1/p\le \exp\left(-\frac{\alpha}{2}
                     \sum_{k=K}^{\lfloor HK\rfloor}\frac1k\right).
\]

At levels $t=0,1,2,\ldots$ use the $K$ sizes $K,\ldots,2K-1$ at each level until stopping. The count at the start of such a level is at most $n_1(1-c)^t$. Hence all nonnegative levels contribute at most
\[
                   \frac{n_1}{K}\sum_{t\ge0}t(1-c)^t
                            \le\frac{cp}{16K}.
\]
The last level used is $O(\log a)$. There is only one batch at each pair of size and level. In the notation of [Theorem, (2)](Theorem.md), the negative level belongs to $\mathcal E-1$, and all others belong to $\mathcal A$.

## 3. The remaining factor

Equation (6) of Batches holds with the product of $h_{d_i}[h_{k_i}]$ from these varying sizes. The loss bound in (7) still holds, since $\sum d_i\le p/K$, $k_i\le HK$, and $\sum k_i d_i\le p$. For the resulting $\rho\subseteq\nu$, realize $s_\rho$ by one generator per row as in Theorem, starting strictly above all used levels and at least at level one. This costs at most
\[
                      s(s+1)/2+O(s\log a).
\]
Since $s\le a^{1-\epsilon}$ and $p\ge a/200$, the second term is $o(p/K)$. Including all batches, the resulting grade is at most
\[
                     s(s+1)/2-cp/(4K).
\]
In particular if $m-a\ge s(s+1)/2$, there are at least two units left at the desired index $m-a-1$ for all large $a$. The pure partition factor supplies the difference. This proves (4) of Theorem also in this range. In fact one may allow $m-a\ge s(s+1)/2-cp/(8K)$ for these $p$.

