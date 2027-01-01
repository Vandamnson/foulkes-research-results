# The symmetry condition at two marked sites

The [restriction theorem](Proof.md) describes the increment of $[s_{(A,B,\nu)}]h_a[h_b]$ when $b$ increases by one at fixed $(B,\nu)$. Removing a marked site gives a polynomial on $a-1$ sites. The test for extending it back includes a degree condition, a pole condition and evenness under a reflection exchanging two sites.

At $B+\nu_1=2b$ only the reflection can impose a condition on the quotient. For $B>b$ its cost is zero if $\nu_1$ is even and one precisely specified centered multiplicity if $\nu_1$ is odd. For $B=b$ a separate alternating calculation handles arbitrary ties, including a correction for a single column. [Section 5](Proof.md#5-the-gap-correction-and-the-entire-row-b-equal-to-b) gives the lift correction at every first gap. The [last section](Proof.md#6-a-dimension-obstruction-on-the-other-side) rules out a proposed surjection in the opposite orientation.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in boundary row glue obstruction
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [Boundary](boundary.txt) compares the parity formula from symmetric-group characters with plethysm by [the Newton recurrence](../linear-output/characters.py). [Row and gap](row.txt) includes the cases of short first-row separation.
* [Extension equations](glue.txt) takes ranks directly on the symmetrized monomial basis, using the [integer elimination](../averaged-pairs/flags.py) and its [orbit helper](../sum-bound/characters.py).
* [Obstruction](obstruction.txt) computes four pairs of increments and Pieri sums.
