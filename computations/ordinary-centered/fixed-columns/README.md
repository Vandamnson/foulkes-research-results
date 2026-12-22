# Any fixed number of columns below two rows in ordinary Foulkes multiplicities

[19-page paper](output/pdf/Fixed.pdf) · [Proof in text](Fixed.md) · [Review and limitations](REVIEW.md)

Research draft of 21 December 2026 in characteristic zero. These proposed results and the earlier inputs await independent mathematical review. The unrestricted comparison remains open. No formal verification is claimed.

## What the results say

For $b\ge a$ and a partition $\lambda=(ab-B-p,B,\nu)$ of $ab$, put $p=|\nu|$, $S=[s_\lambda]h_a[h_b]$ and $T=[s_\lambda]h_b[h_a]$.

* [Theorem 1](Fixed.md#1-results) proposes $S\le T$ for **every fixed bound on $\lambda_3$**, for all sufficiently large $a$ and all $b\ge a$. The starting value may depend on the bound and is unknown. This means that on any sequence of failures with $a\to\infty$, the third row must grow without bound. [Theorem 2](Fixed.md#1-results) gives the threshold for strict inequality under (4).
* [Theorem 6](Fixed.md#11-an-estimate-independent-of-the-width-near-rectangles) allows the width to grow. Pad by zeros through row $b$ and form $D_b=\sum_{i=3}^b|\lambda_i-c|$ for a positive integer $c$. The proposed comparison holds for all sufficiently large $a$ if $D_b\le\epsilon_1 a/\log a$ for some absolute $\epsilon_1>0$. For $B\to\infty$, $B=o(a^2)$ the direct estimate allows $D_b\le\epsilon\sqrt B$ and gives a lower bound on $T/S$ at even widths. [Theorem 7](Fixed.md#12-a-relative-formula-with-growing-width) gives an asymptotic equivalent when $D_b=o(B^{1/4})$ at even widths.
* [Theorem 8](Fixed.md#13-an-exact-first-coefficient-at-odd-widths) gives a finite formula for the first positive coefficient on each side when $b=a+1$ and the rows below the first two have lengths $d,d-1$ for odd $d$, under its explicit inequalities. At $a=25$ with nine rows of length seven and fourteen of length six, the first strict inequality occurs at $B=32$ with gain two.

## How the arguments work

The [three-column argument](../triple-boundary/Triples.md) used the fact that three-letter sites are exterior. Four-letter sites can be repeated at scalar level zero. [Sections 5–6](Fixed.md#5-choosing-coordinates-in-the-interior) keep every subset and choose the columns to measure by missing boxes. Rounding the maximizing counts and removing whole levels of subsets produces a large Schur coefficient. [Sections 7–9](Fixed.md#7-a-finite-inverse-in-either-parity) estimate the correction for the binary crossing factors, including its change when a single site moves.

The [rectangle estimate](Fixed.md#11-an-estimate-independent-of-the-width-near-rectangles) uses ordinary alphabets and sums the costs of every removal path using standard tableaux. The [finite calculation](Fixed.md#13-an-exact-first-coefficient-at-odd-widths) minimizes an integer cost and explains why extrapolating the fixed-width threshold to small degrees can fail.

## Reproduction

In this directory in the repository, use Python 3.10 or later with assertions enabled.

~~~sh
python3 -B reproduce.py
~~~

The command checks the [manifest](SHA256SUMS) and compares all six fresh outputs with the records byte for byte. The checks use the standard library and the earlier [character routines](../sum-bound/characters.py). The ratio predictions use floating point. All sampled multiplicities are calculated over the integers.

| Check | Record |
|---|---|
| [Subset, ordinary and direct characters](characters_fixed.py) | [Counts](characters_fixed.txt) |
| [Parity and rounding](rounding.py) | [Repairs and ties](rounding.txt) |
| [Alternants, shifts and finite inverse](inverse.py) | [Residuals](inverse.txt) |
| [Removal estimates and minimization](paths.py) | [Bounds and ties](paths.txt) |
| [Odd-width thresholds](thresholds.py) | [First coefficients](thresholds.txt) |
| [Ratio with two leading rows](ratios.py) | [Exact and predicted ratios](ratios.txt) |

The optional [paper builder](reading_copy.py) uses pdfLaTeX, ReportLab and the [shared header](../sparse-increments/reading_copy.py).
