# A necessary pure-power direction for adjacent failures

The [proof](Proof.md) proposes a new restriction on a hypothetical sequence of adjacent ordinary Foulkes failures. For any fixed omission rank admitting arbitrarily long surviving products, at least one quotient test attaining the optimum at parameter one has a nonzero ordinary vector whose every power is allowed. Equivalently there are arbitrarily high fixed degree thresholds with a positive density of labels reaching them at arbitrarily small fixed relative losses in the sum of the largest degrees. The density may depend on the loss and the threshold.

The proof combines sequential maximization of capped counts with a simultaneous coefficient calculation. It uses the [largest-degree formula](../top-degrees/Proof.md) and the earlier [triple-occurrence argument](../threefold-threshold/Proof.md).

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in arithmetic selection
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The arithmetic check enumerates the inequalities at different receiver types and the exceptional exterior tie. Some formally enumerated input tuples need not be realizable. The selection check uses four model rank-three quotients, covering stopping degrees zero through three. Neither finite test verifies the general asymptotic or geometric arguments.
