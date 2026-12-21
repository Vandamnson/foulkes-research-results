# The first row in ordinary Foulkes multiplicities

[Twelve-page paper](output/pdf/Minors.pdf) · [Proof in text](Minors.md) · [Internal review](REVIEW.md) · [Finite families](families.txt)

Research draft of 21 December 2026. The results await independent review. The unrestricted comparison remains open.

## The asymptotic consequence

For $b>a$ and $\lambda\vdash ab$, let $S=[s_\lambda]h_a[h_b]$ and $T=[s_\lambda]h_b[h_a]$. Fix any $\delta>0$. [Theorem 1](Minors.md#1-the-first-row) proposes that for sufficiently large $a$,
$$
       \lambda_1\ge\delta a^2,\qquad
         \sum_{i\ge3}\lambda_i\ge a^{9/5}(\log a)^5
                        \quad\Longrightarrow\quad S\le T .
$$
In conjunction with the earlier results, a sequence of failures with $a$ tending to infinity could have only zero and one as accumulation points of $\lambda_1/(ab)$. This allows sequences approaching either endpoint. There is no effective onset in the asymptotic statement. [Section 11](Minors.md#11-consequences-for-possible-failures) specifies all earlier asymptotic inputs.

## The finite result

[Theorem 2](Minors.md#2-a-finite-test-with-several-marks) gives integer conditions for injectivity of the one-letter transfer to each of $g=b-a$ receivers followed by averaging. They can be checked without the asymptotic estimates. Both $g$ and the number of missing rows can grow. The proof does not assume injectivity of the canonical Foulkes–Howe map.

The product of the outside donors restricts to a binary form on a chosen plane. The [repeated evaluations](Minors.md#4-repeated-evaluations) and [derivative minors](Minors.md#5-an-inverse-with-a-binary-denominator) give complementary relations. [Straightening](Minors.md#7-straightening-the-binary-coefficients) combines them into tests at independent points on the plane. The [choice of plane](Minors.md#8-choosing-a-plane-that-detects-the-donors) permits some individual donors to have almost no letters in the original two directions.

In both [sample families](Minors.md#10-growing-gaps-and-growing-numbers-of-missing-rows) the source is positive. The second family has $\lambda_1/a^2\to3/4$ and $\lambda_2/a^2\to0$. Its first example has $(a,b)=(7344,7346)$ and $\lambda=(37100044,3372740,1836^{7340})$. The finite proof gives $3\le S\le T$ here. The exact multiplicities for these large shapes were not computed.

## Reproduction

Use Python 3.10 or newer with assertions enabled. The mathematical checks use only the standard library. The optional reading copy uses pdfLaTeX, ReportLab and the [shared header](../sparse-increments/reading_copy.py).

~~~sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in operators minors exchange extraction families
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
python3 -B reading_copy.py
~~~

* [Operator tests](operators.py) compare the two derivative formulas coefficientwise and test the rank of the resulting system. [Output](operators.txt)
* [Minor tests](minors.py) compute least weights with all permutation signs and tied offsets. [Output](minors.txt)
* [Exchange tests](exchange.py) examine the induction, small averages and binary transfers. [Output](exchange.txt)
* [Extraction tests](extraction.py) cover unequal orders into one receiver, including possible cancellation from unwanted columns. [Output](extraction.txt)
* [Family tests](families.py) verify the finite parameters and limiting exponent margins. [Output](families.txt)

The [review](REVIEW.md) distinguishes exact integer calculations, modular rank tests, and the assertions that depend on the proofs.
