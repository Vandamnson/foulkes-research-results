# A bounded excess of labels in the adjacent transfer

The [proof](Proof.md) studies a hypothetical sequence of ordinary failures at $b=a+1$ with a repeating regular determinant product. It gives arbitrarily many labels of degree above the rank, with at most $1,2,4,7$ more labels than factors in ranks $2,3,4,5$ respectively. A separate argument gives a linear estimate for every fixed rank. Neither conclusion assumes a bound on the degrees produced.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in transitions estimates
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The [count enumeration](transitions.py) closes the finite set of possible donor states. The [second implementation](estimates.py) uses individually labeled selections and compares every outgoing edge with the count enumeration. The last check tests the arithmetic of the general bound on finite ranges. The representation-theoretic and persistence arguments require the written proof.
