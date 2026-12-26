# Two below the rectangle and a five-column boundary

[Theorem and families](Proof.md) · [Root count](Roots.md) · [Invariant subspaces](Planes.md) · [Internal review](REVIEW.md)

Research draft developed with OpenAI Codex. This argument and the earlier inputs await independent mathematical review and formal verification.

Fix nonnegative $r,K$. Consider a sequence of possible ordinary Foulkes failures with $a\to\infty$ and sublinear summed distance through row $a-r$ from $[b-2,b+K]$. The draft reduces the problem to even $b=a+1$, last row at most two, and **exactly five** columns of positive limiting height above $b-2$ in rows one through $a-1$. The limiting column heights divided by $a$ satisfy
$$
             \tau_1+\tau_3=3/2,\qquad
                 \tau_1=\tau_2\quad\text{or}\quad\tau_3=\tau_4 .
$$
These are necessary restrictions on such a sequence. The [boundary example](Proof.md#6-families) has positive source. The comparison there and the unrestricted conjecture remain open here.

The [second moment realization](Proof.md#a-second-realization-when-the-middle-two-coincide) treats $\tau_2=\tau_3$ when the two outer drops are strict. The [two remaining equalities](Proof.md#7-two-actual-moment-inequalities-at-five-columns) force genuine moment boundaries in the pure commuting target.

## Reproduction

Use standard-library Python 3.10 or later with assertions enabled, in a shell supporting pipefail. The checks import the [rational rank routine](../fixed-window/pivots.py) and [ordinary character test](../consecutive-window/ordinary.py) with its project dependencies.

```sh
set -eo pipefail
for name in stabilizer planes middle ranks dimensions pieri ordinary_cases
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

| Check | Record | Scope |
| --- | --- | --- |
| [Stabilizers](stabilizer.py) | [Log](stabilizer.txt) | Rational adjoint equations in selected support families |
| [Four-planes](planes.py) | [Log](planes.txt) | Exchange inequalities and an explicit five-dimensional equality |
| [Middle tie](middle.py) | [Log](middle.txt) | Exact moments and rank of the diagonal equations |
| [Ranks](ranks.py) | [Log](ranks.txt) | The five systems and last contraction maps |
| [Dimensions](dimensions.py) | [Log](dimensions.txt) | Finite-order losses, exponents and six-column family |
| [Pieri](pieri.py) | [Log](pieri.txt) | Dimension sums for the source and the boundary family |
| [Ordinary characters](ordinary_cases.py) | [Log](ordinary_cases.txt) | Direct multisets against the mixed character formula |

Finite tests give checks on calculations. The proof of the asymptotic reduction is in the mathematical notes.
