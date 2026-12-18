# Variance scales for small active entries

Use [Prices](Prices.md) and write
\[
 \begin{split}
   N&=a/L,\qquad G=\prod_i(1-e^{-w_i})^{-1}\asymp\prod_i(1+R_i/L),\\
   B_j&=\tau-v_j,\qquad D_j=1+(B_j)_+,\qquad
   K_j=\prod_i(1+D_j R_i/L),\\
   N_j&=\frac{K_j}{D_j}\,e^{\min(B_j,0)},\qquad
   r_{ul}=\pi_{ul}(1-\pi_{ul}).
 \end{split}
\]
Here $D_j$ is a width parameter indexed by a single small coordinate. The tableau factors elsewhere are indexed by partitions. We have $R/L\gtrsim\sqrt R\to\infty$ and $N\gtrsim\sqrt a$.

## 1. Single small letters

For $l=e_j$ a single unit, the following hold, for every fixed integer $k\ge0$:
\[
 \begin{split}
     \sum_u\pi_{u,e_j}&\asymp D_jN_j,\\
     \sum_u r_{u,e_j}&\asymp N_j,\\
     \sum_u r_{u,e_j}
       (1+|w\cdot u-B_j|+\textstyle\sum_i u_i/R_i)^k
                    &\le C_k N_j(1+(-B_j)_+)^k .                  \tag{1}
 \end{split}
\]
All sums in this note use the cap, unless enlarged for an upper bound.

If $B_j\le0$, both the mean and variance summands are comparable with $e^{B_j-w\cdot u}$. Sum geometrically on the full lattice for the upper bounds, reserving half the decay for moments. This costs at most a constant multiple of $G$ since $(1-e^{-x})/(1-e^{-x/2})\le2$. Use the box $u_i\le R_i/L$ for the lower bounds. The same reasoning works for $0<B_j\le2$ with bounded factors.

For $B_j>2$, each coordinate of a point with $w\cdot u\le B_j$ is bounded by $C D_j R_i/L$, giving $O(K_j)$ points. Conversely the box of sides $\delta D_j R_i/L$ for small fixed $\delta$ has $\gtrsim K_j$ points with $w\cdot u\le B_j$. It obeys the cap, since $D_j=O(L)$ and $R=o(a)$. For $m\ge0$ the number of points with $m\le |w\cdot u-B_j|<m+1$ is at most
\[
                    C(1+m)^{d-1}K_j/D_j .
\]
Indeed the first coordinate has $O(R/L)$ possibilities after fixing the others, which have bounds $C(D_j+m)R_i/L$. The exponential decay in $m$ bounds the outside mean, the variance and its moments as asserted. For a lower bound on the variance take the same small box in all directions except the first, then choose $u_1$ such that $0\le w\cdot u-B_j\le1$. This gives $\gtrsim K_j/D_j$ points with variance bounded below. The cap again holds. These proofs give, for all signs of $B_j$, a set of points with total variance $\gtrsim N_j$, with $\sum u_i/R_i=O(1)$ and $|w\cdot u-B_j|=O(1+(-B_j)_+)$.

## 2. Repeated small letters

Write $v_{\min}=\min_j v_j$ if small axes are present. For $|l|\ge2$, use $\pi_{ul}\le e^{\tau-w\cdot u-v\cdot l}$. For fixed $k\ge1$ this gives
\[
               \sum_{u,|l|\ge2} l_j^k\pi_{ul}
                         \le C_k G e^{B_j-v_{\min}}=o(N_j).         \tag{2}
\]
Factor out one occurrence of $j$ and sum the remaining nonempty multisets by geometric series. The last estimate follows from $G\le C K_j$ and $D_j e^{(B_j)_+-v_{\min}}\to0$, by (1), (3) and Section 2 of Prices.

Put $A_{ul}=1+|w\cdot u+v\cdot l-\tau|+\sum_i u_i/R_i$. Then
\[
              \sum_{u,|l|\ge2} r_{ul} A_{ul}^k=o(N)
\]
for each fixed $k$. In detail bound $A_{ul}^k$ by $C_k(1+L+w\cdot u+v\cdot l)^k$. Absorb the $u$ powers with half the main decay and the $l$ powers with one quarter of the small decay. What remains is at most
\[
                 C_k(1+L)^k G\exp(\tau-3v_{\min}/2).
\]
At bounded $L$ the small prices diverge, and at diverging $L$ one has $v_{\min}\ge\tau-o(L)$ and $\tau\asymp L$. Also $G=O(N)$ by $R/L\to\infty$ and the product bound.

## 3. Consequences

By (2) of Prices and (1)–(2) here,
\[
 \begin{gathered}
       p_j\asymp D_jN_j,\qquad
       N_j\to\infty,\qquad
       N_j(1+(-B_j)_+)^k=o(N)\quad(k\ \text{fixed}),\\
                  \frac{e^{v_j-\tau}}G\longrightarrow0.           \tag{3}
 \end{gathered}
\]
For $B_j\le0$ the first estimate and $p_j\to\infty$ prove divergence. For $B_j>0$, $K_j/D_j\gtrsim R/L$. If $L\to\infty$ then $D_j=o(L)$ and
\[
      K_j/(D_j N)\le C\prod_{i>1}(1/R_i+D_j/L)\longrightarrow0
\]
because $R_2\to\infty$ and all factors are bounded. When $L$ is bounded, $B_j\to-\infty$. These facts give the small relative size even after the displayed powers. The last limit follows from $G\to\infty$ if $B_j\ge0$, and $G e^{B_j}\asymp p_j$ if $B_j\le0$.

For the inversion put
\[
             Q_{ul}=A_{ul}/\sqrt N+\sum_j l_j/\sqrt{N_j}.
\]
The estimates imply
\[
              \sum r_{ul} Q_{ul}^2=O(1),\qquad
              \sum r_{ul} Q_{ul}^3=o(1).                           \tag{4}
\]
Indeed for $l=0$ use the interval count of [Phases, (1)](../exterior-boundary/Phases.md). For one small letter use (1) and (3) above, and for repeated small letters use Section 2. The fixed number of summands permits separate bounds on powers.

The moment bounds persist along perturbations of size $O(1/(R_i\sqrt N))$ in the main prices and $O(1/\sqrt{N_j})$ in the small prices. This follows from their proofs, since $w_i$ change by a relative $o(1)$, $B_j$ by $o(1)$ and all $K_j,D_j,N_j$ remain comparable. Keep the original scales in all normalizations. The moment bounds (4) also hold with $A_{ul}$ defined at any other price point in the same perturbation range since $|A'_{ul}-A_{ul}|\le C Q_{ul}$.
