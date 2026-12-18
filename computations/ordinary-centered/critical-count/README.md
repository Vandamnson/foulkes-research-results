# Ordinary Foulkes with a repeated even row

Local research drafts prepared with OpenAI Codex, 15 December 2026. The arguments await independent mathematical review. They make no priority or formal verification claim. The unrestricted conjecture remains unresolved here.

## Main result for review

Fix $q\ge1$ and $k\ge0$ and put $b=a+q$. For every sufficiently large $a$, take a partition $\lambda$ of $ab$ with at most $a$ rows. Pad to $a$ rows by zeros. Suppose at least $a-k$ rows have the same **even** length $c$ with $0\le c\le b$. The proposed comparison is
\[
                        [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].
\]
The exceptional rows above and below this length can have arbitrary sizes consistent with a partition of $ab$. Neither the gap nor the number of exceptional rows is allowed to grow in this statement. No numerical threshold is supplied. For $c=0$ we invoke [Xuyang Peng, Theorem 1.1](https://hexagonmath.org/pdf/2612.01518v1#page=1). Positive common lengths allow the number of nonzero rows to grow with $a$.

Read [Comparison](Comparison.md) for the precise statement, case split, links to earlier arguments, and the unresolved exterior case. The new step is a count estimate when the number of typical nonempty sites is close to the available number. The fluctuation in that count can be nonnormal even when the other coordinates have a Gaussian limit.

## Proof guide

1. [Tilt](Tilt.md) separates empty sites, chooses a real site parameter at most one and bounds the probability lost to the individual degree constraint. The largest spatial scale times $\log a$ must be $o(a)$ for this step. [The previous count calculation](../finite-colors/Scales.md) handles the complementary transition.
2. [Limit](Limit.md) identifies the surviving centered exponentials and the joint Gaussian part. It proves positive density at the origin. Check the uniform frequency estimates and the argument for splitting the mode variances into any fixed number of groups.
3. [Extraction](Extraction.md) sums over the unused sites and removes the errors at the two alternating factors. The integration by parts estimate must hold also for the real spatial derivatives used in the division. The site offset is fixed in that continuation.
4. [Examples](Examples.md) derives the predicted constant at the critical two-coordinate point, compares exact and approximate calculations and explains two count laws.

Other partial results in the bundle include [the finite comparison near a rectangle](../simultaneous-sites/Injection.md) for variable gaps, [the even-row slice](../free-deficits/Slice.md), [the degree-cap limit](../logarithmic-traces/Saddle.md) and [its relative window](../logarithmic-traces/Relative-window.md).

## Reproduction

Keep all sibling directories and run with Python assertions enabled in this directory.

~~~sh
python3 -B reproduce.py
python3 -B reproduce.py --numeric --inherited
~~~

The first verifies the manifest and replays the exact local results. The second adds numerical diagnostics and all inherited records, requiring NumPy, SciPy and mpmath. See [package.py](package.py) for the archive builder.

* [critical.py](critical.py) uses packed integers, with 46 Euler and 30 independent mixed cycle cross-checks. The [record](critical.txt) reaches $a=30$ at a tied pair of transverse rows. The observed ratio is still about 45 percent above the leading equivalent there.
* [diagnostic.py](diagnostic.py) checks a separate finite parameter approximation and normalized count cumulants for comparable and widely separated scales. The [record](diagnostic.txt) includes a computation of a scale factor at $a=10^6$. Only the smaller examples above compute both multiplicities.

The checks concern the stated examples and formulas. They do not certify the limiting estimates.

