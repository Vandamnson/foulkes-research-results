# Paired occurrences and growth of the number of high degrees

The [draft](Proof.md) takes the [rank-three reduction](../ternary-tetrahedron/Proof.md) one step further. If arbitrary balanced groups can repeat at adjacent ordinary failures, then the pattern
$$
                   [123][124][134][234]\,[567]^2[589]^2
$$
can repeat on disjoint sets. One part of the argument is an elementary quadratic interpolation identity in any fixed rank. It can replace pairs of occurrences at many selected labels simultaneously even when they share brackets.

The other part strengthens the [marked receiver argument](../receiver-jets/Proof.md) in every rank $r\ge2$ with a repeating regular product. Each step adds at least one label of degree at least $r+1$ and increases the excess of labels over factors by at most one.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in interpolation degrees
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

[Interpolation](interpolation.py) checks the signed identity on all coordinate quadratics at integer frames in ranks two through seven, and tests a second substitution at a label shared by both initial factors. See [its output](interpolation.txt).

[Degrees](degrees.py) enumerates receiver and mark counts on model degree lists of ranks two through six. It verifies both support counts, the growth bound and the strict transfer order. See [its output](degrees.txt). These examples test the arithmetic of the five coefficient conditions, assuming the simultaneous coefficient theorem in its stated large-size range.
