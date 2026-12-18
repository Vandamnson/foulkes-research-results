# A third-row criterion with arbitrarily many lower rows

Local research draft, 15 December 2026. Independent mathematical review is outstanding. Write $S=[s_\lambda]h_a[h_b]$ and $T=[s_\lambda]h_b[h_a]$ in characteristic zero, for $1\le a<b$ and $\lambda\vdash ab$. Missing parts are zero.

**Theorem.** Fix $R\ge3$, $\delta,C>0$. There are $M,b_0$ depending on these parameters such that for all $b\ge b_0$,
\[
       \lambda_1\ge\delta ab,\qquad
       \lambda_3\ge M b\sqrt a,\qquad
       \sum_{i>R}\lambda_i^2\le C a^3
                    \quad\Longrightarrow\quad T\ge S .             \tag{1}
\]
For fixed $K>1$, $0<\theta<1$, at $b\le K a$ and height at most $a$ the thresholds may be chosen depending also on $K,\theta$ so that
\[
           T\ge\left(\frac{\lambda_2\lambda_3}{a b^2}\right)^{\theta(b-a)}
                                                               S>0. \tag{2}
\]
No numerical $M$ or $b_0$ is claimed. In particular the lower rows up to any fixed $R$ may be unrestricted and the number below $R$ may grow to the height limit.

For instance at $b=a+1$ let rows two and three have length $\lfloor a^{3/2}\log a\rfloor$, row four length $\lfloor a^{3/2}\rfloor$ and the remaining $a-4$ rows length $\lfloor a/2\rfloor$. Put all leftover area in the first row. These labels satisfy (1) eventually with $R=3$, $\delta=1/4$, $C=2$. For $k=3$ the product in the [previous criterion](../tilted-weights/Comparison.md) is only of order $a\log^2 a$. The proof here removes that product hypothesis.

## 1. Bounded ratios

The source vanishes at height greater than $a$. Otherwise consider sequences with $b\to\infty$ on which the first and last hypotheses of (1) hold and $\lambda_3/(b\sqrt a)\to\infty$. It suffices to obtain eventual success on a further subsequence of every sequence of proposed failures, as in [Comparison](Comparison.md), Section 1. We have $a\to\infty$.

For $b/a$ bounded choose a subsequence with all first $R$ proportions, their pairwise ratios and their ratios to $a^{3/2}$ converging in the extended sense. Let $h$ count the positive limiting proportions and let $r$ count the diverging ratios to $a^{3/2}$. Then $r\ge3$ and the tail $\beta$ following row $r$ satisfies $\sum\beta_i^2=O(a^3)$. At $n=a,b$ put $d=ab/n$ and $\alpha=(\lambda_1,\ldots,\lambda_r)$. Let $U=\lambda_2\lambda_3/(a b^2)\to\infty$ and $q=b-a$.

If $h\ge3$, [the third-row proof](../intermediate-rows/Comparison.md) gives positive coefficients with $\log(T/S)\ge q\log a-O(q)$ on a further subsequence, sufficient since $U\le a$. If $h<3$ then with [the separated scales](../intermediate-rows/Contour.md),
\[
         D_n=|\alpha|/n\asymp n,\quad P_n=o(\sqrt n),\qquad
         B_n\asymp\prod_{i=2}^{r}(\lambda_i/n)\gg a U .
\]
The product inequality follows because every factor after the third tends to infinity, if there are any. Here $\gg$ denotes a lower bound by a fixed positive multiple. Thus [All weights](All-weights.md) gives [Extraction, (1)](Extraction.md) at both endpoints, with the full class sums in the minima.

We check the two changes to [the rank comparison](Comparison.md), Section 2. First, the estimate on $|k-\mu_n|/n$ as the rank changes need only be made when at least one cutoff in Minima (3) is nonzero. This implies $k=O(a)$ even under the new tail hypothesis. If both vanish the cycle weights agree. Second, in the bound for the degree difference of $h_t(X^l)$ the omitted-letter rule is now $h_t(X_2^l,\ldots,X_r^l)$. For $h=2$ it has one first-block letter and summing all intermediate letters geometrically still gives $C^l B_a/a$. For $h=1$ take out half the exponential decay $e^{-c a/A}$ using the largest intermediate scale $A$, fix that exponent by the total, and sum all other letters geometrically to get $C^l e^{-c a/A} B_a/A\le C'^l B_a/a$. Thus the degree difference and the change of central logarithms are bounded as there. The remaining proof of Section 2 holds for any fixed $r$, with rank $n-r$. In particular
\[
              \log(T/S)\ge q\log(B_b/b)-O(q)
                                  \ge q\log U-O(q),
\]
which proves (2) along the subsequence.

## 2. Block estimates

Consider labels $\gamma$ of area $na$, with $K_1a\le n\le K_2a$, fixed $1<K_1<K_2$, height at most $a$ and the sequence hypotheses of Section 1 with $b=n$. Every such sequence has eventually positive target multiplicity by Section 1. Two quantitative versions will be used.

* If the tail $\nu$ below row three satisfies $\sum\nu_i^2=O(a^3)$, then [Comparison, (5)](Comparison.md) applies with $\nu$. Its proof uses the estimate of All weights in place of Extraction with linear lower rows. The dimension and the same $O(n^2/B_n)$ bound for the log weights are unchanged.
* If also $\gamma_4/(n\sqrt a)\to\infty$ and $R\ge4$, take $\nu$ below row $R$. Then
\[
             [s_\gamma]h_n[h_a]\ge s_\nu(1^a)\exp(n\log a/3).      \tag{3}
\]
Indeed the sequence satisfies the [product block estimate](../tilted-weights/Comparison.md), Section 2 with $k=4$, since the three factors $\gamma_i/n$, $2\le i\le4$, each exceed $\sqrt a$ eventually. Equivalently, in Section 1 above $B_n\gg a^{3/2}$ for $h<3$ and $s_\beta(1^{n-r})\ge s_\nu(1^a)$ by successive interlacing and rank increase.

Each estimate applies to any array with uniform bounds and uniformly diverging ratios by selecting a failing block if one exists.

## 3. Large ratios

At $b\ge a^2$ use [quadratic stabilization](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex). Along a sequence with $b/a\to\infty$, $b<a^2$, pass to a further subsequence with $\lambda_4/a^{3/2}$ bounded or tending to infinity.

If bounded, the entire tail $\beta$ below row three has square sum $O(a^3)$ since at most $R-3$ additional rows enter. Apply [Comparison](Comparison.md), Sections 3–4, splitting after row three. The sharper source bound there is independent of the lower sizes. The reserve satisfies $E_0=|\beta|+3\beta_1=O(a^2)$ by Cauchy–Schwarz and the height bound, and $\beta_1=O(a^{3/2})=o(\lambda_3)$. Thus choose $K_0$ with the corresponding increased constant for $E_0$. All gap estimates hold, and the first block estimate of Section 2 above applies, proving the comparison.

If $\lambda_4/a^{3/2}\to\infty$, necessarily $R\ge4$. Use the same gap construction with $R$ upper rows instead of three, reserving $\nu$ below $R$ and $v=\nu_1$ in all $R$ upper rows. Thus $E_0=|\nu|+Rv\le C' a^2$ and $v=O(a^{3/2})$. Set $g_i=\lambda_i-\lambda_{i+1}$ for $i<R$ and $g_R=\lambda_R-v$. For the largest difference $g_j\ge\delta ab/(2R)$ eventually, take $u=j\lceil K_0a/j\rceil$, $t=\lfloor b/u\rfloor$, sizes $n_l=u$ for $l<t$ and $n_t=b-(t-1)u$. Use exactly the reserves and rounding in Section 4 of Comparison with $1\le i\le R$. In particular $e_i=\min(\lfloor g_i/2\rfloor,a^2)$ for $i\ne j$. The proof of integrality holds with the area sum through $R$. Choose
\[
           \delta K_0/(4R)>C'+R(R+1)/2+2,\qquad
                              K_0/3>2(R-1).
\]
The cost $\sum_{i\ne j}i e_i$ is at most $R(R+1)a^2/2$, the last rounding cost $O_R(t)=O_R(a)$, and $n_t g_j/(2b)\ge\delta K_0a^2/(4R)$. Thus the balancing difference in each block retains at least half the proportional share and in the last block is at least $a^2$.

The block labels $\gamma^{(l)}$ therefore satisfy $\gamma_i^{(l)}\ge n_l\lambda_i/(3b)$ for $i\le3$ by the same sum-of-gaps argument, since $v=o(\lambda_3)$. Their tails below $R$ are unchanged or empty. The last fourth row satisfies $\gamma_4^{(t)}\ge\min(\lambda_4,a^2)/3$ by the reserved differences, as in (7) of Comparison with at most $R$ units lost to floors. Consequently $\gamma_4^{(t)}/(n_t\sqrt a)\to\infty$ even when $\lambda_4/(b\sqrt a)$ stays small.

Use positivity in all earlier blocks and (3) in the last. By multiplication of highest vectors and the [source bound](../virtual-tails/Comparison.md) at depth $R$,
\[
          T\ge s_\nu(1^a)e^{n_t\log a/3},\qquad
          S\le s_\nu(1^a)\binom{b+R-1}{R-1}^a .
\]
The former dominates by the choice of $K_0$ and $b<a^2$. This proves (1).

The condition on the third row still has a threshold. When $\lambda_2,\lambda_3$ are both comparable to $b\sqrt a$ with arbitrary constants, it is possible that $B_n/n$ stays bounded and $P_n/\sqrt n$ does not tend to zero. The estimates used here cannot be invoked in that generality.
