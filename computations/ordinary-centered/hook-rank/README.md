# A rank saving for a hook in the ordinary Foulkes comparison

[Proof and statement](Proof.md) · [Exact source](Proof.md#2-the-exact-source) · [Target recovery](Proof.md#recovery-after-division) · [Examples](Proof.md#5-moving-a-third-of-a-second-row) · [Internal review](REVIEW.md)

At odd width $b>a$ put $d=b-a+1$. Let $g$ count boxes missing from $b$ in the first $a-1$ rows. This draft treats the specific hook of deficits from $b+1$ in [equation (1)](Proof.md#1-the-statement), with length $\ell$, and an excess label of length $r$. It gives an exact source formula at every legal width and the ordinary comparison for $b\ge\ell+r+64d$. A subfamily with source multiplicity one approaches moved mass $4b/3$. The [general comparison](../pencil-lift/Proof.md) remains at $(5/4-\epsilon)b$ asymptotically for arbitrary labels. The unrestricted conjecture remains open in this work.

## Reproduction

Use Python 3.10 or later with assertions enabled. The checks use only the standard library and the earlier [mixed calculation](../mixed-center/mixed.py), [cycle recursion](../rectangular-labels/cycle.py) and [packed weights](../rectangular-labels/packed.py).

```sh
set -eo pipefail
for name in characters source target widths
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

| Program | Recorded checks |
|---|---|
| [Characters](characters.py) | [35 mixed calculations against the exterior expression, including three direct plethysm pairs](characters.txt) |
| [Source](source.py) | [Derivatives and exact divisibility at 15 specializations](source.txt) |
| [Target](target.py) | [Twelve determinant orders and 1,640 polarization factors](target.txt) |
| [Widths](widths.py) | [435,730 parameter checks and six example sizes](widths.txt) |

These are tests of individual claims and specializations. The mathematical argument and its dependencies await independent review and formal verification.
