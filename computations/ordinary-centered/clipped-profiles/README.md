# A bound above the last threshold in selected determinant products

The [draft](Proof.md) proposes a bound on the count of labels above a prescribed range in certain maximizing profiles at ordinary adjacent failures. With the range through $r+1$, where $r$ is the number of omitted slots, the resulting bound on $N_{r+2}$ applies to all maximizers of (1) for the stated cap choice. A group of determinant factors supplies an additional vanishing condition for an unmarked donor receiving at zero exponent on the new slot.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in profiles coefficients
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The profiles program checks single-level inequalities, deterministic samples of profile changes with separated caps and a grid of exponent budgets. The coefficients program computes signed polarized determinant terms with one pure special input and marked inputs containing a common factor. The tests with one extra exception give examples where the vanishing fails. These programs do not verify the geometric extension arguments or the theorem in unbounded ranks and degrees.
