# A plane restriction for the ordinary Foulkes comparison

[Proof](Plane.md) · [Review](REVIEW.md) · [Equality examples](Plane.md#7-sharpness-of-the-count-and-a-family)

22 December 2026. Byline-free research draft developed with OpenAI Codex. Independent review and formal verification are pending. The full ordinary conjecture remains open in this work.

## Proposed result

Let $b=a+1$, $a\ge4$, and let $\lambda$ have size $ab$ and exactly $a$ rows, with $\lambda_a\ge2$. Remove the first two columns and count the remaining boxes below the third row,
$$
                        t=\sum_{i=4}^a(\lambda_i-2).
$$
[Theorem 1](Plane.md#1-two-statements) gives the ordinary characteristic-zero Foulkes inequality, via injectivity of the averaged transfer, when
$$
             t=0\quad\text{or}\quad 2t\le a-3-\sqrt{a-1}.
$$
There is no extra bound on the first three rows. For example the shape $(592,368,364,4^7,2^{27})$ at $(37,38)$ attains equality in the numerical condition and has at least two copies in the source.

The main step is [Theorem 2](Plane.md#1-two-statements) on equations of forms having a linear factor. It gives injectivity through degree $d+1$ for ternary forms of degree $d\ge3$. The step at degree $d+1$ is the first time the final donor and receiver have equal degrees. For smaller degrees all transfers have the strict inequality used in [Section 3](Plane.md#3-what-vanishes-at-the-last-transfer).

## Reproduction

From this directory run the following with Python 3.10 or newer. Only the standard library is used.

~~~sh
python3 -B replay.py
~~~

The program verifies [the manifest](SHA256SUMS) and compares all four fresh outputs with the saved records.

| Check | Saved result | Scope |
| --- | --- | --- |
| [Transfer ranks](ranks.py) | [Log](ranks.txt) | Balanced weights of (3), with the singular ternary quadratic case included |
| [Averaging](average.py) | [Log](average.txt) | Equation (4) on every balanced orbit at $a=2,3,4$ and 35 further samples per size |
| [Three-column determinant](omega.py) | [Log](omega.txt) | Expand all two-row minors and differentiate for 2,139 monomials in (7) |
| [Interpolation](interpolate.py) | [Log](interpolate.txt) | Direct univariate constraints and bivariate moment ranks on 288 parameter pairs, plus equality and family checks |

These calculations test ingredients of the proof. They do not certify an unlimited family by extrapolation.
