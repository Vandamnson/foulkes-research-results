# Centered variance and the ratio of ordinary Foulkes multiplicities

Local research drafts prepared with OpenAI Codex, 15 December 2026. The arguments await independent review. No priority claim or formal verification is intended.

## Claim for review

Read [Comparison](Comparison.md). Take $1\le a<b$, $\lambda\vdash ab$ of height at most $a$, $S=[s_\lambda]h_a[h_b]$, $T=[s_\lambda]h_b[h_a]$. Fix $R\ge3$ and $C>0$. Pad to $b$ rows and let $\tau$ consist of all rows after $R$, including zeros. Write
\[
   \kappa(\tau)=\sum_i(\tau_i-\overline\tau)^2+\sum_{i<j}(\tau_i-\tau_j)
\]
with the padded mean. Assume $\kappa(\tau)\le C a(\lambda_1/b)^2$. If for some $3\le k\le R$ both
\[
       \sqrt a\,\lambda_k/\lambda_1\ge M,\qquad
                 \prod_{i=2}^k(\lambda_i/b)\ge M a ,
\]
the draft obtains $T\ge S$ for sufficiently large $M$ and $b$ depending only on $R,C$. With $\lambda_1=o(ab)$ and both normalized quantities tending to infinity it obtains eventual positivity and
\[
                 \log(T/S)\sim a(b-a)\log 4 .
\]
The limit compares logarithms. No relative limit after dividing by $4^{a(b-a)}$ is asserted.

An example at $b=a+1$ has $a-4$ rows of length $a-\lfloor\sqrt a\rfloor$ and four nearly equal upper rows sharing the remaining area. The first row occupies a vanishing fraction of the diagram. The version with three nearly equal upper rows on the same scale fails the product test. Neither this criterion nor the [preceding third-row criterion](../separate-saddles/Third-row.md) settles the unrestricted conjecture.

## Proof guide

1. [Weights](Weights.md) removes the scalar part of the matrix of Lie algebra operators before using the second transfer commutator. The resulting variance includes the pair-difference term. Check the change of rank after adding zero coordinates.
2. [Integral](Integral.md) takes the exact mean at rank $n-r$. This cancels the common centering exponential. The simplex identity here allows a functional of zero mass. The cap is retained and the actual rule for each moved cycle is bounded in terms of deviations from the mean.
3. [Extraction](Extraction.md) uses [separate critical points](../separate-saddles/Minima.md) for the exact stabilizer class sums. The centered variance estimate controls the analytic error in the mean taken with these weights. The exterior angles require a separate check when $d/D$ diverges.
4. [Comparison](Comparison.md) proves that the lower dimension ratio supplies the leading logarithm in the regime with $\lambda_1=o(ab)$. The case with a macroscopic first row uses [the previous criterion](../separate-saddles/Third-row.md).

The inherited drafts include [the degree-cap transition](../logarithmic-traces/Saddle.md), [the relative window](../logarithmic-traces/Relative-window.md) and [rectangular labels](../rectangular-labels/Rectangles.md).

## Reproduction

Keep all extracted sibling directories. With assertions enabled run in this directory

~~~sh
python3 -B reproduce.py
python3 -B reproduce.py --numeric --inherited
~~~

The first command checks the manifest, the exact simplex coefficients and the adjacent examples. The second adds the dimension test, all earlier tests and numerical diagnostics. NumPy, SciPy and mpmath are required for the full run. The recorded stdout files are compared byte for byte. [package.py](package.py) rebuilds the archive.

* [mass.py](mass.py) checks 1,912 exact Taylor coefficients through the rank. The 478 zero-mass comparisons vanish in the guaranteed range, with 121 series becoming nonzero in the two subsequent degrees. [Record](mass.txt).
* [dimensions.py](dimensions.py) compares the centered Casimir and the dimension increments with 243 tableau laws. It then computes the dimension gain in several nearly flat families up to $a=16{,}777{,}216$. This calculation concerns only the lower dimension factor. [Record](dimensions.txt).
* [examples.py](examples.py) uses the [mixed character formula](../mixed-center/Mixed.md) on the four-upper-row family and its three-row counterpart for $5\le a\le13$. All 18 comparisons hold, 14 are strict and eight sources are positive. Four endpoints are independently checked before twisting. The three-row family is included as a diagnostic outside the product regime. The small examples do not locate the thresholds or establish the limit. [Record](examples.txt).
