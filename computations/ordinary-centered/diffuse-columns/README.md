# A positive factor for many extra boxes in ordinary Foulkes multiplicities

[Paper](output/pdf/Diffuse.pdf) · [Text](Diffuse.md) · [Internal review](REVIEW.md)

Research draft of 22 December 2026. This argument and its earlier inputs await independent mathematical review. The unrestricted ordinary conjecture remains open.

Write $\lambda=(ab-B-p,B,\nu)$, $p=|\nu|$, $M=\sqrt B$. After the first $d$ columns of $\nu$ for fixed $d$, let the remaining boxes have total size $t$. [Theorem 1](Diffuse.md#1-a-comparison-in-the-interior) proposes strict ordinary Foulkes comparison in an interior range with $t=O(M)$, when the extra boxes occupy $o(M)$ rows and $o(M)$ columns. The implicit constant in $O(M)$ can be arbitrarily large but fixed. Equations (1) and (2) give the additional restrictions on $B$, the gap and the first columns. There is no numerical onset.

The earlier [extra boxes estimate](../extra-columns/Extra.md#1-the-comparison) allows unrestricted arrangement of the extra boxes for a sufficiently small allowance. In the present range the signed terms can be large. The [exponential factor](Diffuse.md#7-summing-the-signs) results from summing their multiplicities and signs. It gives a strictly positive contribution even when the sum of absolute values substantially exceeds the first term.

For instance take $4\mid a$, $b=a+1$, $M=\lfloor a/\log a\rfloor$ and $l=\lfloor\sqrt{AM}\rfloor$ with any fixed $A>0$. The first four columns of $\nu$ have height $3a/4$ and the remaining columns form an $l$ by $l$ square. The theorem gives strict comparison eventually for second row $M^2$.

## Reproduction

Use Python 3.10 or later with assertions enabled. Run from this directory.

~~~sh
python3 -B reproduce.py
~~~

The replay verifies the [hashes](SHA256SUMS) and compares four tests with their recorded outputs.

* [Exact regrouping](grouping.py) compares all character coefficients in a rank two test. See the [record](grouping.txt).
* [Hook ratios](ratios.py) checks additions, collisions and square complements. See the [record](ratios.txt).
* [Specht modules](specht.py) checks diagonal projections and the trace estimate. See the [record](specht.txt).
* [Signed sums](exponential.py) illustrates the factor for both parities with a degree cutoff and decimal evaluation. See the [record](exponential.txt).

The tests use the standard library and the earlier [character routines](../extra-columns/restore.py). The optional [paper builder](reading_copy.py) uses the [shared header](../sparse-increments/reading_copy.py), ReportLab and pdfLaTeX.
