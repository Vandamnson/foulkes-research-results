# Determinants and repeated factors in the ordinary Foulkes comparison

[Matchings, PDF](output/pdf/Matchings.pdf) · [Proof](Matchings.md) · [Two extractions, PDF](output/pdf/Recovery.pdf) · [Proof](Recovery.md) · [Review](REVIEW.md)

Research drafts of 20 December 2026, developed with OpenAI Codex. Both bylines are blank for review. The results await independent review and formal verification. The unrestricted characteristic-zero conjecture remains open in this project.

## Main result proposed here

For $b=a+g$ with $1\le g\le a/2$, take a partition $\lambda$ of $ab$ with **exactly $a$ rows**. Put $p=ab-\lambda_1$ and $p_k=\lambda_2+\cdots+\lambda_{k+1}$. Write

$$
     P_1=a-2g+2,\qquad
     P_k=k(a+2g+1)-(3g-1)\binom{k+1}2+g-2\quad(k\ge2).
$$

[Theorem 1 of Matchings](Matchings.md#1-the-comparison) gives the full comparison

$$
            [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]
$$

if $p_k<P_k$ or $p<P_k+2a-1-2k$ for any $1\le k\le a-1$.

* **Adjacent degrees.** At $b=a+1$ the tests simplify to $p_k<k(a+2-k)-1$ or $p<\lfloor a^2/4\rfloor+2a-2$. At $(12,13)$ the shape $(108,24,15,1^9)$ has $p=48<58$. The [character calculation](family.txt) gives ordinary multiplicities $1627$ and $5782$. For $\lambda_a\ge2$ at adjacent degrees there is also a [separate, stronger proposed comparison](../../ordinary-1015/bottom-comparison.txt) without either numerical restriction. Neither new proof uses it.
* **Growing gaps.** The [third row sum](Matchings.md#6-a-growing-gap-with-a-large-tail) suffices on explicit families with $g\to\infty$ and source multiplicity at least $n+1$ with $n\to\infty$. One family has $p/(ab)\to1$. Another has $g/a\to1/48$ and $p/a^2\to1/2$.
* **Any height.** [Section 5 of Two extractions](Recovery.md#5-repeated-extraction-at-arbitrary-gaps) bounds a canonical kernel multiplicity by a sum over single horizontal strips, subject to a row inequality. Comparing the two ordinary multiplicities by this estimate alone would also need a lower bound in the reverse direction.

## How the papers fit together

The [single-receiver paper](Recovery.md) proves the bound on ordered exponents under repeated extraction, including the refinement by the smallest exponent. It also supplies a separate proof for adjacent degrees and constructs the independent highest vectors used in both papers.

The [matching paper](Matchings.md) adds one receiving slot per degree of the gap. After removal of a determinant, the correction matches distinct donors to distinct receivers. It lies perpendicular to every relation among the minors. [Proposition 3](Matchings.md#3-matching-distinct-slots) separates two kernel equations, and [Proposition 4](Matchings.md#4-bringing-all-receivers-to-one-point) turns them into the extraction of a common factor of order $3g-1$. [Section 7](Matchings.md#7-the-two-averages-before-removing-a-determinant) identifies the two maps before removing a determinant. It also gives a counterexample to one proposed proof step at shorter heights.

## Reproduction

From this directory use Python 3.10 or later with assertions enabled and a shell with pipefail. All seven calculations use the standard library. The [review](REVIEW.md) describes which checks are over the rationals and which use a prime.

~~~sh
set -e
set -o pipefail
shasum -a 256 -c SHA256SUMS
for name in operators profiles minors family matchings relations height
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

To rebuild both PDFs, retain the [shared header](../sparse-increments/reading_copy.py) in the repository layout and run `python3 -B reading_copy.py` with TeX Live and ReportLab installed. Other TeX installations can yield different PDF checksums.
