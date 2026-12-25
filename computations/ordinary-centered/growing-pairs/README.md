# Growing pair frames

[Main proof](Proof.md) · [Lifting lemma](Lift.md) · [Internal review](REVIEW.md)

Fix $r\ge2$ and write $g=b-a>0$, $d=r+g$, $c=b+r-2$. Take $c$ even and $d\ge5$. For all sufficiently large $a$ and every such $g$ the proposed result is
$$
  \sum_{i\le a-r}(c-\lambda_i)_+ +\sum_{i>a-r}\lambda_i\le\eta_r a
    \quad\Longrightarrow\quad
    [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a].
$$
Use zero padding for $\lambda\vdash ab$ of length at most $a$. The onset and positive allowance are independent of the gap, with no explicit values. [Quantitative gains](Proof.md#5-uniform-gains-on-the-whole-region-of-theorem-1) are given through $b=a^2$. The [increasing-gap family](Proof.md#6-an-increasing-gap-with-exact-source-one) has exact source multiplicity one.

The [fixed-gap analysis](../pair-frame/Proof.md) leaves a uniformity problem when nearly all excess is concentrated in three columns. This proof reserves two exterior products in the algebra of sites and tracks a coefficient through projection onto small core types. The pairs then carry the interpolation. Both the bottom bound and the parity assumption are part of the result. The ordinary conjecture remains open in this work.

Research draft developed with OpenAI Codex. Independent mathematical review and formal verification are pending.

## Reproduction

From this directory in the repository use Python 3.10 or later with the standard library. The [correction test](corrections.py) imports [the shared signed algebra](../uniform-pairs/operators.py).

```sh
set -eo pipefail
for name in corrections projection degrees family
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [Corrections](corrections.txt) checks the two sets of translation coefficients and the errors killed by the reservations.
* [Projection](projection.txt) expands the determinants in two moving frame directions and computes exact squared dual norms before rounding the display. The balanced tests also extract the normalized pairing against a determinant power.
* [Degrees](degrees.txt) checks the determinant twist, site count, degree formulas, congruences and row completion.
* [Family](family.txt) checks the exact-source family by direct exterior character extraction at two sizes and the shape identities over a longer range.

These are finite checks on the argument. They do not establish its asymptotic conclusions.
