# Every fixed positive height fraction at every gap

Research draft, 27 December 2026. [Proof](Proof.md) · [Internal review](REVIEW.md)

For any fixed $\rho>0$ use $N=\max\{4096,\lceil 200/\rho\rceil\}$. For $\lambda\vdash ab$, $b\ge a$, the proposed theorem gives
$$
             \ell(\lambda)\ge\rho a,\qquad ab-\lambda_1\le a^2/N^{50}
       \quad\Longrightarrow\quad [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a].
$$
The dependence on the height fraction is polynomial and the constant is conservative. There is no gap restriction. In particular any sequence of failures with $ab-\lambda_1=o(a^2)$ would also have to satisfy $\ell(\lambda)=o(a)$. The proof does not exclude that combination or settle the unrestricted ordinary conjecture. Independent mathematical review and formal verification are pending.

The proof uses the [weighted dimension calculation](../gap-bands/Proof.md#4-the-rank-estimate-for-several-bands-and-donors) from the preceding work. Its new three-site operation separates the inserted degree and the linear sites. This allows intervals of relative widths about $1/N$ to pay for two different inverse counts. The [example](Proof.md#10-a-strict-family-at-the-stated-height-boundary) has positive source, strict comparison and height exactly $200a/N$.

## Checks

* [Three-site lift](triples.py) computes the projected highest ranks at degrees 3 through 12. For degrees 5 through 8 it reconstructs the equivariant maps on two letters and tests products with distinct donors and an existing linear site. See the [exact output](triples.txt).
* [Deletion records](widths.py) tests recovery when the size of the last step has been omitted. See the [output](widths.txt) for exhaustive reduced parameters, inverse subset counts and larger widths with the stated thresholds.
* [Budgets](budget.py) checks the integer inequalities in the allocation, including the two endpoints of the linear count. It constructs actual allocations with one repeated group. See the [output](budget.txt).
* [Two logarithmic gains](support.py) checks the band estimates separately and together. It also tests the truncation used for large gaps. See the [output](support.txt) and the correction recorded in the review.
* [Reversal](reversal.py) checks the recovery of the original linear count and of the second mark from the first. It verifies the arithmetic of the positive family at several height fractions. See the [output](reversal.txt).

## Reproduction

Run from this directory with Python 3.11 or later and its standard library. The lift test uses the [earlier transfer routines](../height-and-gaps/transfer.py) and their imports. The accompanying outputs distinguish exact matrix and counting tests from numerical inequality checks.

```sh
set -eo pipefail
for name in triples widths budget support reversal
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```
