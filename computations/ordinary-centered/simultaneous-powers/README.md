# The sum of the second and third rows

For $b\ge a\ge4$ the [main draft](Proof.md) proposes the ordinary characteristic-zero Foulkes comparison for every partition of $ab$ satisfying
$$
                     \lambda_2+\lambda_3\le2a .
$$
It also compares first differences for $x=\lambda_2-b\ge0$, $x+\lambda_3\le a-1$ under the height and width assumptions in (2) there.

The key point is a comparison of two losses of dimension. The [first bound](Defect.md) and [support lemmas](Support.md) lead to the [simultaneous power argument](Powers.md), which bounds the defect of centered restriction. A [symmetric group and tableau calculation](Charge.md) compares this bound with the loss under the source cap. An [explicit family](Obstruction.md) shows why a surjectivity claim for the unrestricted source would fail.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in operators exchange charge comparison
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The first check uses orbit matrices for the operator in Section 4 of the simultaneous power argument. The second compares signed determinants in the original site coordinates with the transposed operator formula. The third uses the principal specialization and hook-content formula for the scalar comparison. The last uses [centered characters](../marked-restriction/boundary.py) together with [direct plethysm](../linear-output/characters.py) at the smaller parameters. The tables report the ranges actually checked. These numerical checks are supplementary. The proof does not depend on extrapolating their results.
