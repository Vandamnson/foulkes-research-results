# Counting occupied factors in ordinary Foulkes multiplicities

[Eleven-page paper](output/pdf/Count.pdf) · [Proof in text](Count.md) · [Review record](REVIEW.md) · [Comparison sample](crossing.txt)

Research draft of 21 December 2026. The results await independent review. There is no formal verification or numerical onset. The unrestricted conjecture remains open.

## Proposed comparison

Fix any $\epsilon>0$. Write $\lambda=(ab-B-p,B,\nu)$, $p=|\nu|$ and $h=\ell(\nu)$. The [first theorem](Count.md#1-crossing-one-box-per-factor) proposes that for all sufficiently large $a$ and all $b\ge a$,
$$
           p\le(2-\epsilon)a,\quad h\le a/(\log a)^3
             \quad\Longrightarrow\quad
                  [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].
$$
The [previous comparison](../nearly-linear/Margin.md#1-a-bound-approaching-the-smaller-degree) covers $p\le(1-\epsilon)a$ without a height restriction. The new result allows $p$ to cross $a$ when $h$ satisfies the displayed condition. An [example](Count.md#8-examples-and-limitations) has $p/a\to3/2$, height growing as $a/(\log a)^3$ and positive source.

A separate [strict comparison](Count.md#1-crossing-one-box-per-factor) uses $L=a/\sqrt B\to\infty$, $L\le(\log a)^2$ and $h\le\sqrt B/\log L$. It applies to $a/2\le p\le(2-\epsilon)a$ at positive gaps. The [relative formula](Count.md#7-relative-comparison) uses a cutoff on the number of occupied factors and exterior letters. The proof retains the [correction at the cutoff](Count.md#4-tagging-the-occupied-factors). The [counting lemma](Count.md#3-a-counting-lemma) compares discarded terms with positive contributions on fewer factors.

## Reproduction

Use Python 3.10 or later with assertions enabled in this directory in the repository. The four calculations use the standard library and neighboring files.

~~~sh
python3 -B reproduce.py
~~~

The script verifies the [hash record](SHA256SUMS), runs all four calculations and compares the outputs.

* [Endpoint calculation](endpoint.py) compares direct weights and the rectangle formula at rational values of the scalar variable. See [results](endpoint.txt).
* [Tagged recursion](tags.py) checks the derivative, the projected recursions and the boundary discrepancy as truncated polynomials over a prime field. See [results](tags.txt).
* [Pair choices](pairs.py) checks exact subset counts, distinct pairs, dominance and scalar room. See [results](pairs.txt).
* [Ordinary comparisons](crossing.py) uses exact monomial extraction, including the case with no pure binary factor left. See [results](crossing.txt) and [scope](REVIEW.md#what-the-calculations-check).

The optional [PDF builder](reading_copy.py) uses pdfLaTeX, ReportLab and the [shared header](../sparse-increments/reading_copy.py).

~~~sh
python3 -B reading_copy.py
shasum -a 256 -c SHA256SUMS
~~~
