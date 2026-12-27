# Ordinary Foulkes near the maximal deficit length

[Theorems and proof](Proof.md) · [Group lemma](Exchange.md) · [Exchange operator](Exchange.md#5-the-exchange-operator) · [Examples](Proof.md#5-an-example-for-every-partition-of-the-extra-boxes) · [Internal review](REVIEW.md)

For odd $b>a$ put $d=b-a+1$, $e=\lambda_a$ and $g=\sum_{i<a}(b-\lambda_i)_+$. In the first $a-1$ rows count the positive deficits and excesses from $b+1$ as $\ell$ and $r$ respectively. The distance to maximal deficit length is $D=2g+d-e-\ell$.

* At $D=0$ the finite source multiplicity is given by an exterior power tensored with a Schur module determined by all the boxes beyond the first deficit column.
* At $D\ge0$ a sufficient condition for the ordinary comparison in this draft is $b\ge\ell+\max(r,g)+7D+66d+2\lceil\sqrt g\rceil$.
* The examples allow every partition of the $g$ extra boxes, with source multiplicity one and moved mass approaching $4b/3$ when $d=o(g)$. The [general result](../pencil-lift/Proof.md) still gives $(5/4-\epsilon)b$ for arbitrary labels.

These are research drafts awaiting independent review and formal verification. The unrestricted conjecture remains open in this work.

## Reproduction

Use Python 3.10 or later with assertions enabled. These standard-library checks also use prior routines for [lists](../binary-brackets/budget.py), [mixed weights](../mixed-center/mixed.py), [cycles](../rectangular-labels/cycle.py), [packed weights](../rectangular-labels/packed.py), [partitions](../hook-rank/characters.py), [interpolation](../hook-rank/source.py) and [integer determinants](../hook-rank/target.py).

```sh
set -eo pipefail
for name in sources columns exchange bounds
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

| Check | Recorded output |
|---|---|
| [Source](sources.py) | [100 mixed multiplicities, including 55 outside the hook case, and 18 maximal first degrees](sources.txt) |
| [Columns](columns.py) | [Second derivatives, rank savings and 300 binary transformations](columns.txt) |
| [Exchange](exchange.py) | [Four exact matrices with recovery and three larger polarization counts](exchange.txt) |
| [Bounds](bounds.py) | [18,725 small lists, 700 strip decompositions and 60,000 larger estimates](bounds.txt) |

The checks test separate steps. They do not compute general plethysms at the large widths in the examples.
