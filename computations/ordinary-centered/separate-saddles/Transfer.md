# A transfer bound with a small change of measure on removing two letters

Local research draft, 15 December 2026. Take $V=\mathbf S_\beta(\mathbb C^N)$, $N\asymp n$, $\beta_1\le C_0 n$, $\bar k=|\beta|/N$. Use the unitary structure, $E_{ij}$ and weight spaces $V_K$ of [Transfers](../tilted-weights/Transfers.md).

Let $W$ be positive definite on $V$, block diagonal by weights and invariant under permutations of coordinate letters. For each ordered pair $i\ne j$ suppose there is a positive definite $W^{ij}$, also weight preserving, commuting with $E_{ij},E_{ji}$ and satisfying
\[
                e^{-\epsilon} W\le W^{ij}\le e^\epsilon W,
                              \qquad\epsilon=o(1).                 \tag{1}
\]
The probability of $K$ under $W$ is $\operatorname{Tr}_{V_K} W/\operatorname{Tr}_V W$.

**Lemma.** For all subsets $I$ and $0\le t\le1$,
\[
        \log\mathbb E_W e^{t\sum_{i\in I}|K_i-\bar k|}
                      \le C |I|(\sqrt n\, t+n t^2).                \tag{2}
\]
The rate of convergence of $\epsilon$ to zero does not enter the right side. In particular this works for $\epsilon$ much larger than $n^{-1/2}$.

## Proof

Put $x_i=K_i-\bar k$, $h(x)=\sqrt{n+x^2}$, $g(x)=x/h(x)$, $U=\sum_{i\in I}h(x_i)$. Use $W_t=e^{tU}W$, $W_t^{ij}=e^{tU}W^{ij}$ and $\langle\cdot\rangle_t=\operatorname{Tr}(W_t\,\cdot)/\operatorname{Tr}W_t$. The elementary bounds are $|g|\le1$, $|h'|\le1$, $|g'|\le1/\sqrt n$, and
\[
                     |x|\le g(x)x+\sqrt n .
\]
For fixed $i\in I$ start with $N g(x_i)x_i=\sum_{j\ne i} g(x_i)(K_i-K_j)$. In each summand first replace $W_t$ by $W_t^{ij}$ with the **same denominator**. The absolute trace error is bounded by
\[
               (e^\epsilon-1)\langle |x_i|+|x_j|\rangle_t          \tag{3}
\]
by (1), since the tested operator is scalar on each weight. This is the key point of the argument. The change of measure is charged against a first moment, before commuting the transfer operators.

For the reduced expression write $K_i-K_j=[E_{ij},E_{ji}]$. Move $E_{ji}$ cyclically through the trace of the first product and use $[W^{ij},E_{ji}]=0$. With $p=e_i-e_j$ in content coordinates the difference becomes
\[
       \operatorname{Tr}\big[ W^{ij}
          \big(e^{tU(K+p)}g(x_i+1)-e^{tU(K)}g(x_i)\big)
                                               E_{ji}E_{ij}\big].
\]
One may evaluate the scalar functions on all real vectors. A weight with no outgoing transfer has zero term. Since $|U(K+p)-U(K)|\le2$, the absolute value divided by $\operatorname{Tr} W_t$ is at most
\[
               C(t+n^{-1/2}) e^\epsilon
                                  \langle E_{ji} E_{ij}\rangle_t . \tag{4}
\]
This uses positivity on the weight blocks and (1). Sum over $j$ using $\sum_j E_{ji} E_{ij}\le C n^2 I_V$ from [Transfers, (3)](../tilted-weights/Transfers.md).

The tilted law is symmetric within $I$ and its complement. For $i\in I$, $j\notin I$ one has $\langle |x_j|\rangle_t\le\langle |x_i|\rangle_t$. Indeed pair every weight with its interchange of $i,j$ under the original symmetric law. The larger absolute value has the larger factor $e^{t h(x)}$. Thus the sum of (3) over $j$ is at most $2N(e^\epsilon-1)\langle |x_i|\rangle_t$. Combining the estimates gives
\[
      \langle |x_i|\rangle_t
        \le \sqrt n+C n(t+n^{-1/2})
                         +2(e^\epsilon-1)\langle |x_i|\rangle_t .
\]
Absorb the last term. Since $h(x)\le\sqrt n+|x|$, the derivative of $\log\operatorname{Tr}W_t$ is bounded by $C|I|(\sqrt n+n t)$. Integrate from zero and use $h(x)\ge|x|$ to prove (2).

## Consequences

Let $|\mu-\bar k|=O(1)$, $v_i=|K_i-\mu|/n$ and $P=o(\sqrt n)$. For any fixed $L>0$,
\[
         \mathbb E_W e^{L\sqrt n\sum_{i\in I}v_i}\le C_L^{|I|}.
\]
Hence the subset and product estimates in [Transfers, Section 3](../tilted-weights/Transfers.md) hold for this law. In particular with $b_i^*=\exp(C_2 P v_i)-1$, for $y\ge0$ and any event $\mathcal E$,
\[
      \mathbb E_W\left[\mathbf1_{\mathcal E}\prod_i(1+C_3 y b_i^*)\right]
        \le \Pr_W(\mathcal E)^{1/2}\exp(C_4 n y P/\sqrt n).         \tag{5}
\]
For any fixed $\eta>0$ the event
$\max b_i^*>n^{1/32}$ or $\sum b_i^*>\eta n$ has probability $O_L(n^{-L})$ for every $L$. For the first part use the subset estimate on one index at the threshold $v_i=\log n/(32 C_2 P)$ and sum over indices. For the other use (5) at $y=n^{-1/32}$, $C_3=1$ as in the cited proof.
