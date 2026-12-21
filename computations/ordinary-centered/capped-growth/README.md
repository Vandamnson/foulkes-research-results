# Capped growth for ordinary Foulkes multiplicities

[17-page paper](output/pdf/Growth.pdf) · [Editable proof](Growth.md) · [Internal review](REVIEW.md) · [Finite inequality](Growth.md#13-a-finite-consequence-of-the-pair-argument)

Research draft developed with OpenAI Codex on 21 December 2026. The byline is blank for review. The proof and its earlier dependencies await independent mathematical review. No formal verification or claim of priority is intended.

## Proposed result

For all sufficiently large $a$ in characteristic zero, [Theorem 1](Growth.md#1-statement-and-dependencies) proposes
$$
                b\ge2a\quad\Longrightarrow\quad
                [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]
                         \quad\text{for every }\lambda\vdash ab .
$$
There is no restriction on the second row or height. The earlier [binary comparison](../binary-lift/README.md) treated $\lambda_2\ge a^2/2$ at this ratio. The new proof uses the earlier [linear degree bound](../linear-degree/README.md) to restrict the shapes of possible counterexamples and uses the binary estimates to control products far from their initial degrees. [Theorem 2](Growth.md#1-statement-and-dependencies) states the new comparison under explicit shape hypotheses.

The proof supplies no numerical starting value of $a$. It leaves the unrestricted conjecture open. It concerns ordinary multiplicities and makes no claim about injectivity of the canonical map.

## Where to check the proof

* [Section 2](Growth.md#2-a-scalar-count-with-one-generator-omitted) gives two bounds for the loss at the cap. Omitting one kind of linear site matters in the last interval.
* [Section 6](Growth.md#6-the-first-lifting-obstruction) uses the actual first cohomology obstruction. It retains a row bound before branching and exchanges the two leading letters on the smaller products.
* [Sections 7 and 8](Growth.md#7-passing-from-increments-to-scalar-gaps) account for scalar exponents near the cap by adding pure positions. The estimates retain the length of the interval.
* [Sections 9 to 11](Growth.md#9-a-preliminary-bound-near-the-end-of-the-intervals) use a linear factor evaluated at the other arguments, four double factors and two new equal degrees. The proof bounds the relations introduced by truncation after the two-site substitution.
* [Section 12](Growth.md#12-finishing-the-comparison) combines the upper bound with growth over successively shorter intervals.

## Finite calculation

[Proposition 5](Growth.md#13-a-finite-consequence-of-the-pair-argument) does not use the large-degree theorem. At $(a,b)=(32,64)$, $\lambda=(1982,33,33)$, it gives $T-S\ge162594$. The [direct computation](finite.txt) gives $S=2137322867$ and $T=2140096202$. This calculation illustrates the cap correction. A stronger estimate for that particular partition was already available in the [earlier degree calculation](../degree-histograms/Degrees.md#10-a-finite-comparison-at-gap-one-and-above).

## Reproduction

Use Python 3.10 or newer with assertions enabled from this directory in the full repository. The integer checks need the standard library and neighboring source files. The PDF uses pdfLaTeX, ReportLab and the [shared header](../sparse-increments/reading_copy.py).

~~~sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for e in caps cohomology growth pair finite \
         ../binary-lift/polarization ../binary-lift/evaluation \
         ../binary-lift/products ../binary-lift/column \
         ../binary-lift/odd ../binary-lift/edges \
         ../linear-degree/derivatives ../linear-degree/interval \
         ../linear-degree/markers ../linear-degree/merge ../linear-degree/single
do
    python3 -B "$e.py" | diff -u "$e.txt" -
done
python3 -B reading_copy.py
~~~

The PDF bytes can depend on the TeX installation. The [review notes](REVIEW.md) explain what is and is not tested.
