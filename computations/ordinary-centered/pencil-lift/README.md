# A quarter of a second row at both parities

[Proof](Proof.md) · [Pencil of forms](Pencil.md) · [Finite conditions](Proof.md#7-finite-conditions-on-the-moved-mass) · [Family with nonzero source](Proof.md#8-a-family-using-the-pencil) · [Internal review](REVIEW.md)

This draft gives the ordinary comparison at **odd** $b>a$, $d=b-a+1$, when the total shortfall $g$ from $b$ in the first $a-1$ rows satisfies
$$
                         b\ge4g+9\sqrt{dg}+20d+1 .
$$
Together with the [even-width result](../even-quarter/Proof.md) this gives, at both parities for each fixed $\epsilon>0$ and all sufficiently large $b$, uniformly in $a\le b$,
$$
           M\le(5/4-\epsilon)b
           \quad\Longrightarrow\quad
           [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a] .
$$
Here $M=\sum_i(\lambda_i-b)_+$ counts the boxes moved from $(b^a)$. At $b>a$ a sufficient finite condition for both parities is $4(M-b)+11400(b-a)^2 b^{2/3}\le b$. The arguments and their project inputs await independent review and formal verification. The unrestricted conjecture remains open in this work.

## Reproduction

In this directory use Python 3.10 or later with assertions enabled. The checks use only the standard library and earlier project files for [the determinant groups](../even-quarter/invariants.py), [bracket operations](../even-quarter/equations.py), [pairings](../staged-lift/contractions.py), [determinants](../staged-lift/core.py), [the integer cutoff](../missing-columns/splits.py) and [list enumeration](../binary-brackets/budget.py).

```sh
set -eo pipefail
for name in pencil dual patterns slots bounds
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

| Program | Recorded output |
|---|---|
| [Pencil](pencil.py) | [Two exact compact averages and 834 changes of the pair](pencil.txt) |
| [Dual coefficients](dual.py) | [450 lowering identities for a 15-dimensional coefficient space and two recovery tests](dual.txt) |
| [Marked positions](patterns.py) | [Twelve full tensor ranks with small cutoffs](patterns.txt) |
| [Remaining slots](slots.py) | [1,600 cyclic placements and six nonzero determinant products](slots.txt) |
| [Site counts](bounds.py) | [18,725 small lists, 12,000 larger parameter tests, hooks and finite inequalities](bounds.txt) |

The checks concern individual steps and specializations. The comparison for general parameters rests on the proofs.
