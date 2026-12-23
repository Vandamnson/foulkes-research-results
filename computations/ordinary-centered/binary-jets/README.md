# Comparing rectangles by marked part sizes

[Proof](Jets.md) · [Scope and internal review](REVIEW.md) · [Single threshold at one](../binary-tableaux/README.md) · [Interaction example](../binary-interaction/README.md)

The [main theorem](Jets.md#1-the-comparison) gives a sharp cutoff for comparing two weighted partition counts. It also compares the individual layers of new diagrams. The [application](Jets.md#5-the-alternating-sums-in-the-ordinary-comparison) proves the sign required for a family of alternating sums with the first allowed power shifted. Identifying all simultaneous shear corrections with such sums remains open.

## Reproduction

Use Python 3.9 or later from this directory in the checkout, without optimization. Only the standard library and adjacent project files are needed.

```sh
set -eo pipefail
for name in threshold pairing layers
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
shasum -a 256 -c SHA256SUMS
```

* [threshold.py](threshold.py) checks the adjacent comparison for $1\le H<W\le24$ in the convention $(H,W-1)$ versus $(H-1,W)$. It compares with [standard tableaux](../binary-tableaux/corners.py) at $k=1$ and with explicit partitions through $W=8$. [Output](threshold.txt).
* [pairing.py](pairing.py) checks the recurrence and the formula after reversal. It checks the sign of every individual shifted Gaussian difference before multiplying by the common factor. [Output](pairing.txt).
* [layers.py](layers.py) compares the coefficientwise sign, the first negative coefficient when applicable, and the exact layer formulas for gaps from one through five. It independently enumerates pairs of layers for small rectangles. [Output](layers.txt).

Gaussian coefficients and polynomial multiplication use [cluster.py](../common-roots/cluster.py). The checks are finite. The proofs are mathematical drafts awaiting independent review.
