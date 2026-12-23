# Short rows at the fourth-root scale

[Proof](Exterior.md) · [Character estimate](Exterior.md#2-a-determinant-estimate-for-either-power) · [Differential equations](Exterior.md#4-isolating-one-letter-per-site) · [Examples](Exterior.md#7-a-family-with-many-empty-rows) · [Internal review](REVIEW.md)

Research draft of 23 December 2026, developed with OpenAI Codex. The byline is blank for review. Independent mathematical review and formal verification are pending.

For $2\le s\le a<b$ and $\lambda\vdash ab$ of length at most $a$, append zeros to length $a$. Let
$$
  S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad
  d=b-a+s,\quad w=\sum_{i\le a-s}|\lambda_i-(b+s)|.
$$
The [proposed comparison](Exterior.md#1-the-comparison) at either parity is
$$
             b\ge e^{1200},\quad s\le b^{1/4}/20000,\quad
                      w\le\sqrt b/100
                        \quad\Longrightarrow\quad S\le T .
$$
The onset is very large. The separate finite theorem gives $T\ge e^{b/2} S$ and $T>0$ for $b\ge10^{16}d^4$, $w\le\sqrt b/100$ and $\binom{2d-1}d\ge2b$. It gives $S>0$ as well when $\binom{2s-1}s\ge2b$.

The proof treats symmetric and exterior powers in a single character calculation. It then keeps just one extra letter at each nonground site. A dimension estimate bounds the loss from the two remaining families of equations. The [previous result](../generic-ground/README.md) allowed $s\le b^{1/8}/8$ at even $b+s$. Its finite theorem has other advantages when the ground dimension is small.

The [example family](Exterior.md#7-a-family-with-many-empty-rows) has positive source, $s$ empty rows and a growing number of deviations in both directions. The theorem still requires the other rows to lie close to a common width in total. The full ordinary conjecture remains open.

## Reproduction

The checks used Python 3.13.5 and SymPy 1.14.0. In this directory, with assertions enabled, run

~~~sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in moments ground singletons ordinary bounds
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

| Calculation | What it checks |
|---|---|
| [Moments](moments.py) · [output](moments.txt) | Exact composition moments and a separate Hankel determinant calculation of the Gaussian cubic variance |
| [Ground powers](ground.py) · [output](ground.txt) | Exact determinant and adjoint multiplicities, with illustrative numerical ratios to the Gaussian term |
| [One letter per site](singletons.py) · [output](singletons.txt) | Rational ranks of the actual raising and contraction operators against Weyl character capacities |
| [Ordinary multiplicities](ordinary.py) · [output](ordinary.txt) | Both lower bounds against the full source and target via power sums and Weyl alternation |
| [Numerical margins](bounds.py) · [output](bounds.txt) | Rational checks of constants, the large-gap endpoint and twelve examples from Section 7 |

The small examples fall below the analytic size hypotheses. See the [audit](REVIEW.md) for limits of the tests.
