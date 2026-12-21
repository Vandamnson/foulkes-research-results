# A linear area bound for ordinary Foulkes multiplicities

[Reading copy](output/pdf/Area.pdf) · [Proof](Area.md) · [Review record](REVIEW.md) · [Finite test](Area.md#9-a-finite-interval) · [Explicit bound](Area.md#10-an-explicit-bound-without-computation)

Research draft of 21 December 2026 developed with OpenAI Codex. Byline left blank for review. The proof and its earlier inputs await independent mathematical review. No priority claim or formal verification is intended.

## Proposed result

Take $b\ge a$ and $\lambda=(ab-B-p,B,\nu)$ with $p=|\nu|$. The [first theorem](Area.md#1-results) proposes absolute $\epsilon>0$ and $a_0$ such that
$$
       b\ge a\ge a_0,\qquad p\le\epsilon a
       \quad\Longrightarrow\quad
            [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].
$$

The bound counts **all boxes below the first two rows**. It allows arbitrary tail shapes and every gap, including one. For $a<b\le a^2$ the draft also proposes a rule for exactly which second rows give strict inequality. There is no numerical value of $\epsilon$ or $a_0$ here.

In the range $B=o(a^2)$, Theorem 2 gives the explicit fraction $p\le a/64$ eventually. It permits every $b>a$ and gives a [relative formula for the difference](Area.md#8-the-formula-and-the-strict-rows). For example, with $a=64t$, $b=a+1$, $4\mid t$ and $\nu=(4^{t/4})$, the first positive row is $B=a+1-t/2$ with difference one. For this first value alone the finite formula (27) suffices.

Together with the [fixed relative gap draft](../relative-gap/README.md), the new argument would restrict any sequence of failures with $a\to\infty$ to $b-a=o(a)$ and $p\gtrsim a$. The general ordinary conjecture remains open in this work.

## Finite results

* [Section 9](Area.md#9-a-finite-interval) gives an integer test using ordinary partition counts. For instance, at $a=4096$ it proves the comparison through $B=21615$ for every $b>a$ and every $p\le512$. The shape-dependent endpoint is $B_0+17774$ for noncolumn tails. The last column of the [table in the paper](Area.md#9-a-finite-interval) is the common endpoint.
* [Theorem 3](Area.md#10-an-explicit-bound-without-computation) applies with $p\le a/4$ and $A_0=a-3p-1\ge256$. For every positive gap it gives the strictness rule for noncolumn tails through $B_0+\lfloor A_0^2/(25\log^2 A_0)\rfloor$, with a stronger implicit bound in (29). The calculation of $B_0$ in (2) is finite. One may replace it by $a+1-\lfloor p/2\rfloor$ for a common comparison endpoint. Empty and column tails give equality.
* Both results use the earlier [signed expansion and absolute estimate](../binary-asymptotics/Partition-shift.md). They are independent of the new asymptotic analysis.

## Relation to earlier results

The [earlier uniform area bound](../binary-asymptotics/Partition-shift.md) had $a/\log a$ in place of $a$. The [connected expansion](../binary-asymptotics/Connected.md) handles large second rows in the proof of Theorem 1. The [two-column draft](../two-column-tails/README.md) permits much taller tails when $\nu_1\le2$. The [batch calculation](../batch-symmetry/README.md) allows larger area under additional height, width and second-row hypotheses. The bound through [three times the smaller degree](../triple-degree/Comparison.md) counts boxes below the **first** row.

The main new step here is to fix the column coefficient throughout an interpolation of the two characters. The two equations in [Section 3](Area.md#3-removing-the-exterior-factors) then remove exterior factors by shifting the generator count. [Sections 4–5](Area.md#4-the-terms-used-for-comparison) assign all corrections to positive terms with one distinguished factor. Schur branching accounts for the different ways of adding levels in a single identity. [Section 7](Area.md#7-large-remaining-indices) takes a different coefficient integral for each list.

## Reproduction

From this directory in the repository run the following with Python 3.10 or newer and assertions enabled. The checks use only the standard library and the adjacent directories in this repository.

~~~sh
python3 -B reproduce.py
~~~

The script verifies the manifest and compares outputs byte for byte. To build the reading copy use [reading_copy.py](reading_copy.py) with ReportLab, pdfLaTeX and the adjacent [header](../sparse-increments/reading_copy.py). The earlier binary tests can be run with [their reproduction script](../binary-asymptotics/reproduce.py).

| Record | Check |
|---|---|
| [Interpolation](interpolation.txt) | Power-sum calculation with independent $U,V,x$, truncated by total parameter degree, at three values of $q$ modulo $1000000007$. Checks the derivative, column projection, division and recursions through transverse degree eight in the largest run. |
| [Levels](levels.txt) | 4,656 exact rational comparisons of adding levels by Pieri and the hook product. Includes an interior interpolation point. |
| [Support](support.txt) | Computes (2) by symmetric-group characters. Checks the predicted strict rows against ordinary monomial Weyl extraction on 111,458 legal partitions in 250 profiles, including 6,179 zeros. Checks 8,722 coefficients of (27). |
| [Finite certificates](finite.txt) | Compares the rational recurrence in (28) with direct binomial convolution on 12,231 coefficients. Records the first index where the scalar test stops giving strict domination for 21 choices of $a,P$. |
| [Saddle calculation](saddle.txt) | Nine evaluations on individual lists. Exact dyadic coefficient arithmetic is compared with a floating point approximation. These modest indices are below the asymptotic split in the proof. |

The finite tests cannot certify the estimates for unbounded parameters. See the [review record](REVIEW.md) for remaining review priorities.
