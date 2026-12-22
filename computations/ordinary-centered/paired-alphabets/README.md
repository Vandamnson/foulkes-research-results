# Pairing opposite symmetries in ordinary Foulkes multiplicities

[Paper](output/pdf/Paired.pdf) · [Text](Paired.md) · [Internal review](REVIEW.md)

Research draft of 22 December 2026, in characteristic zero. This proof and its earlier inputs await independent review. The unrestricted conjecture remains open.

For $\lambda=(ab-B-p,B,\nu)$ let $M=\sqrt B$, $h_i=\nu'_i$, and $t=\sum_{i>d}h_i$ for fixed $d$. Under the [interior hypotheses (1)](Paired.md#1-arbitrary-extra-diagrams-in-the-interior) the proposed theorem gives strict ordinary comparison with **any** extra diagram of size $t=O(M)$. [A positive factor](../diffuse-columns/Diffuse.md#1-a-comparison-in-the-interior) required both dimensions of this diagram to be $o(M)$. The present proof needs an intermediate column for pairing.

The [corollary](Paired.md#1-arbitrary-extra-diagrams-in-the-interior) covers all $b\ge a$ and sufficiently large $a$ for each fixed $A,\kappa>0$ if
$$
  \kappa a\le h_d\le h_1\le(1-\kappa)a,\qquad
  t\le A\max\{M,a/\log a\},\qquad
  \left|\max_{j\le d,\ j\text{ odd}}R_j(a+1)\right|\ge\kappa a,
$$
where $R_j(n)=n-\sum_{i\le j}(n-2-h_i)-\sum_{i>j}h_i$. The onset is implicit.

**Example.** Take $4\mid a$, $b=a+1$, $M=\lfloor a/\log a\rfloor$, $B=M^2$. Give the first four columns of $\nu$ height $3a/4$. The theorem gives strict gain eventually with any additional partition of $\lfloor AM\rfloor$ boxes, for any fixed $A>0$.

The [strip transform](Paired.md#7-a-transform-for-strips-on-a-geometric-alphabet) is an identity in symmetric functions with a separate convergence statement. It gives a [positive product](Paired.md#9-the-positive-product) for the signs on the main part of the sum. The positivity is asymptotic and [a small local test](Paired.md#10-checks-and-scope) has the opposite sign.

## Reproduction

From this directory use Python 3.10 or later and assertions enabled.

~~~sh
python3 -B reproduce.py
~~~

The replay verifies the [hashes](SHA256SUMS) and compares all five calculations with their recorded outputs.

* [Strips](strips.py) checks the rational transform, transposition and log concavity. See the [record](strips.txt).
* [Paired alphabets](paired.py) uses skew determinants to test the specialization and first column bound. See the [record](paired.txt).
* [Projection](projection.py) tests the dimension identity and the regrouping at fixed site count and degree. See the [record](projection.txt).
* [Chains](chains.py) tests the weight-preserving injection. See the [record](chains.txt).
* [Hooks](hooks.py) evaluates a local signed sum including all sizes of removal. See the [record](hooks.txt).

The checks use only the Python standard library. The optional [paper builder](reading_copy.py) uses the [shared header](../sparse-increments/reading_copy.py), ReportLab and pdfLaTeX.
