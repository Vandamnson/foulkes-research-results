# An ordinary comparison with any fixed number of unrestricted leading rows

Research draft for independent review, 15 December 2026. Work in characteristic zero. Put
\[
         S=[s_\lambda] h_a[h_b],\quad T=[s_\lambda] h_b[h_a],
                        \qquad \lambda\vdash ab,\quad b\ge a .
\]
Missing parts are zero. This concerns ordinary Schur multiplicities only.

## 1. Result

**Theorem for review.** For every fixed $r\ge2$ there are $\varepsilon_r>0$ and $a_r$ such that for all $b\ge a\ge a_r$,
\[
        \boxed{\quad
         \sum_{i>r}\lambda_i\le
                    \varepsilon_r\min(a,\sqrt{\max(a,\lambda_2)})
                    \quad\Longrightarrow\quad S\le T .
                       \quad}                                     \tag{1}
\]
In particular a tail of size at most $\varepsilon_r\sqrt a$ suffices for all choices of the first $r$ rows and of the gap. If the second row has size at least $\delta a^2$ for a fixed $\delta>0$, the permitted size is a positive constant times $a$. There is no restriction on the number of parts in the tail. No numerical threshold is obtained.

For instance choose $r=3$, $b=a+1$, $m=\lfloor a^{3/2}\rfloor$ and $p=\lfloor a^{2/3}\rfloor$. Then
\[
             \lambda=(ab-2m-p,m,m,1^p)
\]
is covered eventually, including at equal second and third rows. One can also take $m=a+1$ and $p=\lfloor a^{2/5}\rfloor$ in the same display. These examples have unbounded height.

See [the scale refinement](Scale.md) for a larger bound using the remaining leading parts.

## 2. Reductions

If (1) fails take a sequence of failures with $a\to\infty$ and
\[
            p_r=\sum_{i>r}\lambda_i
                          =o(\min(a,\sqrt{\max(a,\lambda_2)})).
                                                                    \tag{2}
\]
This is possible by taking $\varepsilon_r=1/j$, $a_r=j$. Throughout, take further subsequences with limits of all the stated ratios in the extended nonnegative line. Equality holds for $a=b$ and the source vanishes at height greater than $a$ by Pieri. Assume $a<b$ and height at most $a$. Two finite inputs used for gaps are as follows.

* At $b\ge a^2$ we use [OpenAI, Quadratic stabilization of the canonical Foulkes–Howe map, main theorem](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex#L1292-L1299), whose range starts at $a(a-1)$.
* At $b\ge a+\sum_{i\ge3}\lambda_i$ use [Xuyang Peng, Asymptotic Foulkes' conjecture in every fixed dimension, Lemma 2.1](https://hexagonmath.org/pdf/2612.01518v1#page=3). This finite marker-degree criterion is independent of the dimension. In particular on the remaining sequences with $b/a\to\infty$ we have $\lambda_3\gtrsim b$ because the tail in (2) is $o(a)$ and $r$ is fixed.

We also use the finite Lemma 2.2 of the same preprint through the [strip calculation](../singleton-count/Theorem.md). The fixed-dimension asymptotic theorem alone does not handle the height in (1).

Let $m=\lambda_2$. If $m\le a$, increasing the inner degree past $a$ leaves the coefficient with fixed lower rows unchanged, by the horizontal strip bound for the degree increment. Indeed a strip wider than $m$ is impossible. The first row is legal on the diagonal since the height is at most $a$. Increasing the site count from the diagonal can only increase the coefficient. This is also the first-row argument of [the exact reductions](../singleton-count/Theorem.md). Thus take $m>a$.

For $r=2$, (2) now gives the result by [the binary estimate](../binary-asymptotics/Connected.md), using [the short second-row calculation](../binary-asymptotics/Growing-tails.md) when $m\le 3a/2$. We therefore assume $r\ge3$.

## 3. Second row comparable with or larger than $a^2$

If $b/a$ stays bounded and $\liminf m/a^2>0$, then [the two-large-row theorem](../large-leading-rows/Theorem.md), Theorem A at common length zero, applies since $p_r=o(a)$.

If $b/a\to\infty$ and $m/a^2\to\infty$, apply [Blocks, Sections 1–2](Blocks.md). If $b/a\to\infty$ and $m/a^2$ has a finite positive limit, take the first $l$ rows whose ratios to $a$ stay positive in the limit. Then $3\le l\le r$, the rest have total size $o(a)$ and
\[
              P_a=\prod_{i=2}^l\max(1,\lambda_i/a),\qquad
          P_a/a\ge (m/a^2)(\lambda_3/a)\longrightarrow\infty .
\]
Here $\lambda_3\gtrsim b$. Apply [Blocks, Section 3](Blocks.md).

## 4. Second row below quadratic order

Now $m=o(a^2)$. When $m/a\to1$, use [the short second-row calculation](../binary-asymptotics/Growing-tails.md) if $\lambda_3=o(a)$ since the total below row two is then $o(a)$. Otherwise take $\lambda_3\gtrsim a$ and apply [the calculation at the edge of the degree bound](Edge.md), which uses $p_r=o(\sqrt a)$. This settles the case where an entire row scale might be lost by removing the horizontal strip.

Assume henceforth $\liminf m/a>1$. Define $N$ uniquely by
\[
                   N=\prod_{i=2}^{r}\max(1,\lambda_i/N).
\]
The right hand side is continuous nonincreasing and $N\ge\sqrt m$. If $N/a\to\infty$ then $\prod_{i=2}^{r}\max(1,\lambda_i/a)\ge N\gg a$ with diverging ratio. Take the first $l$ rows with positive limiting ratios to $a$. Here $l\ge3$ since $m/a=o(a)$. Their remaining suffix has size $o(a)$. At bounded $b/a$ apply Theorem B of [the large-product comparison](../large-leading-rows/Theorem.md), since replacing $a$ in the product by $b$ changes it by at most a constant factor. At $b/a\to\infty$ use [Blocks, Section 3](Blocks.md). This branch requires no cap estimate at a singular count.

It remains that $N=O(a)$. Among rows two through $r$ let $d$ count the parts with positive limiting ratios to $N$, allowing infinite ratios. Then $d\ge1$ and the suffix below row $d+1$ has size $o(N)$ by (2). If $d=1$ then $N=\sqrt m$ eventually and we use the binary estimate again. Otherwise put $\mu=(\lambda_2,\ldots,\lambda_{d+1})$ and
\[
                N_*=(\mu_1\cdots\mu_d)^{1/(d+1)}\asymp N .
\]
The comparability follows since replacing the finitely many positive bounded ratios less than one by one costs a bounded factor and all remaining factors are one. We have $\mu_d\gtrsim N_*$, $\liminf\mu_1/a>1$, and
\[
             \frac{\mu_1}{N_*}\lesssim\sqrt m=o(a).
\]
Thus [the dominant-first-row theorem](../singleton-count/Theorem.md) applies with scale $N_*$. Every putative sequence of failures has been excluded, proving (1).

## 5. What the result leaves open

Any sequence of failures with $a\to\infty$ would need, for every fixed $r$, more than $\varepsilon_r\sqrt a$ boxes below row $r$ eventually. The constants are allowed to deteriorate with $r$. The assertion does not control all shapes having a growing number of large parts, or rule out isolated finite failures. It supplies no global Foulkes–Howe map.

