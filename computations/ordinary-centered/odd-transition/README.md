# The odd rectangle transition in ordinary Foulkes multiplicities

[Paper](output/pdf/Transition.pdf) · [Text](Transition.md) · [Internal review](REVIEW.md)

Research draft of 22 December 2026 in characteristic zero. The proof and its earlier inputs await independent review. The unrestricted conjecture remains open.

Write $\lambda=(ab-B-p,B,\nu)$, $p=|\nu|$, $M=\sqrt B$, $H=\max\{M,a/\log a\}$ and $h_i=\nu'_i$. In a possible failure we may assume $\ell(\lambda)\le a$. Fix $d\ge3$ and $A>0$. The [proposed Theorem 1](Transition.md#1-the-comparison-through-the-transition) gives the ordinary comparison for all $b\ge a$ and sufficiently large $a$ if, for a sufficiently large fixed $C=C(d,A)$ and some $c\ge0$,
$$
    \sum_{i\le c}(b-2-h_i)+\sum_{i>c+d}h_i\le A H,\qquad
     \lambda_3\le H/C,\qquad
       \#\{i: CH\le h_i\le a-CH\}\ge3.
$$
The constants and onset are implicit. The number of nearly full columns $c$ can grow. For $c=0$ the first condition allows any fixed multiple of $H$ boxes after the first $d$ columns.

[Two boundary diagrams](../two-boundaries/Boundaries.md#1-a-necessary-condition-for-a-failure) left a transition interval in the distance to an odd-width rectangle. The present argument covers that interval in the range above. [Theorem 2](Transition.md#1-the-comparison-through-the-transition) gives an exact first gain in its asymptotic range. [Corollary 9](Transition.md#12-two-intermediate-columns-on-one-side-of-the-transition) gives a two-column extension with an additional condition on the distance.

The method keeps [two singleton diagrams](Transition.md#5-a-signed-specialization-for-two-singletons) intact while summing signs. A [second parameter](Transition.md#7-the-second-parameter-and-the-paired-reference) controls the number of empty sites. A group on triples provides the strict margin in [Lemma 8](Transition.md#9-two-minimizing-parameters).

## Reproduction

From this directory use Python 3.10 or later with assertions enabled.

~~~sh
python3 -B reproduce.py
~~~

The replay verifies the hashes and compares the four checks against the recorded outputs.

* [Endpoints](endpoints.py) computes ordinary multiplicities and the individual step differences. See the [record](endpoints.txt).
* [Signs](signs.py) compares alternating coefficients to skew determinants and illustrates the limiting product. See the [record](signs.txt).
* [Projection](project.py) tracks the power of the second parameter through the paired calculation. See the [record](project.txt).
* [Two parameters](saddle.py) checks the numerical stationary equations and the probability of exact agreement in the count. See the [record](saddle.txt).

The checks use the Python standard library and earlier routines for [finite characters](../deficit-strips/levels.py), [group projection](../two-boundaries/pairs.py), [paired alphabets](../paired-alphabets/paired.py) and [strips](../paired-alphabets/strips.py). The optional [paper builder](reading_copy.py) uses the [shared header](../sparse-increments/reading_copy.py), ReportLab and pdfLaTeX.
