# Three large rows and a product bound at arbitrary gaps

Research draft. Fix a height bound $r\ge3$, a number $\epsilon>0$, and $c_*>0$. For $a<b$ and $\lambda\vdash ab$ of length at most $r$, set
\[
          V=\prod_{i=2}^r(1+\lambda_i/b),\qquad
                    S=[s_\lambda]h_a[h_b],\quad T=[s_\lambda]h_b[h_a].
\]

**Theorem.** For all sufficiently large $b$ the ordinary comparison $T\ge S$ holds under
\[
                                 V\ge c_* a^{1+\epsilon}.          \tag{1}
\]
In particular for any fixed $\delta>0$ it holds whenever $\lambda_3\ge\delta ab$, without further conditions on the remaining parts other than the height bound. This follows from (1) with $\epsilon=1$, $c_*=\delta^2$. The product hypothesis also permits at most two such large rows. As usual the onset is not explicit.

For $a=1$ or $b\ge a^2$ use equality or [OpenAI's quadratic stabilization](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex), respectively. Otherwise $a\to\infty$. We use [the product comparison](Comparison.md), including its lower bound (2) for the **target** in the larger-gap case.

Choose an integer $K\ge10$ so large that $K\epsilon>4r$. If $b\le 2K a$, (1) implies $V/b\to\infty$ and Comparison gives the result. Suppose $2K a<b<a^2$.

## 1. A subdivision preserving small rows

Write $g_i=\lambda_i-\lambda_{i+1}$ through $i=r$ with $\lambda_{r+1}=0$. Choose an index $j$ of maximum $g_j$, so $g_j\ge ab/r^2$ by $\sum i g_i=ab$. Set
\[
         u=j\lceil K a/j\rceil,\qquad k=\lfloor b/u\rfloor,\qquad
             n_1=\cdots=n_{k-1}=u,\quad n_k=b-(k-1)u.
\]
All $n_l$ are in $[K a,(2K+1)a]$ for large $a$ and $k\le a/K$. For $i\ne j$ take
\[
   g_i^{(l)}=j\left\lfloor\frac{n_l g_i}{bj}\right\rfloor\ (l<k),
   \qquad g_i^{(k)}=g_i-\sum_{l<k}g_i^{(l)} .
\]
These nonnegative entries differ from their proportional allocations by at most $j k$. Solve for $g_j^{(l)}$ by requiring $\sum_i i g_i^{(l)}=n_l a$. The result is integral for $l<k$ because all other entries and $n_l$ are divisible by $j$. The last one is integral too since the solutions sum to $g_j$. The errors from proportional allocation at $j$ are $O_r(k)$, so all are nonnegative eventually by $n_l g_j/b\ge K a^2/r^2$.

The partitions $\lambda^{(l)}$ with these successive differences, including the last part, sum rowwise to $\lambda$. Each satisfies
\[
      \left|\lambda_i^{(l)}/n_l-\lambda_i/b\right|\le C_r k/n_l
                         \le C_r/K^2 .
\]
Consequently $1+\lambda_i^{(l)}/n_l\ge (1+\lambda_i/b)/(1+C_r/K^2)$ by nonnegativity. Hence
\[
         V_l=\prod_{i=2}^r(1+\lambda_i^{(l)}/n_l)
                    \ge c_{r,K} V,\qquad V_l/n_l\ge c' a^\epsilon.
\]
This method reserves a large difference for divisibility, so even zero bottom rows cause no difficulty.

## 2. Using one large target space

By [Comparison](Comparison.md) all the block target multiplicities in $\operatorname{Sym}^{n_l}(\operatorname{Sym}^a\mathbb C^r)$ are positive for large $a$. In the first block that multiplicity $T_1$ satisfies
\[
         \log T_1\ \ge\ n_1\log(V_1/n_1)-O(n_1)
                         \ge n_1\big(\epsilon\log a-O(1)\big)
\]
along a further subsequence by (2) there, since $n_1>2a$. Formally, start on any sequence of claimed failures and take the subsequence for the first block. No simultaneous choice of subsequences for a growing number of blocks is required. Positivity for every other block follows from the uniform height-dependent constant of Comparison.

Multiplication by one nonzero highest vector from each other block injects the first highest weight space into the target highest weight space of weight $\lambda$ in degree $b$. This follows by the product rule for raising operators and the integral domain property of the symmetric algebra. Thus $T\ge T_1$. The full source dimension on $r$ variables is at most $\binom{b+r-1}{r-1}^a$, so $\log S\le 2(r-1)a\log a+O_r(a)$ when $S>0$. Since $K\epsilon>4r$, the target lower bound dominates, contradicting failure. This proves the theorem.

The conclusion leaves labels with $\lambda_3/(ab)\to0$ as a possible obstruction in bounded height. In fact for any fixed height bound and any fixed positive $\epsilon$, a sequence of failing instances with $b\to\infty$ would satisfy $V=o(a^{1+\epsilon})$. At bounded ratios $b/a$, Comparison gives the stronger $V=O_r(b)$.

