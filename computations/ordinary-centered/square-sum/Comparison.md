# Ordinary Foulkes from the sum of squares below long rows

Local research draft, 14 December 2026. Independent review is outstanding. Work in characteristic zero. For $1\le a<b$, $\lambda\vdash ab$ put
\[
          S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
\]

**Theorem.** Fix $r\ge3$ and $\delta>0$. There exists $\gamma>0$ depending only on these choices such that, for all sufficiently large $b$,
\[
    \lambda_r\ge\delta ab,\qquad
          \sum_{i>r}\lambda_i^2\le\gamma a^3\log a
               \quad\Longrightarrow\quad T\ge S .                 \tag{1}
\]
If $\ell(\lambda)\le a$ and $b\le20a$, these hypotheses give the stronger
\[
                             T\ge a^{(b-a)/2} S>0                  \tag{2}
\]
for sufficiently large $a$. The number of lower rows is unrestricted. In particular, for any fixed $C>0$, a bound $C a^3$ on the sum of squares suffices eventually. The constant and onsets are implicit.

## 1. Transition at comparable parameters

When $\ell(\lambda)>a$ the source vanishes by the tensor power bound. Otherwise split the top $r$ entries $\alpha$ from the rest $\beta$, and write $m=|\beta|$, $L=|\alpha|=ab-m$, $P=\sum_i\beta_i^2$. We have $L\ge r\delta ab$ and $\alpha_r\ge\delta L$. As in [the split comparison](../linear-tails/Comparison.md), $[s_\lambda]h_n[h_d]=[s_\alpha] R$ at $(n,d)=(a,b),(b,a)$, with $R$ of [Cycles](Cycles.md). This is the exact split of the Weyl alternant on the two alphabets.

Take $b\le20a$. In [Concentration, (1)](Concentration.md) the degree remaining after subtracting the mean lower content is $D=L/n$, comparable to $n$ at both endpoints. In particular
\[
             G_n=1+n^2/D^2+P/(nD^2)\le C_{r,\delta}(1+P/a^3).
\]
Choose $\gamma$ sufficiently small that the hypotheses of [Fourier](Fourier.md) hold at both endpoints for large $a$. The leading tilt $h$, $x$, Hessian and $\Delta(h)$ in (1) there are common since $\alpha,L$ are identical. Both multiplicities are positive. With $q=b-a$ the result is
\[
   \log(T/S)
       =\log\frac{J_{b-r}(\beta)}{J_{a-r}(\beta)}
                  +(r-2)q\log a+O_{r,\delta}(q+P/a^3),             \tag{3}
\]
where $J_k(\beta)=s_\beta(1^k)$.

Indeed $B_n=(L/n)^{r-1}/(r-1)!$ gives
$b\log B_b-a\log B_a=q\log B_b-(r-1)a\log(b/a)=(r-1)q\log a+O(q)$.
The factorial costs $q\log a+O(q)$, the common tilt powers cost $O(q)$ and the remaining powers have bounded ratios. By (1) of Cycles the two analytic factors cost $O(G_a+G_b)$ in log ratio with constants fixed before choosing $\gamma$. Thus (3) holds even when $P/a^3$ is unbounded. The dimension ratio is at least one by rank inclusion. Since $q\ge1$ and $r\ge3$, decreasing $\gamma$ once more makes the error less than $\tfrac12 q\log a$ for large $a$. This proves (2).

## 2. A larger target block

For $b\ge a^2$ use [OpenAI's quadratic stabilization](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex), with equality at $a=1$. Thus it remains to take $20a<b<a^2$, so $a\to\infty$. The source satisfies
\[
                   S\le J_a(\beta)\binom{b+r-1}{r-1}^a             \tag{4}
\]
by restriction to the upper and lower alphabets in the ordered tensor power, as in [the retained dimension bound](../virtual-tails/Comparison.md). Crucially this keeps the actual lower dimension.

Cauchy–Schwarz gives $m\le\sqrt{aP}\le a^2\sqrt{\gamma\log a}$. A block of outer degree a fixed multiple of $a$ could be too small for this tail. Choose an integer $K\ge 20$ with $1/(rK)<\delta/4$. Put
\[
                 u=r\left\lceil K(a+m/a)/r\right\rceil .
\]
If $b<2u$, use just the single block of size $n_1=b$. Otherwise take $k=\lfloor b/u\rfloor$, $n_i=u$ for $i<k$, $n_k=b-(k-1)u$. In all cases
\[
          20a\le n_i\le C_K a(1+\sqrt{\gamma\log a}),\qquad
                              \sum_i n_i=b .                      \tag{5}
\]
Use the entire $\beta$ in the last block, and the empty partition in the others.

Here are the details of top-row allocation for more than one block. Put $g_j=\alpha_j-\alpha_{j+1}$ for $j<r$. Give block $i<k$ the differences $g_j^{(i)}=r\lfloor n_i g_j/(br)\rfloor$ and give the last the remaining differences, all nonnegative. Set
\[
       \alpha_r^{(i)}
          =\left(n_i a-\mathbf1_{i=k}m-\sum_{j<r}j g_j^{(i)}\right)/r.
\]
Integrality follows at $i<k$ by divisibility of $u$ and the rounded differences, then at $i=k$ by summation. The top labels sum rowwise to $\alpha$. For $i<k$ the last top part is at least $n_i\alpha_r/b$. For the last block it is at least
\[
             n_k\alpha_r/b-m/r-O_r(k)
                           \ge (\delta/2)n_k a
\]
for large $a$, since $n_k\ge K(a+m/a)$, $k\le a$, and $\alpha_r/b\ge\delta a$. The lower part $\beta_1\le\sqrt P=o(a^2)$ fits. For one block the same last-part lower bound is automatic. Thus the block labels all meet the height and leading fraction hypotheses of Fourier with constants independent of the number of blocks.

## 3. Applying the quantitative estimates

For every block take $n=n_i$, $d=a$ and $D=|\alpha^{(i)}|/n_i$. Then $c_{r,\delta}a\le D\le a$ and
\[
       G\le 1+C_{r,\delta} n_i^2/a^2+C_{r,\delta} P/(n_i a^2)
                         \le C'_{r,\delta,K}(1+\gamma\log a).
\]
The constants in the hypotheses $D\le C_0 n$, $d\le C_0 D$ of Concentration are independent of $\gamma$. The lower partition fits in rank $n_i-r$. By choosing $\gamma$ sufficiently small, [Fourier, (1)](Fourier.md) thus gives positive target multiplicities simultaneously for all blocks for large $a$.

In the final block, the tilt is bounded and the Vandermonde costs at most a fixed power of $a$ by the staircase shift and (5). The exponential $B^{n_k}$ contributes $(r-1)n_k\log a+O(n_k)$ in logarithms. Since $\log n_k\le \log a+O(1+\log\log a)$, the factorial and all other costs in Fourier give
\[
       T_k\ge J_{n_k-r}(\beta)\exp\left(
                     (r-2)n_k\log a-O(n_k(1+\log\log a))\right).
\]
Indeed the log loss from $\mathcal H_{n_k}$ is $O(G)=O(\log a)$. Multiplication by one fixed nonzero highest vector from each other block gives an injection of the last highest weight space into the full target highest weight space, by the integral domain property of the symmetric algebra and the product rule for raising operators. Thus $T\ge T_k$. The dimension retained here is at least $J_a(\beta)$. With $n_k\ge20a$ and $20(r-2)>2(r-1)$ this dominates (4), proving (1).

## 4. Examples and the remaining gap

Take $b=a+1$ and three leading parts. Set $\lambda_4=\lfloor a^{3/2}(\log a)^{1/4}\rfloor$, followed by $a-4$ parts of length $\lfloor a/2\rfloor$, and distribute the remaining area as equally as possible among the top three. The lower sum of squares is $O(a^3\sqrt{\log a})$, so (1) and (2) apply, for example with $\delta=1/8$. The fourth part exceeds every fixed multiple of $a^{3/2}$. This label is outside the [linear condition](../linear-tails/Comparison.md) as well as the [two total-size conditions](../virtual-tails/Comparison.md) for any fixed choice of the number of macroscopic parts.

Replacing just that fourth part by $\lfloor a^{7/4}\rfloor$ and readjusting the first three gives a lower sum of squares of order $a^{7/2}$. This no longer meets (1), although it has the same limiting row proportions. The result makes no claim of failure on such labels. Cases with fewer than three macroscopic parts and those with growing numbers of leading parts are also not covered by this theorem. The unrestricted conjecture remains open here.

