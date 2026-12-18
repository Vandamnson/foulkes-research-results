# A simplex integral for the signed lower alphabet

Local research draft, 14 December 2026. The identity in Section 1 is exact through a specified degree. The integral used at the end is an asymptotic replacement.

## 1. An algebraic identity

Take $F=M+r$ positive log letters $y_i$ and $r$ subtracted log letters $b_j$. Use a common unital functional $L$ on each positive letter, independently, and let $Y$ denote this signed list. Fix a number $\mu$. Write $\Sigma=\{t_j\ge0,\ \sum_{j=1}^r t_j\le1\}$, with ordinary $r$-dimensional measure. Put
\[
       q_k(t,x)= L(e^{x(k-\mu)y})
                         -\sum_{j=1}^r t_j e^{x(k-\mu)b_j}.
\]
For each partition $\rho$, denote by $\mathcal T_M(\rho)$ its semistandard tableaux on $M$ letters, with contents $K_i$. Then as Taylor series in $x$ modulo $x^{M+1}$,
\[
  L^{\otimes F}\left[e^{-\mu x p_1(Y)}s_\rho(e^{xY})\right]
       \equiv \frac{F!}{M!}\int_\Sigma
             \sum_{K\in\mathcal T_M(\rho)}
                               \prod_{i=1}^M q_{K_i}(t,x)\,dt .    \tag{1}
\]
Here and below the tableau sum counts multiplicities. For $\ell(\rho)>M$ the right side vanishes.

**Proof.** By [logarithmic translation](../linear-tails/Translation.md), through degree $M$ the left side is obtained by symmetrizing the ordinary rank-$M$ tableau expansion and then evaluating the symmetric functions in the signed log list. In a monomial using $l$ indices with positive exponent, fix the assignments of $h$ of these indices to subtracted letters with counts $h_j$ summing to $h$. The multiplier for the other $l-h$ distinct positive assignments after expectation, including the subtracted multiplicities, is
\[
             (-1)^h\frac{F^{\underline{l-h}}}{M^{\underline l}}
                                     \prod_j h_j!.
\]
In the integral, unused indices give $1-\sum t_j$, positive assignments give the corresponding moments and each negative assignment gives $-t_j$ times the power of its log. Integrating the remaining scalar factor gives
\[
     (-1)^h\frac{F!}{M!}\frac{(M-l)!\prod h_j!}{(M-l+h+r)!},
\]
the same multiplier by $F=M+r$. This proves (1).

## 2. Analytic hypotheses

Use [the upper contour setup](../intermediate-rows/Contour.md) allowing $1\le h<r$ as in [Extension](../volume-gain/Extension.md). We change the size assumptions as follows. Here $n\asymp d\to\infty$, $r$ is fixed, $\ell(\beta)\le N=n-r$, $\beta_1\le C n$, $m=|\beta|$, $\mu=m/n$, $D=d-\mu\asymp n$. The first $h$ rows have positive limiting proportions. The $r-h$ intermediate upper rows are $o(nd)$, with scales $A_i$ as in Contour. Assume
\[
  P=\max_{i>h} n/A_i\le C n^{2/5},\quad
  B=\frac{D^{h-1}}{(h-1)!}\prod_{i>h}A_i,\quad
  \omega=n^2/B=O(\sqrt n),\qquad \omega P^2=O(n).                  \tag{2}
\]
We work at the upper letters $X_i=e^{w_i/d_i}$ in a fixed small complex neighborhood of the real limiting tilt on the gauge $\sum_{i\le h} w_i=0$. In this note we need only $\omega=O(\sqrt n)$ and $P=O(n^{2/5})$. The final inequality in (2) will enter the trace estimates.

Use $H,L$ from Contour (2), and $a_0=L(y)$ in the **uncentered** coordinate $y=-\log u$. In (1) use $L$ on $y-a_0$ and subtracted logs $b_j=-\log X_j-a_0$. Write
\[
 \begin{split}
       q_k(t)&=L(e^{(k-\mu)(y-a_0)})-\sum_j t_j e^{(k-\mu)b_j},\\
       g_l(k)&=H^{-l} e^{-l a_0(k-\mu)} h_{d-k}(X^l)\quad(l\ge2).
 \end{split}                                                       \tag{3}
\]
Use $V_\beta=\mathbf S_\beta(\mathbb C^N)$ of dimension $J$. For a weight $K$ let $V_K$ be its weight space, $\chi_K$ the ordinary trace on $V_K$ of permutations fixing $K$, and $S_K$ that stabilizer. It permutes coordinates of equal content. For $\pi\in S_K$ the value $k_c$ is the common content on a cycle $c$.

## 3. Reassembling the cycles

For $R(X)$ as in [Lower](../intermediate-rows/Lower.md), and some $c_*>0$, we have
\[
 \begin{split}
 \frac{n!R(X)}{H^n J(\prod X_i^\mu)e^{a_0 r\mu}}
   =\frac{n!}{N!J}\int_\Sigma
       \sum_{K}\sum_{\pi\in S_K}\chi_K(\pi)
             \prod_{i:\pi i=i} q_{K_i}(t)
             \prod_{c:|c|\ge2} g_{|c|}(k_c)\,dt
                                    +O(e^{-c_* n}).                 \tag{4}
 \end{split}
\]
The outer sum is over distinct weights. 

We first check the algebra, deferring negligible terms. In a permutation moving $f$ points split off its moved root letters as in [Lower, (5)](../intermediate-rows/Lower.md), using the extended fixed-point rule on $F=n-f$ sites so $M=N-f$. Apply (1) to the fixed part. The common twist gives $\prod X_i^\mu$ and
\[
       e^{a_0(|\rho|-\mu M)}
             =e^{a_0 r\mu}\,e^{-a_0(\text{moved degree}-f\mu)}.
\]
The latter exponential is included in (3). For fixed first-block contents, the skew character on the $f$ letters is the trace on the corresponding first-block weight space of $V_\beta$. This follows by ordinary branching on the two alphabets. Weights on the first $M$ letters can be multiplied by the product of $q$ factors without changing this identity.

For a moved cycle of length $l$ the $l$ roots of $z$ are the eigenvalues of $z^{1/l}$ times the cycle permutation matrix. Taking traces in the original weight basis, only weights fixed by that permutation contribute, so the power of $z$ is exactly their common content. This gives the remaining $g_l(k_c)$, with zero beyond the cap. Summing the same moved type in $S_n$ instead of $S_N$ contributes $n^{\underline f}/N^{\underline f}$. The factor $F!/M!$ from (1) cancels its dependence on $f$, giving $n!/N!$. This proves the stated expression after replacement of the Taylor expansions.

## 4. Quantifying the replacements

For $f\ge n/4$ either the original or replacement expression is negligible. To give details, the profile bound in [Lower, (9)](../intermediate-rows/Lower.md) has total $e^{O(\omega+1)}$, since $n/B=O(n^{-1/2})$. Its part with $f\ge n/4$ costs $e^{-c n\log n}$ by inserting $n^{f/8}$, since the tilted total is at most $\exp(O((1+\omega)n^{1/4}))$. Each original term has at most an additional factor $e^{C n}$ by the unsigned dimensions estimate of [Cycles, Section 3](../square-sum/Cycles.md) and the ordinary bounds on the fixed and moved rules. For the integral, the product of fixed terms on a weight has modulus at most $C^n e^{C P\sum_i v_i}$ where $v_i=|K_i-\mu|/n$. The absolute trace at $K$ is bounded by $\dim V_K$. The rank-$N$ weight average is therefore at most $e^{C' n}$ by [Lower, (2)](../intermediate-rows/Lower.md) since $P=o(\sqrt n)$. Also $|g_l(k)|\le C^l B^{1-l}$ since $|k-\mu|\le C n$. The polynomial factor $n!/N!$ is harmless.

For $f<n/4$ the cost of replacing actual fixed points by the extended rule is at most $e^{-c n+C'(1+\omega)}$, using the low-degree estimates of Lower with the following improvement. On an error letter $v_i\ge c>0$. Since $\beta_1=O(n)$, [the linear concentration estimate](../linear-tails/Weights.md) gives probability at most $e^{-c n s}$ for $s$ specified errors in the full rank-$N$ tableau. Apply Hölder to the proof of Lower (8), retaining that factor with a smaller $c$, since all exponential bounds there permit fixed multiples after reducing $c_2$ in (7) there. Sum over the error subsets and profiles. For $F<n/2$ use the same sharper probability in the rank-$n$ argument of Lower, Section 3.

For the terms above degree $M$ in the original expression use the large-circle bound of Lower, Section 3. For the simplex expression take $|x|=R_0$ in (1). The product of the $M$ factors is at most $C^n e^{C R_0 P\sum v_i}$, the expectation at most $e^{C_1 n}$ with $C_1$ independent of $R_0$ for large $n$ by the same subset bound. The other normalizing factors are bounded by an additional $e^{C n}$ times the profile bound independently of $R_0$. Thus the tail above degree $M$ costs at most $e^{C_2 n}R_0^{-M}/(R_0-1)$ before summation of that profile bound. This pays $e^{-A n}$ for any fixed $A$ by taking $R_0$ sufficiently large, since $M\ge n/2$ here. All estimates apply at the stated complex tilts. Combining them gives (4) with exponential error.

