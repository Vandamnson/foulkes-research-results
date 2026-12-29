# Simultaneous splitting of columns modulo a permutation-invariant ideal

The [proof draft](Proof.md) gives a uniform bound on the number of original columns that must remain intact when many occurrences are assigned to separate columns. The bound depends only on the number of rows and the permutation-invariant ideal. It allows arbitrarily many groups, arbitrary degrees, and cancellations between terms. Section 6 applies it to surviving omission tests of any fixed rank, including an alternative selection argument for the [fourth-part draft](../ternary-bound/Proof.md).

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in pivots occurrence_moves block_ideals
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The first check covers the integer determinant identities and group expansions, including singular pivots. The second compares Hall witnesses with direct divisibility tests for small monomial ideals. The third uses linear algebra over the field with two elements to test whole spaces of polynomials modulo nonmonomial ideals. The checks do not establish the uniform finiteness arguments.
