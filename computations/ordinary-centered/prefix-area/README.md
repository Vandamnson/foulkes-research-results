# Prefix sums in ordinary Foulkes multiplicities

[Paper](output/pdf/Prefix.pdf) · [Proof in text](Prefix.md) · [Internal review](REVIEW.md) · [Finite checks](finite.txt)

Research draft of 21 December 2026 in characteristic zero. The argument and the earlier work it uses await independent mathematical review. There is no formal verification. The full conjecture remains open.

Write $\lambda=(ab-B-p,B,\nu)$, $p=|\nu|$, $P_j=\sum_{i\le j}\nu_i$, $w=\nu_1$ and $c_\lambda=[s_\lambda](h_b[h_a]-h_a[h_b])$.

## Two comparisons

* [Theorem 1](Prefix.md#1-main-result) proposes $c_\lambda\ge0$ for fixed $0<\epsilon\le1$, all sufficiently large $a$ and all $b\ge a$ if
$$
                       p+P_{34\lceil4B/(\epsilon a)\rceil}\le(2-\epsilon)a.
$$
There is no height condition and no numerical onset. The more precise Theorem 2 includes a [relative formula and support criterion](Prefix.md#7-formula-and-strictness). One [family](Prefix.md#10-a-tall-example-and-what-remains) has height asymptotic to $a/2$, growing width, $p/a\to 2$ and positive source. This complements the [previous height condition](../generator-count/Count.md#1-crossing-one-box-per-factor).

* [Theorem 3](Prefix.md#8-an-exact-finite-interval) is a finite coefficient formula. For $b>a$ and $w\ge2$, put $T=2a-p-w+3$. A nonnegative sum $F(B)$ gives the exact answer for $B<T$. At $B=T$ with $w\ge3$, subtract one if all tail rows after the first are even. At $B=T+1$ with $w\ge4$, formula (26) accounts for the additional terms, including a contribution when $B=w=\nu_2$. The [proof](Prefix.md#9-the-first-two-corrections) gives nonnegativity throughout these ranges without any large-parameter hypothesis.

## Reproduction

Use Python 3.10 or later with assertions enabled in this directory of the repository. The four checks use the standard library and the neighboring sources listed in the [review](REVIEW.md#reproduction-scope).

~~~sh
python3 -B reproduce.py
~~~

This checks [file hashes](SHA256SUMS) and rebuilds each of the four output files for byte comparison.

* [Column and prefix checks](prefix.py) enumerate nested diagrams, check the combined depth and energy inequality and test one large set of parameters. See [output](prefix.txt).
* [Orders at the endpoints](orders.py) tests the exponent estimates, including zero factors and negative exponents. See [output](orders.txt).
* [Direct comparisons](finite.py) check ordinary multiplicities below and at $T$. See [output](finite.txt).
* [The next coefficient](neighbor.py) checks $T+1$. See [output](neighbor.txt).

The optional [reading copy builder](reading_copy.py) uses pdfLaTeX, ReportLab and the [earlier header](../sparse-increments/reading_copy.py).

~~~sh
python3 -B reading_copy.py
shasum -a 256 -c SHA256SUMS
~~~
