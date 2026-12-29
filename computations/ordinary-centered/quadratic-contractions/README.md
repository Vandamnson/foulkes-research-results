# Paired determinant tests in every rank at least three

The [draft](Proof.md) replaces repeated occurrences of selected labels by pairs of identical determinant factors using fresh private labels. The identity works in each rank $r\ge3$ with any sufficiently large supply of balanced products, up to products from the squarefree kernel. It extends the [explicit frame formula](../paired-positions/Proof.md#2-interpolation-on-a-frame).

At hypothetical adjacent ordinary failures the [squarefree-row theorem](../squarefree-descent/Proof.md) excludes the error terms. Whenever a fixed balanced pattern repeats on disjoint labels one can require repeated groups of degree $r+1$ at a single central label in each group, with all other labels in its brackets private to their own pair or single factor. This is a conditional restriction in all fixed ranks $r\ge3$.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in ranks adjugates
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

[Ranks](ranks.py) exhausts short equal-weight lists of monomial tensors satisfying the diagonal minimum equations. It computes the determinant polynomial on the support of the space of quadratic contractions. See [the counts](ranks.txt).

[Adjugates](adjugates.py) checks the block formula and the full span of the quadratics at explicit integer matrices. It also polarizes random finite examples by inclusion-exclusion and compares with squared brackets. See [the results](adjugates.txt). The tests include the rank loss for a one-dimensional complementary space. They do not prove the geometric quotient or polarization arguments.
