# A quadratic bound for orders of coincidence in the adjacent lift

[Proof](Proof.md) · [Internal review](REVIEW.md)

At $b=a+1$ and $\lambda_a=1$, let $g=\sum_{j<a}(a+1-\lambda_j)_+$. For an odd integer $R\ge3$, the proposed bound
$$
                      a\ge8192(R+g)^2
$$
forces every kernel vector of the two-operator lift to vanish to at least order $R+2$ at a pair of coinciding arguments. This allows $R+g$ to grow on the scale of $\sqrt a$. The proof separates first moments from higher moments and uses the degree of the donor in a recovery formula.

This concerns the rank of a particular map. The ordinary comparison on these shapes was already covered asymptotically in this project. The high orders and the unrestricted conjecture remain open. The earlier small-width result still gives order at least five for $g\le1$ and $a\ge7$.

## Reproduction

Use Python 3.10 or later with assertions enabled. The checks use the standard library and import the preceding [formal expansion](../growing-order/formal.py), [determinant utilities](../fixed-order/direct.py) and [set partitions](../fixed-order/ranks.py). Run these in this directory in a shell supporting pipefail.

```sh
set -eo pipefail
for name in weights counts
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [Weighted matrices](weights.py) checks the left inverse, the weighted norm of that inverse, the error and their composition in 21 spaces with 250 input columns altogether. It uses multilinear vector labels, with one auxiliary coordinate when the auxiliary degree is positive. See [sizes and bounds](weights.txt). The printed error is rounded upward in units of $10^{-8}$.
* [Counting estimates](counts.py) checks the combinatorial majorants and the final rational inequalities. Its donor lists include all sizes at least two with total at most each listed parameter. See [values](counts.txt).

The scripts check examples and estimates in the argument. Independent mathematical review and formal verification are pending.
