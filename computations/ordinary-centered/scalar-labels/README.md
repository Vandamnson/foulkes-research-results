# A product over all lower rows in the ordinary Foulkes comparison

[Nine-page paper](output/pdf/Labels.pdf) · [Proof and hypotheses](Labels.md) · [Internal review](REVIEW.md) · [Explicit family](Labels.md#8-an-explicit-full-height-family)

Research draft for independent review. The unrestricted conjecture remains open here. There is no claim of formal verification or priority.

## A simultaneous restriction on the shape

Write $\lambda=(ab-m-p,m,\nu)$ with $p=|\nu|$. For fixed $\eta>0$ and $b\ge(1+\eta)a$, [Theorem 1](Labels.md#1-two-results) proposes that every sufficiently large failure of the ordinary characteristic-zero comparison has $m>0$ and

$$
      \prod_{i\ge1}(1+c_\eta\nu_i/a)
                  \le C_\eta\max(1,a^2/m).
$$

In particular the number of boxes **below row two and inside the first $a$ columns** is at most $O_\eta(a\log\log a)$. This allows all heights. It improves on the previous $O_\eta(a\log a)$ estimate in that region. The [single logarithm paper](../degree-histograms/README.md) still gives the stronger general estimate on the whole tail, and the bound $b\ge Ca\log a$ for every partition.

[An explicit family](Labels.md#8-an-explicit-full-height-family) has height $a$ and positive source. For $h\ge1$, $g=\lceil\log(2h)\rceil$, $a$ a multiple of $200h$ with $a\ge10^6h^4$, take $m=a^2/(4h)$, $\nu=((4096g)^{a-2})$, and $b\ge2a+a/(2h)$. The proposed target exceeds the source by a factor greater than $\exp(2000ag)$. Its proof uses no asymptotic cutoff.

## The argument

* [Two auxiliary sites](Labels.md#2-recovering-a-polynomial-after-symmetrization) absorb the translation and shear equations. Polarization splits their degrees among available sites. Extracting even exponents recovers the input after averaging.
* [Scalar labels](Labels.md#3-how-many-scalar-labels-suffice) encode a large part of a Schur module in the target. [The character estimate](Labels.md#4-a-character-estimate-on-a-small-set-of-positions) uses a flag integral and conditional expectation to bound the possible loss.
* [The dimension comparison](Labels.md#6-comparing-the-two-dimensions) is direct under hypothesis (4). [Section 7](Labels.md#7-consequences-for-possible-failures) identifies the three earlier drafts used for the remaining reductions. The constants in Theorem 1 are ineffective.

## Reproduce the checks

Run from this directory in the repository with Python 3.10 or later and assertions enabled. The five local checks need only the standard library. Keep the sibling directories for the six earlier checks and the optional PDF build. The latter uses pdfLaTeX, ReportLab and the [shared header](../sparse-increments/reading_copy.py).

~~~sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for entry in polarize ordinary labels characters family \
             ../grouped-slots/dimensions ../absolute-rows/coefficients \
             ../redistribution/redistribution ../redistribution/characters_check \
             ../thin-classes/branching ../thin-classes/binary
do
    python3 -B "$entry.py" | diff -u "$entry.txt" -
done
python3 -B reading_copy.py
~~~

| Check | Recorded result |
|---|---|
| [Polynomial lift](polarize.py) | [73 inputs, 438 raising tests and 186 coefficient tests](polarize.txt) |
| [Ordinary multiplicities](ordinary.py) | [2,505 bounds, including 1,089 with several grades](ordinary.txt) |
| [Scalar labels](labels.py) | [5,592 bounds and 234 independent multiset counts](labels.txt) |
| [Characters](characters.py) | [1,365 permutation estimates and 147 signed averages](characters.txt) |
| [Family](family.py) | [Rational bounds on the constants and 416 integer layouts](family.txt) |

The checks concern selected finite calculations. The general statements require the proofs.
