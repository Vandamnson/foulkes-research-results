# A linear allowance beyond the first columns

[Proof note](Prefix.md) · [Height and area inputs](Prefix.md#2-two-previous-estimates-and-a-short-initial-sum) · [Internal review](REVIEW.md)

Delete the first two rows and the first $d$ columns of $\lambda\vdash ab$. Let $t_d$ count the remaining boxes. For each fixed $d\ge1$ and $0<\epsilon<2$ the note deduces the ordinary comparison for all sufficiently large $a$, uniformly over $b\ge a$, when
$$
                             t_d\le(2-\epsilon)a/d .
$$
A second formulation permits $d$ to vary under $d\max(t_d,\sqrt{2\lambda_2})\le(2-\epsilon)a$. The deductions combine the [height estimate](../binary-distance/Distance.md) with the [two-box theorem](../slot-complex/Slots.md). The starting degree is unknown. The note and inputs await independent review, and the full conjecture remains open.

## Reproduction

Run these commands from this directory with Python 3.10 or later and assertions enabled. The only external project input for the computations is the partition enumerator in [cluster.py](../common-roots/cluster.py).

```sh
set -eo pipefail
for name in envelope moving
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [envelope.py](envelope.py) checks the initial sum, column bounds and the identity for the deficit on 5,762 tails, followed by the linear inequalities in the asymptotic argument. [Output](envelope.txt).
* [moving.py](moving.py) checks the growing family, the shapes at the limiting allowance and the small-width estimate needed before bounding the varying cutoff. [Output](moving.txt).

The checks concern finite identities used in the proof. They do not verify the asymptotic inputs or provide an onset.
