# A concentration estimate from transfers between two coordinates

Local research draft, 15 December 2026. We use a polynomial irreducible $V=\mathbf S_\beta(\mathbb C^N)$ with $N\asymp n$, $\ell(\beta)\le N$, $\beta_1\le C_0 n$. Write $V_K$ for its weight spaces and $\bar k=|\beta|/N$. Give $V$ a unitary structure for $U(N)$. Write $E_{ij}$ for the induced Lie algebra action of a matrix unit, so $E_{ij}^*=E_{ji}$ and on $V_K$ one has $E_{ii}=K_i$.

In the notation of [the trace estimate](../signed-integral/Trace.md), for real $s$ use
\[
  T_K=\sum_{i<j:K_i=K_j} (ij)|_{V_K},\qquad
  Z_N(s)=\sum_K\operatorname{Tr}_{V_K}e^{sT_K},\qquad
  \Pr_s(K)=\operatorname{Tr}_{V_K} e^{sT_K}/Z_N(s).
\]
The permutations act on the coordinate alphabet. Here the tilted weight distribution can differ from the dimension distribution by a factor exponential in $\sqrt n$.

**Lemma.** For $|s|\le C_1 n^{-3/2}$, any set $I$ and any signs $\sigma_i=\pm 1$ on $I$,
\[
   \log\mathbb E_s\exp\left(t\sum_{i\in I}\sigma_i(K_i-\bar k)\right)
     \le C |I|\big(nt^2+n^2 |s|t\big),\qquad 0\le t\le1.           \tag{1}
\]
In particular with $|\mu-\bar k|=O(1)$ and $v_i=|K_i-\mu|/n$, for every fixed $L$,
\[
 \mathbb E_s e^{L\sqrt n\sum_{i\in I}v_i}\le C_L^{|I|},
 \qquad
 \Pr_s\{\max_i v_i>x\}\le C n e^{-c n x^2}\quad (0\le x\le1).      \tag{2}
\]
The constants are uniform in $\beta$ under the stated bounds.

## 1. The norm needed for a single direction

On $V\otimes\mathbb C^N$ write $Q=\sum_{i,j}E_{ij}\otimes e_{ji}$, where $e_{ij}$ acts on the defining representation. This is self-adjoint. On a Pieri constituent $\mathbf S_{\beta+e_l}$ its eigenvalue is $\beta_l+1-l$. Indeed the Casimir $\sum E_{ij}E_{ji}$ commutes with every matrix unit by the bracket formula. On a highest weight vector its scalar is $\sum_i\beta_i(\beta_i+N+1-2i)$ by commuting the raising operators past the lowering operators. The coproduct of this Casimir differs from the two separate Casimirs by $2Q$. Subtracting the scalar at $\beta$ and the scalar $N$ at the defining representation gives the eigenvalue after division by two. In particular $\|Q\|\le\max(\beta_1,N)\le C n$. Taking the $i$-th diagonal block of its square gives the operator inequality
\[
                   \sum_j E_{ji}E_{ij}\le C n^2 I_V .             \tag{3}
\]

## 2. A transfer in a weighted trace

Extend $\sigma$ by zeros. Write $U(K)=\sum_i\sigma_i(K_i-\bar k)$, $W_K=e^{tU(K)}e^{sT_K}$, $F(t)=\sum_K\operatorname{Tr} W_K$. For $i\ne j$ put
\[
      L_{ij}=\sum_K\operatorname{Tr}_{V_K} W_K E_{ij}E_{ji},
      \qquad
      R_{ij}=\sum_K\operatorname{Tr}_{V_K} W_K E_{ji}E_{ij}.
\]
Both are nonnegative. Remove from each $T_K$ all transpositions meeting either $i$ or $j$, writing $T_K^0$ for the resulting operator. The difference has norm at most $2N$ and commutes with $T_K^0$ since $T_K$ is central in the stabilizer algebra. Thus, in positive operator order,
\[
          e^{-2N|s|}e^{sT_K^0}\ \le\ e^{sT_K}\
                             \le e^{2N|s|}e^{sT_K^0}.              \tag{4}
\]
The same factors compare $L_{ij},R_{ij}$ with the expressions $L_{ij}^0,R_{ij}^0$ using the reduced transpositions. Multiplication inside the trace by a positive semidefinite operator preserves the scalar inequalities, even if the operators in the trace do not commute.

The direct sum of the $T_K^0$ commutes with $E_{ij}$ and $E_{ji}$. Every remaining permutation avoids both letters and the test of equal contents for that transposition is unchanged by these transfers. The $E_{ij}$ transfer raises $U$ by $\sigma_i-\sigma_j$. Cyclicity of the full trace therefore gives
\[
          L_{ij}^0=e^{t(\sigma_i-\sigma_j)}R_{ij}^0,\qquad
          |L_{ij}-R_{ij}|\le
                  (e^{2t+4N|s|}-1)R_{ij}.                        \tag{5}
\]
On the other hand, $\sum_j[E_{ij},E_{ji}]$ acts on $V_K$ by $N(K_i-\bar k)$. Hence
\[
 \begin{split}
     N F'(t)&=\sum_{i\in I}\sigma_i\sum_{j\ne i}(L_{ij}-R_{ij}),\\
     |N F'(t)|&\le C(t+N|s|)|I|\,n^2 F(t)
 \end{split}
\]
by (3) and (5) on $0\le t\le1$. Integrating the bound for the logarithmic derivative proves (1). Taking $t=L/\sqrt n$ with $L>0$ and summing over signs gives the first part of (2). For the second, take a singleton and $t=c_2 x$ with $c_2>0$ small in the exponential Markov inequality for each sign. The linear cost $O(\sqrt n\,x)$ is absorbed into a constant and an arbitrarily small multiple of $n x^2$. A union bound proves (2).

## 3. A product estimate

Suppose $1\le P=o(\sqrt n)$, choose a fixed $C_2>0$ and put $b_i^*=\exp(C_2P v_i)-1$. By (2), for each fixed integer $p\ge1$
\[
           \left\|\prod_{i\in I} b_i^*\right\|_{L^p(\Pr_s)}
                            \le (C_p P/\sqrt n)^{|I|}.             \tag{6}
\]
Indeed $e^x-1\le x e^x$ and $\sqrt n\,v_i\le e^{\sqrt n v_i}$. Consequently for any fixed $C_3>0$ and $y\ge0$ the expectation of $\prod_i(1+C_3 y b_i^*)$ on an event of probability $u$ is at most
\[
               u^{1/2}\exp(C_4 n y P/\sqrt n)                     \tag{7}
\]
by expanding over subsets and applying (6) with $p=2$.

For any fixed $\epsilon>0$, except with probability $O_L(n^{-L})$ for every fixed $L>0$,
\[
              \max_i b_i^*\le n^{1/32},\qquad
                                  \sum_i b_i^*\le\epsilon n.       \tag{8}
\]
The maximum follows from (2) at $x=\min(1,\log n/(32 C_2 P))$. On the maximum event, $\prod_i(1+n^{-1/32} b_i^*)\ge\exp(n^{-1/32}\sum_i b_i^*/2)$. Apply (7) with $u=1$ and $y=n^{-1/32}$, then Markov. This proves (8) even if $P/\sqrt n$ vanishes very slowly.
