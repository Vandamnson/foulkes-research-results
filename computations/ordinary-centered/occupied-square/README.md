# Two families of horizontal strips in a square plethysm

Read the [inequality and proof](Proof.md), the [projection lemma](Projection.md) and the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending.

For even $b$ insert a row of length $b$ into a partition of $b(b-1)$ with at most $b-2$ rows. If the total shortfall below width $b$ in these $b-2$ rows is at most $b-1$, its resulting square multiplicity pays for the original multiplicity **and** every predecessor obtained by deleting a horizontal $b$-strip to the right of column $b$. This extends one of the two inequalities in the [earlier argument](../square-increment/Proof.md#3-two-calculations-of-characters). The range of the separate kernel estimate is unchanged.

## Reproduction

Run from this directory with Python 3.9 or later, assertions enabled, and the surrounding project files in place. The checks use the standard library and the earlier [symmetric coefficient](../hook-projection/small.py), [Schur transitions](../three-groups/finite.py) and [ordinary recursion](../linear-output/characters.py). The last calculation can take longer than the other three.

```sh
set -eo pipefail
for name in comparison schedules brackets boundary
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [Small widths](comparison.py) with [output](comparison.txt) cover the finite part of the proof.
* [Transfer and determinant orders](schedules.py) with [output](schedules.txt) check the bounds and ordering arguments.
* [Pair coefficients](brackets.py) with [output](brackets.txt) expand the local determinants and test the two-row ranks.
* [Three boundary examples](boundary.py) with [output](boundary.txt) evaluate the source, square, extra term and ordinary target for $b=12$, $g=11$, $r=6$.

Only the first script is needed for the theorem at widths below twelve. The other three are consistency checks.
