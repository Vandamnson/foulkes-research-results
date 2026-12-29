# Many labels of degree at least three in ternary products

This [draft](Proof.md) studies ordinary adjacent failures with $e_a(\lambda)>2k$, where $e_a$ counts the parts outside a most frequent row length. It proposes that if a ternary omission product of sufficiently large order $k$ is nonzero, another of the same order has arbitrarily many distinct labels of degree at least three. The threshold on $k$ depends on the number requested.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in floor escaping cancellation
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The checks cover the five choices of marks above a fixed lower bound on the repeated count, the three choices when its offset tends to minus infinity, and the final cancellation and interlacing bounds. They test finite ranges of the proof and do not replace the coefficient-extension, subsequence or representation-theoretic arguments.
