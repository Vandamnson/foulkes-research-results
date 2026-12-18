# Conditional moments and the ordinary Foulkes comparison

Byline-free local proof drafts, 14 December 2026. Developed with OpenAI Codex. The arguments await independent mathematical review. No formal verification or priority claim is made.

**Start with [Comparison](Comparison.md).** For $1\le a<b$ and $\lambda\vdash ab$ of length at most $a$, pad $\lambda$ to $b$ parts and put
\[
 u_b=\frac{\sum_i(\lambda_i-a)^2+\sum_{i<l}(\lambda_i-\lambda_l)}
                 {(b^2-1)\max(1,(\lambda_1-a)/b)^2}.
\]
The proposed conclusion for sufficiently large $b$ is
\[
        u_b\ge A(\log b)^{4/3}
         \quad\Longrightarrow\quad
    [s_\lambda]h_b[h_a]\ge b^{b-a}[s_\lambda]h_a[h_b],
           \qquad [s_\lambda]h_b[h_a]>0 .
\]
The constant and the onset are not explicit. A single row has bounded $u_b$ and both multiplicities equal to one. This is a sufficient condition and the unrestricted conjecture remains unresolved here.

## Dependency and review guide

1. [Radial](Radial.md) gives exact first and second conditional Casimir moment transforms. The second identity includes a commutator term. Check the twist by the original mean in the smaller Casimir and the evaluation at coinciding eigenvalues.
2. [Correction](Correction.md) computes the first nonconstant term in the Gaussian transfer. It uses [Contour](../logarithmic-traces/Contour.md) to shift the coefficient-extraction line off the apparent poles and retain uniform estimates. [Potential](Potential.md) turns this into a corrected estimate for the ordered dimension over a short sequence of restrictions.
3. [Two](Two.md) keeps an additional real exponential in the moment identities. [Test-moment](Test-moment.md) is the main analytic step for small permutation supports. Check the scale of the commutator in (2), the division by the original moment only after differentiation, and the shift cancellation in Section 4. The test can be slightly across the threshold used in the ordinary exponential bound. Section 2 of Two gives the necessary separate estimate.
4. [Iteration](Iteration.md) transfers that moment to control the extreme parts along a longer sequence of balanced restrictions. Review the stopped comparison of probabilities and the choices of constants before iterating. [Comparison](Comparison.md) controls the correction at adjacent ranks and uses ordered enlargement for the largest widths.
5. The [degree-cap archive](../logarithmic-traces/README.md) and its dependencies are included. Its [review guide](../logarithmic-traces/Review.md) describes the separate results on deleting leading parts and on limiting multiplicities. The present argument needs the underlying one-coordinate, two-group, concentration, transfer and character bounds, but does not depend on the growing-depth result.

## Reproduction

From this directory in the extracted archive run

~~~sh
python3 -B reproduce.py
python3 -B reproduce.py --numeric --inherited
~~~

The first verifies hashes and exact tests. The second also repeats the numerical test and the earlier suites. The scripts were tested with Python 3.13.5. The inherited numerical experiments use NumPy and SciPy.

* [radial.py](radial.py) verifies every Laurent coefficient after clearing denominators on 4,047 labels. [Output](radial.txt).
* [two.py](two.py) verifies the two-variable differential identity at exact rational arguments, using direct summation on 35,984 pairs of degree levels. [Output](two.txt).
* [variation.py](variation.py) checks cumulant differences, the exchange of two tilted coordinates and rank padding. [Output](variation.txt).
* [precision.py](precision.py) evaluates the central step for the shape $((2n)^k,n^k,0^{n-2k})$ with $n=k^3$. Only two removal variables are free before fixing their sum. The code calibrates its telescoped products against small Weyl dimensions. The numerical error column is the maximum of the absolute errors in the two conditional moments and the transfer mass. It checks one sequence. [Output](precision.txt).

The finite tests do not certify the asymptotics. In particular the two-coordinate test verifies the exact differential identity underlying the tilted estimate, without verifying its analytic error terms.

