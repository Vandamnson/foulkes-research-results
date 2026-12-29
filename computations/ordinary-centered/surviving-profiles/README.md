# Degree profiles of surviving products of determinants

The [proof draft](Proof.md) proposes a finite description of the possible numbers of labels above each of finitely many degree thresholds. After an initial optimization, one additional finite weighted sum can bound the number of labels above a fixed degree. A separate example shows why a direct sum-of-squares rule can fail for abstract ideals. The argument applies to surviving products of omission operators at any fixed rank.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in intervals progressions concentration
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The checks cover degree transfers and finite cutoffs, exact optimization over example translated monoids, and signed coefficients of the counterexample determinants. The last example concerns a permutation-invariant ideal with no known realization by a failure of the ordinary comparison.
