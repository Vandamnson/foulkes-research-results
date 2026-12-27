# How the cubic equation excludes a first derivative

[Proof](Proof.md) · [Internal review](REVIEW.md)

For the two-operator lift at $b=a+1$ and last row one, write $g=\sum_{j<a}(a+1-\lambda_j)_+$. The proposed theorem forces the whole kernel to vanish to at least order five at a pair whenever $a\ge7$ and $g\le1$. More generally the order is at least $R+2$ for any odd $R\ge3$ satisfying $2^{17}(R+g)^4\le a$.

The first derivative test alone misses a residual determinant component. Restricting the next equation to a hyperplane forces a symmetry that is incompatible with a nonzero first derivative in that component. This removes the order-one exception from the preceding uniform rank estimate. The result leaves higher orders and the unrestricted conjecture open.

## Reproduction

Run with Python 3.10 or later and assertions enabled in this directory in a shell supporting pipefail. The tests use the standard library and import the [moment expansion](../growing-order/formal.py), [direct determinants](../fixed-order/direct.py) and [partitions](../fixed-order/ranks.py) from the preceding checks.

```sh
set -eo pipefail
for name in coefficients collision
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [Coefficients](coefficients.py) checks the first-order and cubic coefficients, including all five multilinear columns for the cubic calculation. See the [values](coefficients.txt).
* [Collision](collision.py) constructs actual alternating determinants of powers. For two frames at each of $a=5,6,7$ it extracts the old-slot and swapped coefficients by univariate interpolation and compares them with the expressions in (8) and the following expansion. See the [counts](collision.txt).

These checks support the identities used in the proof. Independent mathematical review and formal verification are pending.
