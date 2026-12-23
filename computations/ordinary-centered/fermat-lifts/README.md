# A linear deviation bound for several short rows

[Proof](Fermat.md) · [Fermat evaluation](Fermat.md#2-prescribing-values-at-a-sum-of-powers) · [Lifting](Fermat.md#5-lifting-with-a-bounded-number-of-extra-sites-per-letter) · [Trace estimate](Fermat.md#6-controlling-spread-before-evaluation) · [Examples and overlap](Fermat.md#8-two-positive-source-families-and-the-earlier-variation-criterion) · [Internal review](REVIEW.md)

Research draft of 23 December 2026, developed with OpenAI Codex. The byline is blank for review. Independent mathematical review and formal verification are pending.

For $2\le s\le a<b$ and $\lambda\vdash ab$ of length at most $a$, append zeros to length $a$. Put
$$
  S=[s_\lambda]h_a[h_b],\quad T=[s_\lambda]h_b[h_a],\quad
  g_j=\binom{2j-1}j,\quad d=s+b-a,\quad
  w=\sum_{i\le a-s}|\lambda_i-(b+s)|.
$$
The [proposed uniform bound](Fermat.md#1-a-fixed-fraction-independent-of-the-number-of-short-rows) is
$$
         b\ge e^{1200},\qquad g_s\le .9 b,\qquad w\le10^{-7}b
                              \quad\Longrightarrow\quad S\le T .
$$
In particular this covers $4^s\le b$. The coefficient of $b$ in the deviation allowance is independent of $s$ and the gap. At small gaps and odd $b+s$ the source vanishes under these hypotheses. The [finite theorem](Fermat.md#7-finishing-the-comparison) gives $T\ge (1+b/g_d)^{g_d/4}S$ at even $b+s$ if $d\ge128$, $b\ge10^8d^4$, $g_s\le b$ and $w\le10^{-5}b$.

The main construction evaluates polynomials on a sum of powers. Determinants force a common labeling of the rows in many copies of that sum. This gives polynomial covariants of degree $2D+4j^4$ for a weight bound $D$ in rank $j$. A separate construction lets many tail letters share determinants. We estimate the rank retained after a cutoff on highest weights by computing the mean Casimir on a subspace that need not itself be invariant.

The [examples](Fermat.md#8-two-positive-source-families-and-the-earlier-variation-criterion) have $s$ empty rows, $S>0$ and $w/b\to2\cdot10^{-8}$. At $b=4^{s^2}$ they have variation $o(\log b)$. In contrast, the examples in the [fourth-root draft](../exterior-ground/Exterior.md#7-a-family-with-many-empty-rows) also follow qualitatively for sufficiently large parameters from the [earlier variation criterion](../logarithmic-bound/Comparison.md). The fourth-root draft gives explicit estimates and allows more short rows with a smaller deviation. All these results concern families of partitions. The unrestricted conjecture remains open.

## Reproduction

The checks used Python 3.13.5 and SymPy 1.14.0. In this directory with assertions enabled run

~~~sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in labels jets corrections traces bounds
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

| Calculation | Scope |
|---|---|
| [Determinants](labels.py) · [output](labels.txt) | Assignment constraints, position counts, permutation signs and paired blocks at the Fermat form |
| [Normal equations](jets.py) · [output](jets.txt) | Catalecticant determinants, exact derivatives, path automorphisms and congruences |
| [Differential equations](corrections.py) · [output](corrections.txt) | Coefficientwise checks of the contraction and shear equations, with an isolated odd block as a negative test |
| [Traces](traces.py) · [output](traces.txt) | Adjoint spaces and Casimir means for the exceptional leading maps on one and two sites |
| [Constants](bounds.py) · [output](bounds.txt) | Endpoint estimates, finite degree bounds and two positive-source families |

See the [review](REVIEW.md) for the limits of each calculation.
