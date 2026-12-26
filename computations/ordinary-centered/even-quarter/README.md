# A quarter of a second row at even widths

[Proof](Proof.md) · [Four determinant tensors](Core.md) · [Examples](Proof.md#6-two-families-at-the-limiting-ratio) · [Internal review](REVIEW.md)

For even $b>a$ and each fixed $\epsilon>0$ this draft proves the ordinary characteristic-zero Foulkes comparison for all sufficiently large $b$, uniformly in $a$, when at most $(5/4-\epsilon)b$ boxes have moved from $(b^a)$. The unrestricted conjecture remains open in this work. The argument and its dependencies await independent review and formal verification.

Let $q=b-a$, $d=q+1$, $M$ be the number of moved boxes, and $g$ the total deficit from $b$ above the last row after padding to length $a$. A finite sufficient condition for the comparison is
$$
            b\ge4g+256d^2\lceil8M^{2/3}\rceil+13q .
$$
Within this bound, if $q\ge2$, $\lambda_a<13q$ and at least $2g/3$ of the first $a-1$ rows have length below $b$, the constructed target multiplicity is at least twice the source multiplicity. For odd $b$ see the [preceding bound](../missing-columns/Proof.md).

## Reproduction

Use Python 3.10 or later with assertions enabled in this directory. The checks use the standard library and the earlier [integer cutoff](../missing-columns/splits.py), [determinant routines](../staged-lift/core.py) and [polynomial operations](../staged-lift/contractions.py).

```sh
set -eo pipefail
for name in invariants assignment equations restriction estimates
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

| Check | Recorded output |
|---|---|
| [Invariant evaluations](invariants.py) | [Fermat derivatives, two choices and four products after symmetry](invariants.txt) |
| [Slot assignments](assignment.py) | [264 lists at gaps 2 through 12, with explicit cyclic placements](assignment.txt) |
| [Three corrections](equations.py) | [120 lowering identities and two exact rational recovery tests](equations.txt) |
| [Pure restriction](restriction.py) | [Five full ranks on a Vandermonde specialization](restriction.txt) |
| [Width estimates](estimates.py) | [Both branches and two families of examples](estimates.txt) |

These tests exercise separate steps at manageable sizes. The numerical width checks use exact integer arithmetic and the examples have very large parameters. No full plethysm computation at those widths is claimed.
