# Singletons in balanced products of determinants

The [draft](Proof.md) rules out arbitrarily many disjoint groups of $k$ factors on $k$ omitted labels with at least one label used once in each group. This is a necessary condition on a failure of the ordinary comparison for adjacent powers. The result is uniform in the group sizes and degrees at fixed omission rank $r\ge2$.

After a bounded initial product, every further nonzero test on fresh labels admits distinct representatives, and each subcollection using exactly as many labels as factors has minimum degree at least two. The [squarefree-row restriction](../squarefree-descent/Proof.md) holds on the same remaining labels. The proof uses four singleton factors and the [bounded coefficient result](../bounded-pieri/Proof.md), including its odd exactness assertion.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in arms transfers
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

[Arms](arms.py) enumerates choices in the four special factors and in small surrounding groups through rank five. The surrounding determinant words test exclusion of wrong choices, without testing the separate large-degree surjectivity assertion. The [counts](arms.txt) distinguish loss of support from failure of distinct representatives.

[Transfers](transfers.py) verifies the linear system for sums missing one term and computes the compressed transfer directly on small powers of determinants, using the factorial inner product. See [the exact output](transfers.txt).
