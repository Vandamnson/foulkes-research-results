# Odd-gap transfers from skew matrices and invariant four-forms

The [draft](Proof.md) constructs two equivariant transfers for odd gaps. A nondegenerate invariant four-form on the exterior square handles exterior index two, at every odd gap of at least three. A skew matrix with an external binary factor handles index one.

In ordinary characteristic-zero Foulkes these give the comparison for $\lambda_3\le2$ and $\ell(\lambda)\ge a-3$ at every gap. They also lower the required tail size from $a$ to $a-2$ in the [width and top-pair comparison](../two-column-splitting/Proof.md#1-two-results). See the [internal review](REVIEW.md). Independent review is pending. The unrestricted ordinary conjecture remains open.

## Reproduction

Use Python 3.10 or later from this directory in the repository with assertions enabled. No external packages are required.

```
set -eo pipefail
for name in pencils trace ordinary
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
shasum -a 256 -c SHA256SUMS
```

- [pencils.py](pencils.py) builds the partial-transpose differences and a family of invariant four-forms. It checks ranks modulo a prime using [the earlier elimination routine](../even-gap-transfer/transfer.py). The [output](pencils.txt) includes the zero form in dimension five.
- [trace.py](trace.py) checks the polynomial evaluation in (6) and the four-form pairings by exact transvection. Three instances require the second evaluation. See [trace.txt](trace.txt).
- [ordinary.py](ordinary.py) checks both directions of the comparison at several twists. It tests the hook transposition, the scalar obstruction and the ordinary inequalities, with 128 comparisons through [transverse involution](../root-contraction/involution.py). See [ordinary.txt](ordinary.txt). The positive expansion and binary routines are imported through [splitting.py](../two-column-splitting/splitting.py).
