# A linear inequality in the second and third rows

For a partition $\lambda$ of $ab$, $b\ge a\ge4$, the [proposed proof](Proof.md) gives the ordinary inequality at all heights and gaps when
$$
          9\lambda_2+10\lambda_3\le19a-1,\qquad
                  \lambda_3\le a-1-2^{18}.
$$
For $a\ge2^{55}$ the first inequality alone suffices. This removes the further linear constraint on the third row from the [preceding support bound](../retaining-support/Proof.md) in the displayed range.

[Pair coefficients](Incidence.md) give an incidence condition. The case of full occupancy uses [contraction on a Grassmannian](Contraction.md) and the [adjoint formulas](Adjoint.md). A [determinant transfer](Transfer.md) and [support argument](Raw.md) control the remaining quotient. Section 3 of the main text gives the reading order.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in completion contraction exterior capacity
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [completion.py](completion.py) checks formula (2) of the pair analysis, the terminal exchange, the surviving terms under scalar reduction and the swap sign at equality.
* [contraction.py](contraction.py) checks the trace and exterior coproduct formulas, the sign in the determinant identification, and a superset of the possible Koszul weights at small ranks.
* [exterior.py](exterior.py) evaluates the determinant insertion, singleton projection, two-site raising, positive support projection and optional contraction. It tests equality of ranks before and after the last transfer, using exact sparse elimination.
* [capacity.py](capacity.py) checks the inequalities at the joining point of the two estimates, the step under changes of gap, the small-distance reduction and the decoding of the scalar monomial orbits.

The small exterior tests concern the algebraic operations. The parameter hypotheses of the uniform comparison are checked separately.
