# Complementary pairs in ordinary Foulkes multiplicities

[Paper](output/pdf/Balance.pdf) · [Text](Balance.md) · [Internal review](REVIEW.md)

Research draft of 22 December 2026 in characteristic zero. This argument and its earlier inputs await independent review. The unrestricted conjecture remains open.

For $\lambda=(ab-B-p,B,\nu)$ with $p=|\nu|$, let $h_i=\nu'_i$, $M=\sqrt B$, $H=\max\{M,a/\log a\}$ and assume $\ell(\lambda)\le a$. Fix an integer $d\ge0$ and $A>0$. The [proposed Theorem 1](Balance.md#1-from-odd-to-even-rectangles) gives implicit $C,a_0$ such that for $b\ge a\ge a_0$ under
$$
          \sum_{i\le c}(b-2-h_i)+\sum_{i>c+d}h_i\le AH,\qquad
                                  \lambda_3\le H/C
$$
a failure of the ordinary comparison would require
$$
                 \sum_{i\le l}(a-2-h_i)+\sum_{i>l}h_i\le CH
     \qquad\text{for a positive even }l\in[c,c+d].
$$
Thus one column of height in $[2CH,a-2CH]$ suffices under the displayed hypotheses. Theorem 2 gives strictness and a first gain formula in its asymptotic range.

The [previous argument](../odd-transition/Transition.md#12-two-intermediate-columns-on-one-side-of-the-transition) required three intermediate columns to cross the full transition. One intermediate column by itself forces vanishing in the limiting classification. With exactly two, grouping [all four subsets](Balance.md#4-the-derivative-for-two-intermediate-positions) makes the derivative at zero independent of the output shape. At balance a [variance estimate](Balance.md#3-a-variance-bound-on-a-union-of-alphabets) gives sufficient mass on the [needed labels](Balance.md#7-attaining-the-bound-on-enough-labels) in the earlier [two-boundary calculation](../two-boundaries/Boundaries.md).

## Reproduction

Run with Python 3.10 or later and assertions enabled from this directory.

~~~sh
python3 -B reproduce.py
~~~

This verifies the hashes and compares each check with its recorded output.

* [Covariance](covariance.py) tests individual counts on finite chains and one-letter masses on a geometric alphabet. See the [record](covariance.txt).
* [Four copies](four.py) tests the identity with a formal variable recording the difference between complementary subset counts. See the [record](four.txt).
* [Weights](weights.py) tests passage to two-row constituents and exact fixed counts. See the [record](weights.txt).
* [Profiles](profiles.py) computes the same ordinary multiplicities at two different widths. See the [record](profiles.txt).

The standard library checks also use the earlier [strip routines](../paired-alphabets/strips.py), [paired alphabet routines](../paired-alphabets/paired.py), [projection routines](../two-boundaries/pairs.py) and [character recurrence](../deficit-strips/levels.py). The optional [builder](reading_copy.py) uses the [shared header](../sparse-increments/reading_copy.py), ReportLab and pdfLaTeX.
