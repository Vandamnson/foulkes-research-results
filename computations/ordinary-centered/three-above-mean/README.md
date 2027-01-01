# Ordinary Foulkes three boxes above mean two

The [proposed comparison](Proof.md) covers every $1\le a\le b$ when the tail below the two leading rows has $m\ge48$ parts, $2m+3$ boxes and at least twelve ones. The proof uses [the main calculation](PlusThree.md), [the restored coefficient](CapRestore.md) and [the two remaining shapes](Ends.md).

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in exterior_rank marked_string ends
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The [endpoint computation](ends.py) supplies the finite check in [Section 7](Ends.md#7-the-final-pair-endpoint). The [two-map rank check](exterior_rank.py) and the [contraction identities](marked_string.py) supplement the proofs. Run with the repository layout intact and ORDINARY_ROOT unset.

The checks import [the earlier Koszul routines](../two-above-mean/omega.py), [character operations](../root-contraction/cluster.py), [Gaussian products](../odd-exterior/gaussian.py), [profiles](../first-site/profiles.py), [bounds](../first-site/bounds.py), [partial fractions](../hook-coefficients/narrow.py), [pair certificates](../all-occupied/ranges.py) and [Pascal tests](../all-occupied/exceptions.py).
