# Two-column tails for ordinary Foulkes multiplicities

[10-page draft](output/pdf/Tails.pdf) · [Proof](Tails.md) · [Explicit interval](Tails.md#1-statements-and-earlier-results) · [Limiting formula](Tails.md#10-the-limiting-variance-at-the-center) · [Review record](REVIEW.md)

Research draft of 21 December 2026 developed with OpenAI Codex. The byline is blank. The proposed proof and its prerequisites await independent mathematical review. There is no formal verification or claim of priority. The unrestricted Foulkes conjecture remains open here.

## What this adds

[Theorem 1](Tails.md#1-statements-and-earlier-results) proposes that one absolute $a_0$ works for the ordinary characteristic-zero inequality
$$
        [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a]
        \qquad (b\ge a\ge a_0,\quad \lambda_3\le2).
$$
This allows any number of ones and twos after the first two rows. The threshold is independent of the gap and both column heights. We have no numerical value for it.

The [earlier all-gap identity](../super-characters/Shifted.md) gives nonnegative **cumulative** sums of differences and an individual comparison for separated top rows. [Adjacent degrees](../super-characters/Adjacent.md) and [full height](../root-contraction/Width-four.md) were already covered. [Dense](../binary-asymptotics/Dense.md) holds the gap and number of missing rows fixed. [Bridge](../binary-asymptotics/Bridge.md) allows varying parameters at bounded ratios when $b-m$ is bounded below by a positive fraction of $a$, where $m$ is the number of rows below the first two. See also [Liu's gap-two preprint](https://hexagonmath.org/pdf/2612.05490v1#page=1) for an explicit result at $b=a+2$.

The [new argument](Tails.md#4-a-single-choice-of-radius) treats the remaining regime $b-m=o(a)$ with a positive fraction of twos. In particular the gap and number of missing rows may both grow. [Corollary 3](Tails.md#10-the-limiting-variance-at-the-center) gives a multiplicity equivalent near equal top rows. The limiting variance includes the variance of the means of the individual summands.

## Which rows are strict

Take $a<b$ and $\lambda=(A,B,2^n,1^{m-n})$ with $1\le n\le m\le a-2$. Put
$$
                      B_0=a-m+\binom{m-n+2}{2}.
$$
[Theorem 2](Tails.md#2-the-first-positive-difference) gives equality for $B<B_0$ and difference one at $B=B_0$ for all these degrees. For $m\ge2$, formula (3) gives an explicit interval $B_0\le B\le B_0+I$ of strict inequality. There is no lower bound on $a$ beyond the shape conditions. The previous non-strict interval extends to $B_0+L$.

For sufficiently large $a$ and $b\le3a$, Theorem 1 predicts strictness at **every** legal $B\ge B_0$ except for two equalities.

* At $b=a+1$ and $m=n=1$, the extra equality is at $B=B_0+1$.
* At $b=a+1$, $m=a-2$, $n=1$ and $a\equiv1\pmod4$, it is at $A=B$.

The following finite examples use [two exact series calculations](rows.txt). The last column records the full interval observed by calculation, including entries beyond the theorem's explicit interval.

| $a$ | $b$ | $m$ | $n$ | Strict by (3) and (4) | Strict by calculation |
|---:|---:|---:|---:|---:|---:|
| 24 | 27 | 19 | 17 | 11–131 | 11–306 |
| 30 | 35 | 25 | 20 | 26–234 | 26–502 |
| 41 | 42 | 39 | 1 | 782–840 | 782–840 |
| 64 | 72 | 55 | 46 | 64–894 | 64–2253 |
| 100 | 103 | 86 | 83 | 24–1394 | 24–5065 |

At $(41,42)$ the last legal second row is 841, with equality there. At $(100,103)$ the calculation uses 83 twos and three ones. The values at $B=23,24$ are zero and one.

## Reproduction

Run in this directory in the repository with Python 3.10 or newer and assertions enabled. The scripts use the standard library and neighboring files.

~~~sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for s in small ratios moments center rows
do
    python3 -B "$s.py" | diff -u "$s.txt" -
done
~~~

* [Small comparisons](small.py) check [210,252 legal pairs of top rows](small.txt) at $3\le a\le14$, $1\le b-a\le7$. A transverse involution calculation checks 19,648 pairs independently, with an additional cycle calculation on 4,017.
* [Ratios](ratios.py) compare [all three neighboring ratios](ratios.txt) with the original rectangle products at rational radii. The decrease of the first ratio is tested separately.
* [Moments](moments.py) check the [reflection sign at 10,612 weights](moments.txt) and compare the tilted mass, mean and variance from the rational summands with the moments from the unreflected polynomial.
* [Central variance](center.py) uses exact dimensions for two growing families through $a=576$. The [displayed ratios](center.txt) are truncated to seven decimal places.
* [Larger examples](rows.py) expand both (5) and (10)–(11) for every legal second row in the table. This is the slowest check.

To repeat earlier tests used in review, run the following and the [eight checks of the first column criterion](../column-fraction/README.md#reproduction).

~~~sh
set -eo pipefail
for f in binary-asymptotics growing-odd binary-holes finite-edge
do
    python3 -B "../$f/reproduce.py"
done
python3 -B ../super-characters/shifted.py | diff -u ../super-characters/shifted.txt -
~~~

To rebuild the reading copy, run the following with pdfLaTeX, ReportLab and the [shared header](../sparse-increments/reading_copy.py) available. Other TeX installations may produce different bytes.

~~~sh
python3 -B reading_copy.py
~~~
