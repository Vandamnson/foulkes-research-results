# The adjacent transfer at odd width

The [research draft](Proof.md) proposes that at odd $b=a+1$ the averaged transfer taking one letter from every old slot to a new slot is injective whenever $\lambda_{a-1}\ge17$. This includes diagrams with $\lambda_a=0$. The corresponding assertion at even width fails by [the adjacent counterexample for this transfer](../adjacent-kernel/Proof.md).

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in marks cofactors maximal coefficients exterior compression
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

- [Binary marks](marks.py) expands the cubic and the four subsequent tests on every possible receiver class. See the [surviving counts](marks.txt).
- [Cofactors](cofactors.py) tests all four signed products in Section 2 at [two matrix sizes](cofactors.txt).
- [Maximal supports](maximal.py) verifies the Section 3 inequalities, mark exclusions and transfer order at the [smallest admissible width](maximal.txt).
- [Coefficients](coefficients.py) expands representatives before averaging over the quadratic labels in Sections 6–7 and verifies the [coefficient sums](coefficients.txt).
- [Exterior transfers](exterior.py) checks the nonzero specializations in Section 5 and the [vanishing sums](exterior.txt) in Section 7 by direct binary differentiation.
- [Compression](compression.py) tests the normalized partial traces and the [binary inverse identity](compression.txt).

These finite calculations check parts of the proof. None is an exhaustive computation of the original transfer for general width.
