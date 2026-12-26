# A fixed interval at the rectangle uniformly in the gap

[Main statement](Uniform.md#1-result) · [Logarithmic multiplicity formula](Limit.md#1-the-formula) · [Positive families](Limit.md#5-a-positive-family-exhibiting-both-terms) · [Internal review](REVIEW.md)

Research drafts developed with OpenAI Codex. The arguments and their dependencies await independent mathematical review and formal verification.

**Proposed comparison.** Fix nonnegative integers $r,K$. Let $b\ge a$ and let $\lambda\vdash ab$ have at most $a$ rows, padding with zeros. There are $\eta>0$ and $a_0$ depending only on $r,K$ such that
$$
  a\ge a_0,\quad
      \sum_{i\le a-r}\big((b-\lambda_i)_++(\lambda_i-b-K)_+\big)
             \le\eta a
       \quad\Longrightarrow\quad
       [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a].
$$
Thus the allowance in [the fixed-gap result](../adjacent-window/Proof.md#5-consequence-for-fixed-gaps-and-a-positive-example) can be made independent of the gap. In particular the first $a-r$ rows may lie anywhere in $[b,b+K]$. Even a total of $o(a)$ boxes outside the interval on these rows is allowed. The constants are nonexplicit. The unrestricted ordinary conjecture remains open here.

## Reading guide

1. [Theorem 1](Proof.md) sets up the parity inequalities and a preliminary estimate. Its [chart argument](Lift.md) pays a polynomial in the gap per exceptional letter. [Completion](Completion.md) fills the core and row labels at their exact sizes.
2. [Theorem 2](Limit.md) estimates $\log(T/S)$ at positive source for growing gaps under its own separation and dimension assumptions. Near a tight inequality, the distances from a cube vertex determine how many commuting variables can use the full site count. The remaining ones are limited by the slack. A [binary example](Limit.md#5-a-positive-family-exhibiting-both-terms) exhibits a change of slope in the limit.
3. [Theorem 3](Uniform.md) gives the main comparison. It uses the reduction in Theorem 1 and a [different lift](Balanced.md) that bounds the spread of the core types. It does not require Theorem 2. A [family with growing deviations](Uniform.md#5-deviations-larger-than-the-preliminary-allowance) shows the extra range.

## Reproduction

Run here in the repository with standard-library Python 3.10 or later and assertions enabled. The checks import [rational elimination](../fixed-window/pivots.py), [ordinary character enumeration](../marked-factors/comparison.py), [symmetric series](../paired-sites/ordinary.py) and [exterior series](../cubic-projection/counts.py).

```sh
set -eo pipefail
for name in polytope coefficients rounding ranks faces binary charts higher projection families ordinary
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

| Check | Record | Scope |
| --- | --- | --- |
| [Polytope](polytope.py) | [Log](polytope.txt) | Rational chamber vertices, vertical strips and support functions |
| [Coefficients](coefficients.py) | [Log](coefficients.txt) | Exterior embedding types and scalar congruences |
| [Rounding](rounding.py) | [Log](rounding.txt) | Integral rectangles, labels and exact site counts |
| [Ranks](ranks.py) | [Log](ranks.txt) | Translation ranks and exterior list budgets |
| [Faces](faces.py) | [Log](faces.txt) | Degree shifts, dimensions and slack allocation |
| [Binary core](binary.py) | [Log](binary.txt) | Highest labels, zero-order coefficients and eight odd contractions |
| [Row charts](charts.py) | [Log](charts.txt) | Even pivot systems under additions and rescaling |
| [Higher entries](higher.py) | [Log](higher.txt) | Harmonic corrections of row degrees two, four and six |
| [Projection](projection.py) | [Log](projection.txt) | Column degrees, Casimir expectations and exact symmetric tensor norms |
| [Families](families.py) | [Log](families.txt) | Family parameters and normalized main terms |
| [Ordinary](ordinary.py) | [Log](ordinary.txt) | Twelve small partitions in both orientations and at two widths |

These are finite checks of specific identities and constructions. They do not verify the asymptotic theorems on their own.
