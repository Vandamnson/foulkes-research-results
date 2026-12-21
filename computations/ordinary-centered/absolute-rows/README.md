# Absolute bounds on the rows of a Foulkes counterexample

[Paper](output/pdf/Absolute.pdf) · [Proof in text](Absolute.md) · [Internal review](REVIEW.md)

Research draft for ordinary Foulkes in characteristic zero. The arguments and their dependencies await independent review and formal verification. The unrestricted conjecture remains open in this work.

## A restriction at every fixed row

Write $S=[s_\lambda]h_a[h_b]$, $T=[s_\lambda]h_b[h_a]$ for $1\le a<b$ and $\lambda\vdash ab$. If $S>T$, pad $\lambda$ by zeros to length $b$. The [proposed bounds](Absolute.md#1-a-product-and-a-family-of-bounds) give an integer $0\le c\le 2a$ and, at each fixed $r\ge3$, a constant $C_r$ such that for sufficiently large parameters

$$
                    \sum_{i=r}^b|\lambda_i-c|\le C_r a^{1+1/(r-1)} .
$$

| Starting row | Bound on total deviation |
|---|---|
| Third | $O(a^{3/2})$ |
| Fourth | $O(a^{4/3})$ |
| Fifth | $O(a^{5/4})$ |

When $b\ge 2a$ we can take $c=0$, so these are bounds on the total number of boxes in those rows. The [previous result](../row-products/Rows.md#1-two-comparisons) gave $b a^{1/2+o(1)}$ from row three. The constants and onsets here are implicit. The index $r$ cannot be taken to grow with $a$ in this deduction.

## The mechanism

* **A product test.** Fix $r\ge3$ and $\eta>0$. For all large $a$, the draft gives $T\ge S$ if $\lambda_r\ge a^{1+\eta}$ and $\prod_{i=2}^r(\lambda_i/a)\ge M a$, with $M$ depending only on $r,\eta$. The test uses the smaller degree for both comparisons. No hypothesis on the first share is required.
* **A correction to the exponent.** The [multiplicity formula](Absolute.md#2-the-multiplicity-formula) puts the centered fixed-site factors inside the minimization. Their total logarithm can be unbounded while deleting two sites costs $o(1)$. In [one family](Absolute.md#13-a-correction-of-unbounded-size) the correction is $-(7+o(1))u$ at rank $u^3+8$.
* **Reduction at large ratios.** [Rectangles of uniform width](Absolute.md#8-rectangles-and-the-area-of-the-first-columns) allow removal of columns while preserving a lower bound in the target. A [multiset bound](Absolute.md#10-an-upper-bound-by-multisets) keeps track of the source even when the normalized product diverges arbitrarily slowly.

## Reproduction

Use Python 3.10 or later with assertions enabled. The checks use the standard library and the earlier [character routines](../sum-bound/characters.py). The optional final command uses pdfLaTeX, ReportLab and the [shared header](../sparse-increments/reading_copy.py).

~~~sh
set -e
set -o pipefail
shasum -a 256 -c SHA256SUMS
for name in classes coefficients compression correction gap
do
  python3 -B "$name.py" | diff -u "$name.txt" -
done
python3 -B reading_copy.py
~~~

| Test | Results |
|---|---|
| [Class sums and simplex](classes.py) | [87 hook checks, 870 fixed-factor identities and 216 comparisons with an explicit tail](classes.txt) |
| [Ordinary coefficients](coefficients.py) | [3,269 multiset bounds, 1,596 rectangle products and 23 raises in the inner degree](coefficients.txt) |
| [Column removal](compression.py) | [900 reserve calculations and 297 final reductions](compression.txt) |
| [Uncut fixed factors](correction.py) | [63 exact comparisons with enumeration and a diagnostic through 8,000 coordinates](correction.txt) |
| [Equal rows and gap one](gap.py) | [63 measures, 153 Hessians and a dimension calculation up to the smaller degree 268,435,456](gap.txt) |

The large numerical examples evaluate selected factors of the predicted multiplicities. See [what the tests establish](REVIEW.md#what-the-tests-establish) for the exact scope.
