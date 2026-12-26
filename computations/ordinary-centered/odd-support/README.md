# Any fixed interval at the lower odd width

[Comparison](Proof.md) · [Geometry](Geometry.md) · [Interpolation](Interpolation.md) · [Lifting](Lift.md) · [Internal review](REVIEW.md)

Research draft developed with OpenAI Codex. Independent mathematical review and formal verification remain pending.

For fixed $r\ge2$, $K\ge0$, write $c=b+r-2$ and assume $b>a$, $r+b-a\ge5$, $c$ odd. The proposed sufficient condition for the ordinary comparison is
$$
         \sum_{i\le a-r}\big((c-\lambda_i)_++(\lambda_i-c-K)_+\big)
                                   \le\eta_{r,K}a
$$
at sufficiently large $a$. This removes the [previous restriction](../odd-interval/Proof.md) on the fixed number of columns. Neither the onset nor the allowance is uniform in $K$. [An adjacent family](Proof.md#5-an-adjacent-family-with-168-columns) uses $168$ columns with positive source. The full ordinary conjecture remains open.

The [geometric lemma](Geometry.md#1-statement) varies the moments of symmetric powers tensored with exterior powers. The [interpolation estimate](Interpolation.md#1-a-statement-for-modules) counts exact highest weights over the full polynomial ring on these spaces. The [equations](Lift.md) are imposed using triples to handle more columns than the number of independent single forms.

## Reproduction

Run in this directory with Python 3.10 or later, using the standard library. The family check imports the [cubic calculation](../odd-dual/family.py) and [quintic calculation](../odd-triples/family.py).

```sh
set -eo pipefail
for name in classes pivots degrees widths family
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

| Check | Record | Scope |
| --- | --- | --- |
| [Membership classes](classes.py) | [Log](classes.txt) | Parity minimizers and overlaps of the sets in the root bound |
| [Pivot matrices](pivots.py) | [Log](pivots.txt) | Exact ranks for additions and both contraction systems through 241 columns |
| [Degrees](degrees.py) | [Log](degrees.txt) | Exponent gains, stabilizer estimates and parity of the scalar action |
| [Widths](widths.py) | [Log](widths.txt) | Absolute deviation after shifting the reference and minimum subset distances |
| [Adjacent family](family.py) | [Log](family.txt) | Two character multiplicities, exterior signs, areas and degrees on 10,000 members |

These calculations test parts of the argument. They do not establish any of the asymptotic comparisons by finite extrapolation.
