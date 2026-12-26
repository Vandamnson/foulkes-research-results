# A polarized ground tensor for arbitrary gaps

[Proof draft](Proof.md) · [A lower bound by rectangular multiplicities](Proof.md#2-a-lower-bound-by-rectangular-multiplicities) · [Polarization](Proof.md#4-one-polarized-power) · [Moving family](Proof.md#6-a-family-with-both-the-gap-and-the-height-variable) · [Internal review](REVIEW.md)

For odd $b>a$ and $\lambda\vdash ab$ of length at most $a$, write
$$
 e=\lambda_a,\qquad g=\sum_{i<a}(b-\lambda_i)_+,\qquad
 d=b-a+1,\qquad m=2\lceil d/2\rceil.
$$
The draft gives the ordinary comparison for
$$
                      b+1\ge m(8g+4d-4e+2).
$$
When $d\ge3$, adding $4dr$ to the right side guarantees a target multiplicity at least $r+1$ times the source, for integral $r\ge0$. The proof works with an entire limiting source space and counts independent rectangular multipliers. At gap one the [shared quadratic argument](../shared-quadratics/Proof.md) gives a stronger numerical bound. Independent review and formal verification remain pending. The unrestricted conjecture remains open in this work.

## Reproduction

Run in this directory using Python 3.10 or later with assertions enabled. The standard-library checks use [ground and orbit operations](../unequal-rows/injection.py), [mixed characters](../mixed-center/mixed.py), [cycle recursion](../rectangular-labels/cycle.py) and [packed weights](../rectangular-labels/packed.py).

```sh
set -eo pipefail
for name in normalize recovery degrees finite
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

| Check | Scope |
|---|---|
| [Normalization](normalize.py) | [84 rational tests](normalize.txt) of the substitution order and covariance, including auxiliary factors |
| [Recovery](recovery.py) | [66 evaluations](recovery.txt) of normalized lifts of one to three brackets |
| [Degrees](degrees.py) | [68,673 tests of the size inequalities and 1,440 hook parameters](degrees.txt) |
| [Gap two](finite.py) | [Three character methods on small examples, ground counts and four target values](finite.txt) |
