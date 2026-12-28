# One four followed by twos

The [ordinary proof draft](Proof.md) proves the proposed comparison for every $\lambda=(A,B,4,2^w)$, $w\ge1$, at all $1\le a\le b$. The main [binary comparison](Neighbor.md) pairs two successive numbers of sites. It uses a neighboring exterior-power inequality, the ideal of a rational normal curve and exact calculations of multiplicities on residue classes.

Together with the drafts for [two initial fours](../rank-compensation/Proof.md), [trailing ones](../single-four/Proof.md) and [both threes and twos](../four-twos/Proof.md), this leaves the tails $(4,3^v)$, $v\ge0$, for third part four.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later, assertions enabled, and a C++17 compiler supporting 128-bit integers. The Python checks use the standard library and the neighboring research directories.

```sh
set -eo pipefail
for name in signs identities cycles ordinary
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
bin=$(mktemp -d)
for name in neighbor edges
do
    c++ -std=c++17 -O3 "$name.cpp" -o "$bin/$name"
    "$bin/$name" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [neighbor.cpp](neighbor.cpp) certifies the six small exterior indices in Lemma 1 of the binary comparison.
* [edges.cpp](edges.cpp) proves the four fixed-index inequalities in Lemma 2 there. The cone covering, residue progressions and finite differences are explained in [Section 6](Neighbor.md#6-proof-of-lemma-2).
* [signs.py](signs.py) checks the quintic estimate and the exceptional products. [identities.py](identities.py) reassembles the comparison in the two bases. These use the [binary routines](../four-twos/binary.py) and their [underlying Gaussian operations](../root-contraction/cluster.py).
* [ordinary.py](ordinary.py) uses [ordinary Weyl extraction](../root-contraction/involution.py). [cycles.py](cycles.py) repeats the small ordinary comparisons by [cycle traces](../common-roots/full.py). The formulas are checked separately from the signs of the ordinary differences.

The proof uses earlier results, which have their own reproduction instructions. The short direct ordinary comparisons alone are insufficient for the infinite ranges.
