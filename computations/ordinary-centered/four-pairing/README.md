# The interval from one below to three above

[Theorem and family](Proof.md) · [Solving the equations](Equations.md) · [Internal review](REVIEW.md)

Research draft developed with OpenAI Codex. Independent mathematical review and formal verification of this argument and the earlier project inputs are pending.

For any fixed $r\ge0$, take $a\le b$ with $a$ sufficiently large. The draft gives the ordinary Foulkes comparison when the total distance of the first $a-r$ rows from $[b-1,b+3]$ is at most $\eta a$. Both the positive allowance and the onset depend only on $r$. They are nonexplicit. There is no parity or short-row assumption. The unrestricted comparison remains open.

The [two-short-row reduction](../two-short/Proof.md) leaves even $b=a+1$ with just one omitted row. In this interval the pure commuting row representations in that case are vectors and their duals up to determinant. We use [the pairing between them](Proof.md#3-independent-polarization) for interpolation and also for the denominators when imposing the equations. [One missing two-form entry](Equations.md#3-one-missing-two-form-entry) can be recovered using an unused top exterior coordinate.

For the [family with $b=4v$](Proof.md#6-a-family-using-both-endpoints) the top and bottom of the interval each occur $v$ times. The source is exactly two for every $v\ge2$, with eventual target to source ratio at least a constant times $a^4$.

## Reproduction

Use standard-library Python 3.10 or later with assertions enabled, in a shell supporting pipefail. Imports include the [rank routine](../fixed-window/pivots.py) and the [ordinary character test](../consecutive-window/ordinary.py) with its project dependencies.

```sh
set -eo pipefail
for name in normalize polarize counts binary family characters
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

| Check | Record | Scope |
| --- | --- | --- |
| [Normalization](normalize.py) | [Log](normalize.txt) | Left inverses, five systems, correction rank and exterior products over the rationals |
| [Polarization](polarize.py) | [Log](polarize.txt) | Restriction rank modulo the pairing and dimensions of the row factors |
| [Counts](counts.py) | [Log](counts.txt) | Degrees, determinant shifts, site count and sample family |
| [Binary cores](binary.py) | [Log](binary.txt) | Small core factors, central multiplicities and finite-order losses |
| [Family](family.py) | [Log](family.txt) | Weyl enumeration of every entry of the finite table and comparison to the full sums |
| [Characters](characters.py) | [Log](characters.txt) | Direct multiset tests and the first member of the even family by the mixed formula |

The finite tests cover individual calculations. They do not prove the general asymptotic comparison.
