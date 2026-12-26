# Moving the lower endpoint below the rectangle

[Statement and growing gaps](Proof.md) · [Fixed gaps](Fixed.md) · [Positive examples](Proof.md#5-positive-source-at-the-lower-endpoint) · [Internal review](REVIEW.md)

Research draft developed with OpenAI Codex. The proof and its earlier project inputs await independent mathematical review and formal verification.

**Proposed comparison.** Fix $r,L,K\ge0$. For $a<b$ take the interval
$$
                         [\max\{a+1,b-L\},\,b+K].
$$
Omit the last $r$ rows after padding a partition of $ab$ by zeros to $a$ rows. If the sum of the distances of the remaining row lengths from this interval is at most $\eta a$, then the draft gives the ordinary Foulkes inequality for all $a\ge a_0$. The positive allowance and onset depend only on $r,L,K$. Partitions longer than $a$ have zero source. The constants are nonexplicit. The unrestricted conjecture remains open here.

At each fixed positive gap one can take the interval $[a+1,b+K]$. With growing gaps the theorem covers any fixed distance below $b$. The previous [uniform interval](../uniform-window/Uniform.md#1-result) started at $b$.

The argument allows a negative shift in the source site formula. Padding an occupied summand one variable at a time gives the [moment input](Fixed.md#1-the-source-moment) at the last step. The target still uses its true number of sites. At equality the missing low source degrees impose [a lower bound on the shift](Proof.md#3-the-model-and-the-tight-inequalities).

## Reproduction

Use standard-library Python 3.10 or later in this directory, with assertions enabled. The character checks import [ordinary enumeration](../marked-factors/comparison.py), [the symmetric series](../paired-sites/ordinary.py) and [the exterior series](../cubic-projection/counts.py).

```sh
set -eo pipefail
for name in padding distances bounds ordinary family
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

| Check | Record | Scope |
| --- | --- | --- |
| [Padding](padding.py) | [Log](padding.txt) | Core and row moments, norm and full row densities in factorial norms |
| [Distances](distances.py) | [Log](distances.txt) | Site degrees, parity, neighbors and the first matrix rank constraint |
| [Dimensions](bounds.py) | [Log](bounds.txt) | Strict exponent gains, pivots, finite symmetries and matrix gains |
| [Ordinary](ordinary.py) | [Log](ordinary.txt) | Direct multiplicities and both orders of the variables in the signed mixed formula |
| [Families](family.py) | [Log](family.txt) | Area, distance, column pairs and the example exponent |

Finite checks of these steps cannot certify the asymptotic statements.
