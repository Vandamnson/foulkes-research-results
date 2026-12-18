# Balanced restrictions and an intermediate row in Foulkes' conjecture

Byline-free draft collection, 14 December 2026. Developed with OpenAI Codex. Independent mathematical review and formal verification remain outstanding. No priority claim is made.

Consider the ordinary characteristic-zero comparison for $1\le a<b$, $\lambda\vdash ab$, $\ell(\lambda)\le a$. Write $H=\log b$.

**Start with [Comparison](Comparison.md).** The proposed sufficient condition is that for some integer $m$,
\[
                 A H^2\le m\le a^\kappa,\qquad
                              m\lambda_m\ge\delta ab .
\]
Here $\delta>0$ is arbitrary and fixed, $A,\kappa>0$ depend only on $\delta$, and $b$ is sufficiently large. Then
\[
           [s_\lambda]h_b[h_a]\ge b^{b-a}[s_\lambda]h_a[h_b],
                    \qquad [s_\lambda]h_b[h_a]>0 .
\]
The earlier rows can be much larger than $\lambda_m$. The example in Comparison has a growing group of larger parts that keeps the full-label variation below the logarithmic threshold. The constants are not explicit and the ordinary conjecture remains unresolved here.

## Three steps to check

1. [Polynomial](Polynomial.md) uses central sums of principal Capelli minors to give the expected shifted characteristic polynomial of a fully balanced child. It agrees with the ordinary dimension average. The two path probabilities themselves can be different.
2. [Transport](Transport.md) takes a difference of two logarithmic tests. The mean change at a fixed argument cancels to first order with the change in the argument as rank decreases. This gives an exponentially small probability of losing the group of large rows. Check the factor $(s-1)/j$ in (3), the deterministic change bound and the sum of the conditional drifts.
3. [Traces](Traces.md) chooses one terminal rank for each support size. For small supports the proof uses the Weyl alternant, the bounded loss per deleted row in [Compression](../tail-compression/Compression.md), and the small angular volume of clustered spectra. For larger supports clipping the flag exponents suffices. Check the order of choosing the constants and the passage from full dimension to balanced multiplicity. [Comparison](Comparison.md) completes the ordered comparison using the earlier [Minors](../logarithmic-traces/Minors.md).

[Moments](Moments.md) is independent of the argument after Polynomial. It gives three exact moment relations and a concentration estimate for balanced restriction using [Huh, Matherne, Mészáros and St. Dizier, Theorem 2](https://web.math.princeton.edu/~huh/SchurLorentzian.pdf#page=2). It also states a convex-order question which is only tested on a finite grid.

## Other results in this package

* [Variation of the full label](../logarithmic-bound/Comparison.md) gives a sufficient condition $w_0\ge A\log b$.
* [Variation below the first row](../tail-compression/Comparison.md) gives the alternative $w_1\ge A(\log b)^5$. The definitions of both statistics are in the [tail review guide](../tail-compression/README.md).
* [Degree-cap estimates](../logarithmic-traces/README.md) include the limiting multiplicity formula, the correction at the transition and earlier results after deleting several rows. No assumption about the rank of the canonical Foulkes–Howe map enters the comparison.

## Reproduction

Extract the package with all sibling directories. From the directory containing this file run

~~~sh
python3 -B reproduce.py
python3 -B reproduce.py --numeric --inherited
~~~

The first command verifies the hashes, then checks the new exact tests. The second adds the transport diagnostic and the previous suites. The inherited numerical programs use NumPy and SciPy. All output is compared with the accompanying records.

* [polynomial.py](polynomial.py) verifies the central averages at 19,154 smaller ranks, and the expected polynomial at 22,478 arguments. [Record](polynomial.txt).
* [moments.py](moments.py) checks the three moments and searches every nontrivial convex cut on the grid of 3,324 labels. [Record](moments.txt).
* [spins.py](spins.py) compares two-site string probabilities to weight multiplicities for 3,831 shifts of balanced content. [Record](spins.txt).
* [transport.py](transport.py) compares the exact rational expected ratio with the formula preceding the log estimate. It also evaluates the log drift numerically and the family in Comparison at five sizes. [Record](transport.txt).

The tests do not verify the uniform concentration estimates or the final asymptotic claims. [package.py](package.py) rebuilds the archive and is unnecessary for reproduction.

