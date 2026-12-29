# Largest column degrees in surviving determinant products

The [proof](Proof.md) proposes an additive $O(1)$ formula, uniform in both the order $k$ and the budget $j\ge r$, for the largest possible sum of the $j$ highest column degrees. Each of finitely many quotient tests contributes a concave piecewise linear function after removing directions that can be used in every determinant. The maximum over the tests can fail to be concave.

The draft also identifies the exact limiting mass available at growing sublinear degree thresholds near the optimum. A separate argument with compound minors gives an exact maximizer at each sufficiently large order whose degrees are all permanent or bounded. These statements concern arbitrary permutation-invariant ideals at fixed rank. The application to adjacent Foulkes transfers needs further input.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in residual marked
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* `residual.py` enumerates partitions of coordinate degrees in rank three for four one-column quotients, orders one through thirteen, and every relevant budget. It also checks the slope increase for the intersection in Section 8.
* `marked.py` tests the signs in the compound identity in ranks one through five on integer matrices, including overlaps. It then tests exact normalization in the column quotient $\mathbb Q[x,y,z]/(xz,yz,z^3)$ by enumerating possible sets of labels assigned to the $z$ coordinate. Both scripts are finite checks of examples.
