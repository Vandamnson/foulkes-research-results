# Fixed intervals at consecutive powers with short bottom rows

[Comparison](Proof.md) · [Geometry](Geometry.md) · [Equations](Lift.md) · [Equality](Tight.md) · [Symmetry obstruction](Barrier.md) · [Row invariants](Invariants.md) · [Internal review](REVIEW.md)

Research draft developed with OpenAI Codex. Independent mathematical review and formal verification of this argument and the project inputs are pending.

**Theorem 1** concerns $b=a+1$. Fix $r,L,K$ and $0<\rho<1$. Allow the first $a-r$ rows of a partition of $ab$ to have total distance at most $\eta a$ from $[b-L,b+K]$, after padding to $a$ rows. The draft gives the ordinary Foulkes inequality for sufficiently large $a$ when at least **two** bottom rows for odd $b$, or **four** for even $b$, have length at most $(1-\rho)a$. The positive allowance and onset are nonexplicit. The [preceding comparison](../two-sided-window/Proof.md) handles all gaps of at least two without this last condition.

At even $b$ a [family with three short rows](Barrier.md) has a continuous symmetry at every preimage of the required row moment. There is nevertheless a comparison for that family.

**Theorem 2** takes the row invariants before interpolation. For $b=a+1$ even, $1\le t\le5$, and a partition
$$
         ((b+2)^x,(b-2)^{a-t-x},\delta_1,\ldots,\delta_t)
           \quad\text{with}\quad x,\delta_1\le(1-\rho)a ,
$$
it gives $T\ge c\,a^e\max(1,S)$ eventually, with $c>0$ and the following lower-bound exponents.

| Bottom rows $t$ | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| $e$ | 2 | 4 | 8 | 15 | 26 |

Here $S=[s_\lambda]h_a[h_b]$ and $T=[s_\lambda]h_b[h_a]$. The unrestricted conjecture remains open here.

## Reproduction

Use standard-library Python 3.10 or later with assertions enabled. The tests import [rational rank](../fixed-window/pivots.py), [ordinary enumeration](../marked-factors/comparison.py), [symmetric recurrence](../paired-sites/ordinary.py) and [exterior recurrence](../cubic-projection/counts.py).

```sh
set -eo pipefail
for name in bounds exchange ranks ordinary gram symmetry family
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

| Test | Record | Scope |
| --- | --- | --- |
| [Bounds](bounds.py) | [Log](bounds.txt) | Intermediate, upper endpoint and tight matrix inequalities |
| [Exchanges](exchange.py) | [Log](exchange.txt) | Refined negative-root counts and the pair inequality |
| [Ranks](ranks.py) | [Log](ranks.txt) | Joint linear and cubic ranks, simultaneous mixed systems, last contractions |
| [Ordinary](ordinary.py) | [Log](ordinary.txt) | Direct character comparison at nonpositive shifts and both parities |
| [Gram matrices](gram.py) | [Log](gram.txt) | Traceless row action, stabilizers, Jacobians, determinant shifts and exact degrees |
| [Symmetries](symmetry.py) | [Log](symmetry.txt) | Finite-order estimates and the quadratic and cubic moments |
| [Families](family.py) | [Log](family.txt) | Area, distance and counts for the four- and three-row examples |

These finite tests check individual steps. They do not prove the asymptotic statements.
