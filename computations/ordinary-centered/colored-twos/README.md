# A fixed fraction of a second row at even width

[Proof](Labels.md) · [Projection of the labels](Labels.md#3-a-set-of-monomials-for-the-labels) · [Splitting the large parts](Labels.md#5-splitting-a-concentrated-profile) · [Positive example](Labels.md#8-equal-donors-with-positive-source) · [Internal review](REVIEW.md)

Research draft of 23 December 2026, developed with OpenAI Codex. The byline is blank for review. Independent review and formal verification are pending.

For $\lambda\vdash ab$ with at most $a$ rows let $M=\sum_i(\lambda_i-b)_+$, the number of boxes moved from $(b^a)$. Emptying one row costs $b$. The [proposed comparison](Labels.md#1-a-fixed-fraction-of-a-second-row) is
$$
         M\le(1+10^{-9})b
          \quad\Longrightarrow\quad [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]
$$
for **even** $b$ in either of the following ranges.

* Theorem 1 takes $10^4\le b-a\le b^{1/100}$.
* Corollary 2 takes $1\le a\le b$ and $b\ge\exp(30000)$, using the [previous rectangle estimate](../repeated-parts/Window.md) and the [order bound](../orbit-orders/Orders.md). The cutoff is explicit and impractically large.

The earlier estimate already allowed a fixed fraction depending on the gap. The main change here is that the fraction for even widths is independent of the gap. When several large parts split into many twos, their frequencies in an auxiliary alphabet record which pieces belong together. The proof needs a simultaneous projection bound and two separate averages in the shear test.

The odd-width analogue of (2) and the full ordinary conjecture remain open in this work.

## Reproduction

Run in this directory with assertions enabled. The checks used Python 3.13.5 and SymPy 1.14.0.

```sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in codes projection sizes pairing
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
```

| Check | Evidence |
|---|---|
| [Walsh labels](codes.py) · [output](codes.txt) | Distances in deterministic samples, moment bounds and an ambiguity when frequencies coincide |
| [Exact averaging](projection.py) · [output](projection.txt) | Two small spaces recover all 10 and 28 dimensions after labelling and compact averaging |
| [Splitting](sizes.py) · [output](sizes.txt) | Size inequalities, construction and decoding of the splits, and parameters of the equal-part example |
| [Determinants](pairing.py) · [output](pairing.txt) | The initial coefficient and the effect of averaging occupied and empty sites separately |

These checks address specific steps of the proof. Their limitations and the dependence on earlier drafts are recorded in the [review](REVIEW.md).
