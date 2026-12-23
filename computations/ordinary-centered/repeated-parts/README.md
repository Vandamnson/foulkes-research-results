# Repeated parts and the distance from a Foulkes rectangle

[Mathematical draft](Window.md) · [Change of pivots](Window.md#3-choosing-the-pivot-columns-after-restricting) · [Repeated splitting](Window.md#6-splitting-off-a-repeated-part) · [First-row estimate](Window.md#8-a-first-row-estimate-in-exterior-powers) · [Internal review](REVIEW.md)

Research draft of 23 December 2026, developed with OpenAI Codex. The byline is blank for review. The results and the underlying project drafts await independent review and formal verification.

For $1\le a<b$, write $q=b-a$. Pad $\lambda\vdash ab$ to $a$ rows, taking the case with at most $a$ rows. Let $M=\sum_i(\lambda_i-b)_+$ count the boxes moved from $(b^a)$. The proposed conclusion is the **ordinary** comparison
$$
                      [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].
$$
[Theorem 1](Window.md#1-a-linear-increment-at-fixed-gap) gives finite sufficient bounds at both parities. In particular it proposes the comparison

* at $q=1$ if $M\le b+K$ and $b\ge749+264K$ with $K\ge0$ integral,
* at any fixed $q\ge1$ for $M\le b+b/(1000q)$ and sufficiently large $b$,
* uniformly for $M\le b+e^{-290}b/\log b$ and sufficiently large $b$, using the [earlier order bound](../orbit-orders/Orders.md#1-two-bounds).

The last constant is very small and the onset is implicit. For even $b$ the [previous rectangle estimate](../rectangle-window/Comparison.md#1-how-far-the-boxes-move) allowed an increment on the scale of $\sqrt b$ at fixed gap. Its [odd case](../rectangle-window/Comparison.md#12-a-linear-allowance-at-fixed-gap-for-odd-width) already permitted a linear increment for fixed gap. The present odd argument improves the dependence on a growing gap. The [example](Window.md#11-an-example-and-the-remaining-gap) uses a previously known family with a larger number of short rows. The numerical thresholds are sufficient conditions. Two empty rows are outside this range. The unrestricted conjecture remains open in this work.

## Reproduction

The checks use Python 3.13.5 with SymPy 1.14.0. Run the following in this directory with assertions enabled.

```sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in pivots blocks split width bounds
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
```

| Check | What is tested |
|---|---|
| [Pivots](pivots.py) · [log](pivots.txt) | Orders of restricted derivatives and regular coordinate changes on seven actual relations |
| [Blocks](blocks.py) · [log](blocks.txt) | Initial coefficients for dimensions 2 through 14 and the pairing with two simultaneous marks |
| [Splitting](split.py) · [log](split.txt) | Exchange eigenvectors, exact ranks, successive splittings and failures at equality |
| [Widths](width.py) · [log](width.txt) | Wedge moments, translations and the projection on three spaces of matrix coefficients |
| [Bounds](bounds.py) · [log](bounds.txt) | Endpoints of the finite estimates, collisions in the counting step and the example sizes |

The computations test individual arguments. They are not a verification of the proposed theorem for arbitrary parameters.
