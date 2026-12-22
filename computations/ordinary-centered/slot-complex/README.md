# Two boxes per factor in ordinary Foulkes multiplicities

[14-page paper](output/pdf/Slots.pdf) · [Proof in text](Slots.md) · [Review and limitations](REVIEW.md)

Research draft of 21 December 2026 in characteristic zero. The proposed proof and its dependencies await independent mathematical review. There is no numerical onset or formal verification. The unrestricted conjecture remains open.

## Proposed comparison

For $\lambda=(ab-B-p,B,\nu)$ put $p=|\nu|$ and $p_l=\sum_{j>l}\nu_j$. Thus $p$ counts every box below the first two rows and $p_l$ counts only those below row $l+2$. Fix $\epsilon>0$. [Theorem 1](Slots.md#1-main-result) gives, for all sufficiently large $a$ and every $b\ge a$,
$$
     p\le(2-\epsilon)a\qquad\Longrightarrow\qquad
                 [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a].
$$
There is no height condition. [Theorem 7](Slots.md#10-setting-aside-a-fixed-number-of-rows) replaces the hypothesis by
$$
                      p\le Ca,\qquad p_l\le(2-\epsilon)a
$$
for any fixed $C\ge2$ and fixed nonnegative integer $l$. The threshold may depend on these constants. The [examples in Section 12](Slots.md#12-proof-of-the-extension) have both multiplicities positive and $p/a\to 3/2+4l/5$.

## Method

* The [complex for the leading rows](Slots.md#3-a-complex-for-the-two-leading-rows) uses genuine excluded factors at each endpoint. Subtracting a common stable term leaves a quotient indexed by the number of nonempty factors.
* A [projective bundle estimate](Slots.md#2-a-bound-for-a-complex-of-linear-forms) bounds the degrees that can contribute to the omitted Euler characteristics. This removes the height assumption from the [earlier count](../generator-count/Count.md). The [change of tags](../pole-count/Pole.md#6-changing-the-tags-after-the-recursions) then gives the relative formula in [Section 8](Slots.md#8-the-relative-formula).
* The [polarization map](Slots.md#10-setting-aside-a-fixed-number-of-rows) records how much of each generator belongs to the first $l$ transverse coordinates. Its equivariance allows us to bound highest weight multiplicities after setting those rows aside. [Lemma 9](Slots.md#11-the-count-after-polarization) accounts for the number of resulting choices.

## Reproduction

Run from this directory with Python 3.10 or later and assertions enabled.

~~~sh
python3 -B reproduce.py
~~~

This verifies the [manifest](SHA256SUMS) and compares four new computations with their recorded outputs byte for byte.

* [Cochain calculation](complexes.py) checks the differential, the subquotients, cohomology and Euler characteristics using exact integer elimination. See [output](complexes.txt).
* [Bundle complexes](fibers.py) checks both matrices and a case where the rank drops. See [output](fibers.txt).
* [Endpoint comparison](comparison.py) tests the full and cut formulas against independent calculations using the Weyl alternant and Newton recursion. See [output](comparison.txt).
* [Polarization](polarization.py) checks the monomial injection and compares Schur multiplicities by the Weyl alternant and Pieri. See [output](polarization.txt).

The checks use only the standard library. The optional [paper builder](reading_copy.py) uses pdfLaTeX, ReportLab and the [shared header](../sparse-increments/reading_copy.py).
