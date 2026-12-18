# Balanced traces and ordinary Foulkes multiplicities

Local, byline-free research drafts, 14 December 2026. Developed with OpenAI Codex. The claims await independent mathematical review. No priority claim, submission or formal proof is implied.

**The main statement is [Comparison.md](Comparison.md).** Write $a<b$, let $\lambda\vdash ab$ be padded with zeros to $b$ rows, and assume its length is at most $a$ (otherwise the source vanishes). Write
\[
 u_b=\frac{\sum_i(\lambda_i-a)^2+\sum_{i<l}(\lambda_i-\lambda_l)}
              {(b^2-1)\max(1,(\lambda_1-a)/b)^2}.
\]
For sufficiently large $b$ the draft gives the ordinary comparison with a factor $b^{b-a}$ if $u_b\ge(\log b)^{801}$. For width $O(a)$ the separate [Distance.md](Distance.md) gives a stronger comparison outside $O(a(\log a)^{800})$ boxes moved from the rectangle. The estimates are asymptotic with no explicit onset. The unrestricted conjecture is unresolved here.

## Proof guide

* [Ordered.md](Ordered.md) is independent. A second-moment argument uses disjoint ordered pairs of slots on a single balanced weight space. Local enlargement on a subset and rounding on interlacing patterns give an increase of ordered multiplicity. It does not compare the permutation invariants on its own.
* [Scale.md](Scale.md) controls traces of slot permutations on one balanced weight space, including small supports. [Chain.md](Chain.md) proves bounds for interlacing steps, using the Casimir mean of [Branching.md](Branching.md). [Halving.md](Halving.md) gives the two-group restriction identity and the earlier version of the iteration.
* [Flow.md](Flow.md) gives the initial character bounds and the holomorphic change of integration cycle. [Relative.md](Relative.md) supplies relative estimates and concentration. [Fixed.md](Fixed.md) changes the deformation to fix every exceptional direction. [Diameter.md](Diameter.md) gives a separate large-angle estimate with the correct dependence on the scale. [Balanced.md](Balanced.md) includes the torus projection and integration over a short arc.
* The first, more restricted conclusions of Balanced and Halving are included to make the successive arguments readable. Comparison needs the estimates in Scale and Ordered. All auxiliary draft files referenced in the proof are included.

The external analytic input is the [logarithmic Sobolev inequality for the special unitary group in Meckes, Theorem 5.16](https://case.edu/artsci/math/mwmeckes/elizabeth/Haar_book.pdf#page=158). We use ordinary representation theory of the general linear and symmetric groups. The finite association argument is given in full.

## Reproduction

From the unpacked directory, with Python 3.10 or later and assertions enabled, run

~~~sh
python3 -B reproduce.py
python3 -B reproduce.py --numeric
~~~

The first command checks the manifest and repeats the two exact programs. The second includes two numerical experiments using NumPy and SciPy. These were tested with NumPy 2.3.1 and SciPy 1.16.0.

* [check.py](check.py) checks the moments of 6,229 labels with 172,145 interlacing steps. It compares the balanced permutation trace formulas, branching, and direct multiset enumeration on 437 labels. [Output](check.txt).
* [blocks.py](blocks.py) verifies local positive association inequalities and enlargement identities. On 999 labels it computes the two-pair trace by two-coordinate strings. [Output](blocks.txt).
* [flow_check.py](flow_check.py) and [modified.py](modified.py) compare the integrated divergence to full tangent determinants and check quadratic coefficients by finite differences. Two-dimensional quadrature tests the deformed character. [First output](flow_check.txt) and [second output](modified.txt). Section 6 of Flow records an exploratory pole beyond the small-angle range of its original deformation.

The tests cannot establish the uniform estimates or their onsets. [Review.md](Review.md) lists the main proof obligations and the limitations of the internal audit.

