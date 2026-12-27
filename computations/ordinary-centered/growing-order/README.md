# Orders of coincidence growing with the width

[Proof](Proof.md) · [Internal review](REVIEW.md)

For the adjacent comparison and last row one, set $g=\sum_{j<a}(a+1-\lambda_j)_+$. This draft proposes that no nonzero kernel vector of the two-operator lift can have order $r\ge3$ if
$$
                         2^{17}(r+g)^4\le a .
$$
The earlier proof for fixed orders gave an onset by a finite determinant algorithm. Here the rank argument allows both parameters to grow, using a weighted coefficient norm. The bound has a large constant. It gives a rank estimate for the chosen lift. The ordinary inequality was already known in a larger asymptotic range of these shapes in this project. The unrestricted conjecture remains open.

## Reproduction

Use Python 3.10 or later with assertions enabled. The checks use only the standard library, with local imports from the preceding paper's [exact test](../fixed-order/direct.py) and [polarized columns](../fixed-order/ranks.py). Run these from this directory in a shell supporting pipefail.

```sh
set -eo pipefail
for name in formal constants
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [Formal moments](formal.py) enforces distinct indices by the Möbius function on set partitions. It compares two evaluations of each of 107 formal columns with the earlier exact operator. It checks recovery on signed combinations and compares the leading and error sizes for individual columns. See the [results](formal.txt).
* [Constants](constants.py) checks the series inequalities and the integer inequalities used in counting labels at the indicated parameters. See the [counts](constants.txt).

The two scripts are checks on a proof by estimates. They do not substitute for a uniform norm bound on linear combinations. Independent review and formal verification are pending.
