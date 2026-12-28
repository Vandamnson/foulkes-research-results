# Exterior powers and the ordinary comparison near an even rectangle

The [ordinary result](Proof.md#1-ordinary-comparison) applies to tails near an even width in the explicit range (1), with the width, number of missing rows and gap all allowed to grow. It includes all gaps of at least two and adjacent degrees when the first two rows are unequal. Theorem 2 states the underlying binary module comparison. Theorem 3 gives a classification of the negative multiplicities in the successive exterior differences.

These are proposed proofs. The [internal review](REVIEW.md) discusses the arithmetic and scope. Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Proof and checks

- [Main proof](Proof.md) and [tests on common-root coefficients](layers.py) with [output](layers.txt).
- [Exterior coefficients](Coefficients.md) with [the finite recurrence](finite.py) and [the table](finite.txt) of all losses through dimension 43.
- [Residue and initial checks](small.py) with [output](small.txt) and [polynomial strips](strips.py) with [output](strips.txt).
- [Modified scale calculation](scale.py) and [single-prefix estimate](edge.py) with [scale bounds](scale.txt) and [integral estimates](edge.txt). The [earlier analytic argument](../hook-coefficients/README.md) gives the common estimates.
- [Supplementary direct tests](audit.py) with [output](audit.txt). These also check individual layers by direct tensor multiplicities.

## Reproduction

With Python 3.10 or newer and assertions enabled, from this directory run

```sh
set -eo pipefail
for name in small layers scale edge strips audit finite
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

These commands run the additional tests. The [common-root proof](../common-roots/README.md) and [tableau coefficient estimates](../hook-coefficients/README.md#reproduction) have their own checks.
