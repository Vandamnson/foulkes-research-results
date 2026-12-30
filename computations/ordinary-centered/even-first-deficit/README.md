# Even height at the first deficit in the tail bound

The [main argument](Proof.md) proposes the ordinary comparison whenever $b>a$ with $a$ even, the partition has exactly $a$ parts, $s=\lambda_2-a\ge3$, and $P+s\le a+1$ with $P=\sum_{i=2}^a(\lambda_i-a)_+$. The preceding bound was $P+s\le a$. The equality $P+s=a+1$ requires both a positive-surplus calculation and a comparison at zero surplus.

* [Positive](Positive.md) treats the kernel of the skew equations and separates the resulting vectors by site degree.
* [Support](Support.md) proves a capped repeated-site property using nested Specht projections.
* [Three](Three.md) constructs tests in the dual at three added sites.
* [Mixed](Mixed.md) treats small numbers of extra letters by comparing two mixed character models.
* [Finite](Finite.md) gives the formulas used for the finite residual comparisons.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in structure small large
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The first check verifies the Pfaffian and derivative calculations at small sizes, the parameter inequalities through $a=150$ and 92,910 instances of the trace pairing with rational coefficients. See [structure.py](structure.py) and [its log](structure.txt).

The [small](small.py) and [large](large.py) comparisons import the earlier [recurrence](../centered-coefficients/boundary.py) using its relative repository path. Keep these directories together. The [first log](small.txt) covers 173 tails, including two exceptions to the comparison with $J_1$ at $L=0$. The [second log](large.txt) covers 3,565 tails, printing individual comparisons only when the source bound is positive. Both use assertions. The larger run can take several minutes and caches intermediate Schur coefficients. These finite calculations only settle the ranges specified in the proof.
