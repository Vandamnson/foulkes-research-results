# Coordinate transfer before interpolation

The [proposed proof](Proof.md) gives the ordinary comparison for all $b\ge a\ge524289$ and every height under
$$
      2\lambda_3\le a-1,\qquad 17\lambda_2+18\lambda_3\le35a-1 .
$$
It also gives a criterion using the total size from the third row on, and a stronger linear inequality for smaller third rows in Section 6. The key operation moves degree out of an extra coordinate along one marked line. The transfer retains enough information for cubic interpolation on the quotient by a support filtration. The [matching lemma](Matching.md) supplies space for the retained degrees.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in criterion matching interpolate transfer
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [criterion.py](criterion.py) tests integer boundaries, including full grids, the additional consequence in Section 6 and the propagation inequalities.
* [matching.py](matching.py) tests the count in the matching lemma and decodes selected edges.
* [interpolate.py](interpolate.py) gives rank witnesses modulo 1009 for the scalar and extra-column substitution. Full column rank in these tests also holds in characteristic zero by the nonzero minors.
* [transfer.py](transfer.py) uses [the minor routines](../growing-row-sum/growing_restriction.py) for exact rational elimination with all anchors, including two examples where passing to the quotient produces a kernel.

The last two tests isolate the two maps in small examples. Their sizes are below the numerical hypotheses for combining them in the comparison.
