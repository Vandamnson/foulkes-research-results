# The ordinary comparison at fixed gap with boundedly many exceptional rows

Research draft for independent review, 15 December 2026. Work in characteristic zero. This combines the preceding local drafts with the argument for $c>b$ in this directory.

## 1. Statement

Fix positive $q$ and nonnegative $k$. For $b=a+q$ take $\lambda\vdash ab$ of height at most $a$ and append zeros to obtain $a$ rows. Write
\[
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad
 e_a(\lambda)=a-\max_{c\ge0}\#\{i\le a:\lambda_i=c\}.
\]
**Theorem for review.** There exists $a_0(q,k)$ such that for every $a\ge a_0(q,k)$
\[
                        e_a(\lambda)\le k\quad\Longrightarrow\quad S\le T.
\]
There is no upper bound on the common length beyond what follows from the shape. It may grow, vary in parity, vanish or exceed $b$. The theorem gives no numerical value for $a_0$. A label with more than $a$ parts has $S=0$ by horizontal Pieri.

In particular, for each fixed gap any sequence of ordinary counterexamples with $a\to\infty$ would have $e_a(\lambda)\to\infty$. Otherwise it has a subsequence with bounded exception count. This gives a necessary condition for a sequence of failures and leaves open isolated failures. The theorem also holds uniformly on any **fixed finite** list of gaps by taking the maximum of their thresholds.

## 2. Proof by ranges

Suppose there is a sequence of failures with $q,k$ fixed and $a\to\infty$. Select a length $c$ occurring at least $a-k$ times. Throughout the proof we pass to subsequences, so all bounded integer choices can be fixed and ratios can be taken to converge in the extended nonnegative line.

### Common length at most $b$

Use [Growing exceptions, Theorem](../growing-exceptions/Theorem.md). The reduction there separates [even lengths](../critical-count/Comparison.md), [lengths of linear order](../unequal-rows/README.md), [two positive fractions of area](../two-fractions/Theorem.md) and the [large product estimate](../small-base-rate/Comparison.md). At $c=0$ this uses [Peng, Theorem 1.1](https://hexagonmath.org/pdf/2612.01518v1#page=1), since the height is bounded by $k$. The local calculation with growing exceptions treats the remaining odd, sublinear lengths. The [finite cap criterion](../odd-cap/Cap.md) either proves the comparison directly or supplies an excess over the minimum cost of a set of distinct lattice points. The latter controls the [multiplicity estimate](../growing-exceptions/Extraction.md). All arguments here concern ordinary coefficients.

### Common length above $b$

Write $j=c-b$, $d=c-a=j+q$, $\alpha$ for the partition of positive excesses over $c$, and $\beta$ for the partition of positive deficits from $c$ in decreasing order. Put $M=|\alpha|$. Then $|\beta|=ja+M$ and $\beta_1\le c$. If $l=\ell(\beta)$ then $j(a-l)\le l(a+q)$, so $j$ is bounded. By [Growth](Growth.md), at odd $c$ the source vanishes eventually, and at even $c$ with $M\to\infty$ we have $T>0$ and $S/T\to0$ eventually and in the limit respectively.

It remains to take $c$ even and $M$ bounded. Take the entries of $\beta$ either fixed or diverging, and let $h$ be $q$ plus the number of diverging entries. Then $h\ge q+j=d$ by the area equation and $\beta_i\le a+d$. In the reversed mixed formula this is the number of growing positive weights on the target. For $d\ge3$, $h\ge4$ apply [Seed](Seed.md) with [Balanced](Balanced.md). At $d=2$ or $d=h=3$ apply [Product](Product.md). These exhaust $h\ge d\ge2$ and contradict failure in each case.

## 3. Examples delineating the assumptions

* In [the simplex family](../exterior-boundary/Simplex.md), $a=\binom{m+d}d$ and the repeated length is one. For secondary excess $s/a\to\delta>0$, the predicted leading ratio is $T/S\sim (6\delta m/\pi^2)^{dq/2}/q!$. Here $d$ denotes the number of large secondary rows, local to that family. The exact endpoint $s=0$ has equality.
* For an example above $b$, take $c$ even, $a=c-3$, $b=c-2$, and $\lambda=(c^{a-2},4,2)$. Then $j=2$, $\alpha$ is empty, and the short rows have total $6=jd$. The low-dimensional proof uses a binary product on the source and a ternary cubic on the target. The finite target space has dimension three. At $c=6$ the actual target multiplicity is only one. The [finite computation](checks.txt) reaches three at $c=12$ and six at $c=24$. The proof asserts eventual realization of the space and gives no cutoff from these measurements.
* A staircase with a growing number of distinct row lengths has unbounded $e_a$ if no single length has bounded complement. The statement does not control all such labels. The unrestricted ordinary conjecture and any uniform extension to growing gaps remain separate problems.
