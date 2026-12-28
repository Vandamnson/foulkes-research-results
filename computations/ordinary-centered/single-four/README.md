# One four and a positive number of ones

The [proof draft](Proof.md) gives the characteristic-zero ordinary Foulkes inequalities for $\lambda=(A,B,4,3^v,2^w,1^f)$ with $f\ge1$, at every gap. Together with the [comparison for two initial fours](../rank-compensation/Proof.md) this leaves the tails $(4,3^v,2^w)$ at third part four in this approach.

A determinant square multiplied by a centered linear expression supplies a highest vector. Its restriction to the union of coordinate divisors has an explicit primitive. This verifies the transition from degree two to three in the shear complex. The calculation at the first possible number of sites also works in a family without ones.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later, assertions enabled. The Python checks use the standard library and the neighboring research directories.

```sh
set -eo pipefail
for name in centered first layers mixed occupied short
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [centered.py](centered.py) tests a leading-row occurrence threshold by transposing the tail and extracting its Weyl coefficient.
* [first.py](first.py) checks both first-site formulas by ordinary plethysm calculation.
* [layers.py](layers.py) tests the finite ranges of the small exterior estimates and the exceptional pair of orders.
* [mixed.py](mixed.py) uses the [rank test](../rank-compensation/rank.py) and [scalar calculation](../rank-compensation/edge.py) for the remaining tails with one two.
* [occupied.py](occupied.py) starts with ordinary coefficients, inverts the pure-site expansion, subtracts the predicted relation term and checks the free coefficients, including their final degree.
* [short.py](short.py) checks the twist-one coefficient at the first three offsets by direct calculation and a rational generating function on arithmetic progressions.

The ordinary extraction uses the [transposed calculation](../root-contraction/involution.py) and the [binary character routines](../root-contraction/cluster.py).
