# Ordered weights after separating several leading rows

In the setting of [Allocation-step](Allocation-step.md), define
\[
    m_i=\frac{\alpha_i-\xi}{n\sigma},\qquad
    z_0=\frac{a-\xi}{\sigma}=\sum_{i=1}^t m_i,\qquad
    m_t\ge Q^{-1}.
\]
Here $n=r+t$. Use the parameters $h_i$ of [Allocation, Section 1](Allocation.md) giving these means at $z_0$, in particular $h_i\le tQ$. Let $K$ be the balanced multiplicity of the full label and $D$ the dimension of the tail in rank $r$.

**Proposition.** For each fixed $t\ge2$ under the above assumptions and $w\ge Q^{4000}$,
\[
 \log(K/D)=r\big((t-1)\log\sigma+f(z_0)+\sum_i h_i m_i\big)
                                                 +O_t(r/Q^{30}).   \tag{1}
\]
In particular $K/D$ differs from $(\prod_{i=2}^t\sigma m_i)^r$ by a factor between $e^{-C_t r\log Q}$ and $e^{C_t r\log Q}$, by (3) of Allocation, $z_0\ge Q^{-1}$ and $0\le h_i m_i\le t$.

## 1. Exact branching and the upper estimate

At tail rank $j$ denote the leading parts by $A_1,\ldots,A_t$, the tail by $\tau^{(j)}$ and its mean by $\xi_j$. Keep $\sigma,\xi$ fixed at their starting values. The current full size is $(j+t)a$. Put $z_j=(a-\xi_j)/\sigma\ge0$ since the leading parts have mean at least the total mean.

Branching away a single full coordinate of degree $a$ amounts to an ordinary tail step removing $d$ and an allocation $\sum p_i=a-d$ satisfying
\[
          p_i\ge0,\qquad
          A_i-p_i\ge A_{i+1}\ (i<t),\qquad
          A_t-p_t\ge\tau^{(j)}_1.                                  \tag{2}
\]
The new leading parts are $A_i-p_i$. All such choices have multiplicity one. Divide by the initial $D$ and telescope the ordinary tail dimension probabilities. At any stopping rank $j$ the quantity $K/D$ is the integral over tail paths, summing over admissible allocations with counting measure, of the remaining ratio $K_j/D_j$. Here $K_j$ refers to the full label at $j+t$ sites and $D_j$ to the tail at $j$ sites. We have
\[
                          |\log(K_j/D_j)|\le C_t (j+t)H.            \tag{3}
\]
Indeed $D_j$ is at most the full dimension and the ratio of full dimension to $D_j$ is at most $(1+b^2)^{t(j+t)}$ by Weyl dimension. The balanced weight is maximal by two-coordinate strings and there are at most $(1+b^2)^{j+t}$ weights.

For $j\ge j_0=\lceil r/Q^{40}\rceil$ use the potential
\[
 \mathcal P_j=j\big((t-1)\log\sigma+f(z_j)\big)
                       +\sum_i h_i(A_i-\xi)/\sigma.
\]
It has $|\mathcal P_r-r((t-1)\log\sigma+f(z_0)+\sum_i h_i m_i)|\le t^3$ because $n-r=t$. We have $z_{j-1}=z_j+Y/(j-1)$, with $Y=(d-\xi_j)/\sigma$. Thus
\[
 \mathcal P_{j-1}-\mathcal P_j
   \le -(t-1)\log\sigma-f(z_j)+\beta(z_j)Y-\sum_i h_i U_i             \tag{4}
\]
where $U_i=p_i/\sigma$. The difference between the two sides is at most $C_t Q^4 Y^2/(j-1)$ in modulus by Allocation. Put on each admissible step the multiplier $\exp(\mathcal P_{j-1}-\mathcal P_j)$ and restrict to paths within the variance window. Call this positive path measure $R$, always starting with ordinary tail probabilities and counting allocations. By [Allocation-step, (3)–(4)](Allocation-step.md) each outgoing mass is at most $1+C_t Q^{-350}$.

At the endpoint, $A_i\ge\xi_{j_0}\ge\xi-2rF$ by interlacing. Hence
\[
             \mathcal P_{j_0}\ge-C_t(j_0\log Q+rQ/\sqrt w).
\]
The unrestricted paths exiting the variance window contribute at most $e^{C_t r H}$ times (1) of Allocation-step by counting at most $(1+b)^t$ allocations per step and using (3). This is negligible even compared with $e^{-C_t r H}$. Telescoping (4) to $j_0$ and using (3) proves the upper estimate in (1).

## 2. Preparing a gap even at equal leading parts

Let $p=\lceil r/Q^{60}\rceil$. For the first $p$ tail steps restrict $Y$ to $[-Q^{-200},0]$. While within the variance window these events have conditional probability at least $c Q^{-200}$ by (2) of Allocation-step. They ensure $|z_j-z_0|\le C Q^{-200}p/r$. Their joint ordinary probability with no variance exit is at least $\exp(-C p\log Q)$ by (1) there. One may first allow paths to stop at any exit, then subtract the ordinary exit bound.

Write $C$ for the total number of boxes to remove from the leaders over these steps. Then
\[
              C/\sigma=p z_0+O(p Q^{-200}).
\]
Choose numbers $\gamma_i=(i-\sum_k k m_k/z_0)/(4t)$, so that $|\gamma_i|\le1/4$, $\gamma_{i+1}-\gamma_i=1/(4t)$ and $\sum m_i\gamma_i=0$. Prescribe the total removals $R_i$ from each row by rounding $p\sigma m_i(1+\gamma_i)$ down for $i\ge2$ and assigning the remainder to $i=1$. Then
\[
   R_i/\sigma=p m_i(1+\gamma_i)+O_t(pQ^{-200}+1/\sigma).
\]
These numbers are nonnegative. The proposed new leading parts form a partition. More precisely, if a further $k$ steps were to remove exactly $k\sigma m_i$ from each, the gap between parts $i$ and $i+1$, divided by $\sigma$, would be
\[
 (n-p-k-p\gamma_i)(m_i-m_{i+1})+
                 \frac{p}{4t}m_{i+1}+O_t(pQ^{-200}+1/\sigma).       \tag{5}
\]
Throughout $0\le k\le r-p-j_0$ this is at least $c_t p m_i$, since $j_0\gg p$ and $m_i\ge Q^{-1}$. The proposed bottom leader stays at least $\xi+c j_0\sigma m_t$, which exceeds all tail parts by interlacing and $2rF\ll j_0\sigma/Q$.

It remains to realize the proposed totals by strips with precisely the individual sizes $a-d$ in the first $p$ steps. Each size is at most $2\sigma z_0\le C/t$ for large $b$. The skew shape between the original and proposed leaders has $C$ boxes and at most $t$ rows. Its Schur polynomial is nonzero on $t$ letters, by filling row $i$ with letter $i$. Therefore its Schur expansion has at least one constituent of size $C$ and length at most $t$, by skew Schur positivity. Every such constituent dominates the decreasing rearrangement of the required strip sizes, since its first $h\le t$ parts sum to at least $h C/t$. The weight therefore occurs by the dominance criterion, equivalently by successive balancing along two-coordinate strings. Use $p$ letters for the weight. The skew tableau gives the interlacing steps in reverse order by using reversed content. The bottom leader is always at least its proposed endpoint during the first $p$ steps, so the interface in (2) is satisfied. Choose one such allocation path for each of the selected tail paths.

## 3. Continuing after the gap is prepared

From rank $r-p$ to $j_0$ take at each step the probability law obtained by normalizing (3) of Allocation-step, initially without the interface or leader restrictions (2). Stop at variance exit or at $|z_j-z_0|>Q^{-140}$. Before stopping the expected increment variable $Y$ has modulus of its mean at most $C_t Q^{-350}$, and each $\mathbb E U_i$ differs from $m_i$ by at most $C_t Q^{-138}m_i$ by (2)–(3) of Allocation and (4) of Allocation-step. Here $L_i(z_j)$ stays comparable to $m_i$ since $z_0\ge Q^{-1}$. The conditional second moments of $Y,U_i/m_i$ are at most $C_t Q^4$ by (5) there.

The ordinary tail law dominates the marginal density of each normalized step up to a factor $e^{C_t H}$. Indeed $e^{\beta Y}\le e^t$ on $Y\le z_j$, $f\ge-C_t\log Q$, and the allocation count is at most $(1+b)^t$. For variance exits one must include the selected prefix. With the prefix drawn by ordinary probability conditioned on the event in Section 2, this adds a factor at most $e^{C p\log Q}$. Hence (1) of Allocation-step bounds the probability of any variance exit before or at the stop by $o(1)$.

The accumulated absolute drift of $z_j$ is $O_t(Q^{-350}\log Q)$ after the prefix. The stopped centered sum has variance $O_t(Q^4/j_0)$, since its increments contain the factor $1/(j-1)$. The martingale maximal inequality thus rules out a mean exit with probability $1-o(1)$. Also with probability $1-o(1)$, simultaneously through the whole continuation,
\[
 \begin{gathered}
      \left|\sum_{\rm first\ k}(U_i-m_i)\right|
                  \le r Q^{-110}m_i,\qquad
      U_i\le Q^5 m_i,\qquad
                 \sum Y^2/(j-1)\le Q^{10}.                          \tag{6}
 \end{gathered}
\]
For the first use the same maximal inequality with variance at most $C_t r Q^4 m_i^2$ and the displayed drift of $U_i$ above. For the second use (5) of Allocation-step and $b e^{-c_t Q^3}=o(1)$. For the last use Markov's inequality with expectation $O_t(Q^4\log Q)$. All these statements are for the stopped process.

By (5) and $r Q^{-110}\ll p$, the gap before each step is at least $c'_t p\sigma m_i$ and the next removal is smaller than that gap. The last leader stays above $\xi+c' j_0\sigma m_t$ even after removal. Thus all steps meet (2). At the endpoint $|A_i-\xi|\le C_t j_0 \sigma m_i$, so $|\mathcal P_{j_0}|\le C_t j_0 H$ by $h_i m_i\le t$. Also $|\mathcal P_{r-p}-\mathcal P_r|\le C_t p H$ from the initial totals, $|f|\le C_t H$ on these paths and $|\beta|\le tQ^2$.

On the successful continuations the log density of the normalized steps relative to ordinary tail probability and counting measure on allocations is at most
\[
         \mathcal P_{j_0}-\mathcal P_{r-p}
                         +C_t(Q^{14}+rQ^{-350})
\]
by (4), (6) and the normalizations. With (3), the prefix probability and a success probability of at least $1/2$, this proves the lower estimate in (1).

## 4. A consequence for events at intermediate ranks

Give paths their actual balanced probability by weighting ordinary tail mass and counting measure by $K_j/D_j$ at the endpoint, then dividing by $K/D$. For any event determined by a prefix ending at or before $j_0$ in time order (rank at least $j_0$), its balanced probability is at most
\[
       e^{C_t r/Q^{30}} R(\text{prefix event})
                                 + e^{-c r w/Q^{1120}},             \tag{7}
\]
where $R$ uses only that prefix, with no normalization. Indeed complete to $j_0$ inside the variance window. Each further outgoing mass is at most $1+C_t Q^{-350}$, the final cost is bounded as in Section 1, and the denominator uses (1). Exits are charged at their ordinary cost times $e^{C_t rH}$, absorbing this factor into the exponent. The same proof works for a disjoint collection of first-exit prefixes by summing their completed masses.

