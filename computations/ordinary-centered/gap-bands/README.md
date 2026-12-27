# A fixed proportion of the heights at every gap

Research draft, 27 December 2026. [Proof](Proof.md) · [Internal review](REVIEW.md)

Let $b\ge a\ge2$ and $\lambda\vdash ab$. The proposed ordinary characteristic-zero comparison
$$
                    [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a]
$$
holds under the two sufficient conditions
$$
          2^{123}(ab-\lambda_1)\le a^2,\qquad 2^{50}(a-\ell(\lambda)+2)\le a .
$$
There is also a prefix version. Neither fraction in the tests depends on $a$ or on $b-a$. The numerical range starts at very large widths. Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open in this work.

The proof groups empty degree levels according to the number of sites that change when the level is removed. Each group pays for insertions from its own range of degrees. A product of binomial coefficients counts the ambiguity when several sites have equal degree. A height test on each group limits the combined cost. The [strict family](Proof.md#10-an-example-and-the-remaining-restrictions) has growing height defect, quadratic second row and linear gap.

## Checks

* [Repeated insertions](shadows.py) checks both directions of the weighted count and computes ranks with a variable second mark. Its [output](shadows.txt) includes a two-band test with 40 dimensions before merging, 26 in the span and weighted count 19.
* [Halving widths](halving.py) counts inverses of the high-degree changes, including the parity bits, repeated degrees and a last partial step. Its [output](halving.txt) distinguishes small exhaustive examples using a reduced availability threshold from tests with the actual threshold.
* [Height after polarization](heights.py) works in the quotient by proper subprofile images. It tests the retained length by alternating tensor positions away from the peeled factor. The [output](heights.txt) gives dimensions by length.
* [Numerical inequalities](bounds.py) tests the gain estimates, support intervals and allocations on large integer inputs. The [output](bounds.txt) records the numbers checked.
* [Examples](examples.py) verifies the parameters of the strict family. For six smaller analogues it calculates the actual ordinary multiplicities by the Newton recurrence and checks the differences against two versions of a two-column formula. The [output](examples.txt) distinguishes those smaller examples from the large family. No claim is made that the small examples satisfy the theorem's tests.

## Reproduction

Use Python 3.11 or later with its standard library, in this directory of the repository. The exact matrices reuse [earlier rank routines](../all-gap-tail/planes.py), [transfer routines](../height-and-gaps/transfer.py) and their imports. The ordinary examples use the [Schur recurrence](../linear-output/characters.py) and [two-column formulas](../two-column-tails/rows.py).

```sh
set -eo pipefail
for name in shadows halving heights bounds examples
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
```
