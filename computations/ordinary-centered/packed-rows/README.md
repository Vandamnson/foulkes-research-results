# All the row letters on each auxiliary site

[Proposed proof](Proof.md) · [Free counts](Counts.md) · [Contractions](Lift.md) · [Internal review](REVIEW.md)

Let $r\ge2$ be fixed, $b>a$, $d=r+b-a\ge4$, $c=b+r-1$. For $\lambda\vdash ab$ of length at most $a$ use zero padding. The proposed ordinary comparison for all sufficiently large $a$ is
$$
                    \sum_{i=1}^{a-r}(c-\lambda_i)_+\le\eta_r a
               \quad\Longrightarrow\quad
                     [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a] .
$$
The positive allowance and onset depend only on $r$. For $r\ge3$ every gap is included. There is no separate upper bound on any row. The [earlier estimate](../short-columns/Proof.md#1-comparison) also charged the excess in the first $d$ rows. [One family](Proof.md#5-a-positive-source-with-a-linear-first-row-excess) has positive source and excess in these rows asymptotic to $a/5$.

At even width the transposed description has $L$ row letters. Here $d$ new sites carry all $L$ letters each. Summing the assignments of contractions gives a determinant for each fully contracted row. After a cutoff this also bounds the spread of the core types. The [fixed-dimensional interpolation](../all-pairs/Bottom.md#fixed-dimension-at-least-four) requires $d\ge4$. The even quadratic case still has the previous upper condition in this work.

Research draft developed with OpenAI Codex. The constants are nonexplicit. The argument and its inputs await independent mathematical review and formal verification. The unrestricted conjecture remains open.

## Reproduction

Run in this directory with standard-library Python 3.10 or later and assertions enabled. The first two tests import [earlier site operations](../full-rows/operators_check.py) and [signed products](../uniform-pairs/operators.py). Each program has a reference text transcript.

```sh
set -eo pipefail
for name in packed partial capacity exterior
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [packed](packed.py) checks the signed scalar at the identity matrix and in two-letter blocks, including a singular block, and the kernel equations.
* [partial](partial.py) interpolates exact vector polynomials along a matrix line of determinant $z$ after a row-degree cutoff. It checks the order at zero, including surviving terms with only partial contraction. It also tests an extended column with one deficit.
* [capacity](capacity.py) checks the reserves for regrouping linear letters, the orbit and dimension inequalities, the size and color requirements for split pieces, and the positive-family arithmetic.
* [exterior](exterior.py) checks regrouping by expanding exterior coproducts, including odd pieces with separate colors and symmetric pieces with repeated colors, and checks the fixed pivot matrices.

These tests do not establish the unbounded statements or a numerical onset.
