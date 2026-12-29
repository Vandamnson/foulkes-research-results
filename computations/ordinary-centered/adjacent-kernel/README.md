# A near-rectangular kernel of the adjacent transfer

The [proof](Proof.md) gives a kernel on $(2b,b^{a-2},0)$ for every odd $a\ge3$, $b=a+1$. It determines precisely which products with one fixed determinant factor vanish when the number of distinguished slots is at most the determinant size. It also gives a product criterion and four binary examples. These statements concern a particular equivariant map. The [ordinary comparison](../one-deficit/Comparison.md) holds on this family by an earlier draft.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in adjacent binary
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

[adjacent.py](adjacent.py) expands directional derivatives by exact coefficient extraction over determinant copies, using the actual orders of the columns. The [integer output](adjacent.txt) checks two inputs each at $a=3,5,7$ and a nonvanishing gap-two control at $(4,6)$. [binary.py](binary.py) counts weights as multisets and reproduces the [five multiplicity pairs](binary.txt).
