# Mixed increments through third part two

Fix all rows except the first and let $D(a,b)$ be the ordinary target multiplicity minus the source multiplicity, with value zero on an illegal partition. The [main draft](Proof.md) and [three-corner argument](ColumnMixed.md) propose
$$
              D(a,b)-D(a,b-1)\ge D(a-1,b)-D(a-1,b-1)\ge0
$$
at every $1\le a<b$ when the third row has size at most two. They extend the [one-two result](../hook-increments/Proof.md) to arbitrary numbers of twos and ones. The argument uses earlier project proofs, including finite results about exterior powers and symmetric shifts.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in column_high column_band band_identities column_weyl
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

Keep the neighboring [hook-increments](../hook-increments/hook_mixed.py) directory in place. The scripts reuse its Gaussian and Weyl routines.

* [column_high.py](column_high.py) supplies the small exterior estimates and tests the mixed Pascal identity.
* [column_band.py](column_band.py) proves the finite signs and the polynomial estimates used in the pair lemma.
* [band_identities.py](band_identities.py) tests intermediate Laurent character identities.
* [column_weyl.py](column_weyl.py) independently computes Schur multiplicities at the four orders through $b=7$ by the Weyl formula. The last two checks are supplementary.
