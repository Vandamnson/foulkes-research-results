# The adjacent transfer at a final part of one

The [draft](Proof.md) proposes injectivity of the one-letter transfer on $(2b-1,b^{a-2},1)$ for every even $b=a+1\ge4$. With the [four-slot argument](../four-slot-transfer/Four.md) and the [exchange correction](../adjacent-casimir/Proof.md), a single corrected transfer then works simultaneously when any number of boxes move from the last row of the $a$ by $b$ rectangle into the first row. This concerns a map on these types. The ordinary comparison for them was [proved earlier in this project](../one-deficit/Comparison.md).

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in marked plane triangle directions
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

- [Marked certificate](marked.py) uses the sibling [planar kernel certificate](../planar-kernel/certificate.py) and an extra equation at seven. Its [ranks](marked.txt) are used in Section 6.
- [Plane](plane.py) independently compares the two substitutions in Sections 2 and 3 and computes [nonzero integer determinants](plane.txt) through $b=10$.
- [Triangle](triangle.py) compares the marked identity at three centers against a [direct expansion](triangle.txt) for 49 leaf counts.
- [Two directions](directions.py) evaluates the Section 7 specializations through $b=12$, using the direct substitution routine from plane.py. The [outputs](directions.txt) check the special coincidence at $b=6$ too.
