# Tilted row integrals for ordinary Foulkes

Byline-free local research drafts, 14 December 2026. Developed with OpenAI Codex. Independent mathematical review and formal verification remain outstanding. No priority or publication claim is made.

**Start with [Comparison](Comparison.md).** For any fixed $r\ge3$ and fixed $0<\delta<1/r$ the proposed theorem is
\[
  \ell(\lambda)=r,\quad\lambda\vdash ab,\quad
       \lambda_r\ge\delta ab
        \quad\Longrightarrow\quad
          [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]
\]
for all sufficiently large $b$, uniformly in $1\le a\le b$. Equal and nearly equal parts are allowed. In particular this addresses fixed row proportions throughout the interior, beyond the earlier region around a rectangle. For $a<b\le20a$ the proposed lower factor in the target/source ratio is $a^{(b-a)/2}$.

[Comparison, Theorem 2](Comparison.md) extends the calculation to a fixed number of long and short rows around a block of constant length at any fixed parameter gap. It permits both parities of that length. For the long rows the hypothesis applies to the excess over the constant block.

**Scope.** The asymptotic onsets are not explicit. No uniformity as $\delta$ tends to zero is asserted. For example the fixed-height family $(ab-2t,t,t)$ with $t=\lfloor a^{3/2}\rfloor$, $b=a+1$, leaves this compact region. Equally, the fixed-height claim alone says nothing about a growing number of rows. The unrestricted conjecture remains unresolved in this work.

## Proof guide

1. [Factor](Factor.md) removes the lower alphabet from the [mixed character formula](../mixed-center/Mixed.md). On a complex neighborhood it bounds the analytic factor left after taking out the limiting exponential, and on the real ball it bounds this factor away from zero even at odd base length. The estimate outside the saddle uses absolute values and the coarse coefficient bound in [Extraction](../mixed-center/Extraction.md).
2. [Saddle](Saddle.md) uses the real exponential tilt on the uniform simplex, with the centered staircase included in the requested proportions. The local integral gives an alternating analytic remainder on a fixed complex neighborhood. Dividing it by the Vandermonde is essential even if two parts are exactly equal. The integer coefficient is extended only through the formula for the local integral.
3. [Comparison](Comparison.md) cancels the common tilt and the possibly small Vandermonde across the two ranks. For $20a<b<a^2$ the weight is divided into blocks with integral last rows. Multiplication by fixed highest vectors preserves the dimension from just one block. The quadratic range uses [OpenAI's stabilization theorem](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex).
4. [Finite](Finite.md) is an optional refinement retaining the exact finite character in the tilt. The induced saddle is slightly different at the two endpoints. The comparison proof uses the common limiting tilt in Saddle.

## Checks

Extract all sibling directories and run from this directory.

~~~sh
python3 -B reproduce.py
python3 -B reproduce.py --numeric --inherited
~~~

The first command verifies the manifest and replays the exact block subdivision. The second adds the numerical checks and all earlier tests. NumPy and SciPy are needed for the full run. Each program's output is compared with the corresponding record. [package.py](package.py) rebuilds the archive and is unnecessary for reproduction.

* [subdivision.py](subdivision.py) checks all row sums, divisibilities and bottom-row bounds on 3,000 partitions and 46,724 pieces. [Record](subdivision.txt).
* [tilts.py](tilts.py) computes rank-three multiplicities by packed integer weights and Weyl alternation. It solves the simplex saddle by Newton iteration, comparing two quadrature orders, and evaluates the finite character by the complete homogeneous recurrence. [Record](tilts.txt).
* [finite.py](finite.py) differentiates the full character twice in the recurrence. It compares the exact same counts with the finite saddle estimate. [Record](finite.txt).

Both numerical tables give the ratio of the exact multiplicity to the displayed asymptotic prediction. The examples at $n=d=6$ exhibit large errors, including a factor greater than six in the finite estimate. Larger sizes improve the finite approximation on the tested shapes. The tables are diagnostics and do not verify the uniform asymptotics.

## Earlier results included with the dependencies

* [Rectangular labels](../rectangular-labels/Rectangles.md) treats every rectangular height for sufficiently large $b$ using the [short-rectangle integral](../rectangular-labels/Local.md), [balanced flags](../balanced-flags/Comparison.md) and the invariant inputs cited there.
* [Mixed center](../mixed-center/README.md) handles a growing long block near its center and allows smaller positive site degrees under its stated hypotheses.
* [Random corners](../random-corners/Comparison.md) gives the sufficient condition $m^2\lambda_m\ge Aab\log b$ for some $m\le a^\kappa$ without upper bounds on earlier parts.
* [Full variation](../logarithmic-bound/Comparison.md) and [first-tail variation](../tail-compression/Comparison.md) are complementary sufficient conditions.
* [Degree caps](../logarithmic-traces/Relative-window.md) gives a relative multiplicity formula in terms of the probability for the tail representation to exceed the degree cap. [Saddle correction](../logarithmic-traces/Saddle.md) identifies the limiting distribution and the role of the third moment.

