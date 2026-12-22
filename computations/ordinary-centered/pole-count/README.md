# The pole at one in ordinary Foulkes multiplicities

[Paper](output/pdf/Pole.pdf) · [Proof in text](Pole.md) · [Review and limits](REVIEW.md)

Research draft of 21 December 2026. The manuscript and the earlier results it uses await independent mathematical review. There is no numerical onset or formal verification. The unrestricted conjecture remains open.

## Proposed comparison

For a partition $\lambda=(ab-B-p,B,\nu)$, put $p=|\nu|$. In characteristic zero [Theorem 1](Pole.md#1-an-area-bound-at-every-height) proposes that for all sufficiently large $a$ and all $b\ge a$,
$$
       p\le a+\frac{a}{10^8(\log a)^{2/3}}
           \quad\Longrightarrow\quad
       [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a].
$$
There is no separate condition on the height, width or initial sums of $\nu$. The main estimate is [Theorem 2](Pole.md#1-an-area-bound-at-every-height), which uses $p\le a+(aB)^{1/3}/1000$ for $a/\sqrt B\to\infty$ with $a/\sqrt B\le(\log a)^2$ and $p\ge a/2$ at positive gaps.

The [pole calculation](Pole.md#3-the-endpoints-and-their-poles) removes the pole at one within each orientation. A [long first column](Pole.md#4-the-remainder-of-an-endpoint) can be counted using the distinct scalar levels it supplies. For a near-full configuration with few nonlinear factors, [Lemma 4](Pole.md#2-the-counting-estimate) redistributes the entire product. The count of subtracted generators is changed [after the two exterior factors are gone](Pole.md#6-changing-the-tags-after-the-recursions). An [example](Pole.md#8-a-family-outside-the-two-earlier-shape-tests) has both multiplicities positive and falls outside the two earlier shape tests.

## Reproduction

Run with Python 3.10 or later and assertions enabled from this directory in the repository.

~~~sh
python3 -B reproduce.py
~~~

This verifies [hashes](SHA256SUMS), runs the following calculations and compares their outputs byte for byte.

* [Endpoint calculation](endpoints.py) checks signed and physical alphabets, the level-zero cancellation and the Gaussian moments. See [output](endpoints.txt).
* [Tag calculation](tags.py) checks differentiation and both recursions, and isolates the correction after the change in tags. See [output](tags.txt).
* [Counting constants](room.py) checks the numerical inequalities in Lemma 4 and capacity for several choices of the parameters in Section 8. See [output](room.txt).

The calculations use the standard library and [support code](../linear-area/support.py) with its neighboring dependencies. The optional [reading copy builder](reading_copy.py) uses pdfLaTeX, ReportLab and the [shared header](../sparse-increments/reading_copy.py).
