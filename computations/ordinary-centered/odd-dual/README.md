# A comparison using both sides of an odd width

[Main proof](Proof.md) · [Fixed dimension](Fixed.md) · [Growing dimension](Growing.md) · [Internal review](REVIEW.md)

Fix $r\ge2$. Let $b>a$, $d=r+b-a\ge5$ and $p=b+r$ odd. Pad $\lambda\vdash ab$ to $a$ rows when its length permits. The proposed comparison is
$$
             \sum_{i\le a-r}|\lambda_i-p|\le(1+\eta_r)a
                 \quad\Longrightarrow\quad [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a]
$$
for every sufficiently large $a$ and all indicated gaps. The positive allowance and onset depend only on $r$ and are nonexplicit. One may instead use twice the excess above $p$ through row $a-r$ plus the number of bottom boxes, with adjusted constants.

This removes the extra deficit assumption from [the earlier two-column test](../odd-boundary/Proof.md). In the [adjacent family](Proof.md#6-an-adjacent-family-with-a-linear-deficit-at-the-previous-width) the deficit at $p-2$ is asymptotic to $a/3$ and the source is positive. The [interval result](../odd-interval/Proof.md) supplies a different sufficient condition at $p-2$. The unrestricted ordinary conjecture remains open.

Research draft developed with OpenAI Codex. Independent mathematical review and formal verification are pending.

## Reproduction

Use Python 3.10 or later with the standard library, from this directory in the project. The kernel calculation imports [the mixed character recurrence](../cubic-projection/counts.py) and [rational rank](../two-deficits/recovery.py).

```sh
set -eo pipefail
for name in brackets kernels pivots dimensions family
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [Brackets](brackets.txt) checks all ordered superbrackets on individual generators in a small alphabet.
* [Kernels](kernels.txt) computes the joint kernel after the partial transpositions with exact rational elimination. It compares with a separate mixed character recurrence before transposition.
* [Pivots](pivots.txt) checks the disjoint derivative supports in fixed dimension and the monomial selection for the growing derivative rank.
* [Dimensions](dimensions.txt) checks free-coordinate room and the exponent gains at fixed dimensions, the two area identities and degree bookkeeping at growing dimensions.
* [Family](family.txt) uses Jacobi–Trudi and Weyl alternation for two rectangular multiplicities and checks the weights and sizes on 10,000 members.

These calculations test parts of the proof. They do not establish the asymptotic estimates or formally verify the comparison.
