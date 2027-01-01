# The adjacent comparison with bottom pair (3,1) at odd order

The [proposed theorem](Proof.md) adds $(\lambda_{n-1},\lambda_n)=(3,1)$ at every odd $n\ge5$ in the ordinary comparison at $n,n+1$. It uses a [two-edge relation](Path.md) and a [binary calculation](Binary.md).

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in path_signs derivatives
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [The two-edge check](path_signs.py) uses the [generic powers calculation](../adjacent-cofactors/minor_signs.py). That import first repeats its original tests. The additional checks use all 220 ordered pairs of distinct old slots at $n=5,\ldots,9$, evaluating the differential identity, its unswapped term and the exchange character of the lower-order map. See the [sign transcript](path_signs.txt).
* [The derivative check](derivatives.py) uses truncated Taylor arithmetic to differentiate the highest vector before simplification. It compares the two sums for all $s=0,\ldots,n$ at $n=5,7,9,11$. The [transcript](derivatives.txt) also gives the six signed endpoint differences.
