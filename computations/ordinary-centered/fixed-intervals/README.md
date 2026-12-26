# The ordinary comparison on every fixed interval about the rectangle

The [draft](Proof.md) proposes the ordinary comparison uniformly over $b\ge a$ at sufficiently large $a$, for any fixed $r,L,K$ and total distance at most $\eta a$ from $[b-L,b+K]$ through row $a-r$. The allowance and onset may depend on all three parameters. This includes all fixed intervals about the rectangle, with no conditions on a fixed number of final rows.

The two main steps are [a cubic test with arbitrary other degrees](Separation.md) and [a strict root count with one decomposable component](Roots.md). The first restricts the kernel of the transfer, and the second controls the geometry in the remaining case. See the [internal review](REVIEW.md). This work and its earlier project inputs await independent review and formal verification. The unrestricted conjecture remains open here.

## Reproduction

Use Python 3.10 or later and the standard library from this directory in the repository. Some tests use scripts from adjacent directories.

```sh
set -eo pipefail
for name in separation roots ranks labels ordinary_cases
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [Separation](separation.py) expands enlarged columns, checks the old coefficient, and uses exact Gram matrices to separate placements, including examples with no old degree two. See [output](separation.txt).
* [Symmetries](roots.py) enumerates or samples support families at integral directions and counts possible detections and internal pairs. It computes the negative stabilizer dimension independently by rational matrix ranks on selected supports with diagonal moments and equal coefficients. See [output](roots.txt).
* [Ranks](ranks.py) tests the five preliminary maps and the final product rank at binary cubics with alternating coefficients, then checks dimension inequalities. See [output](ranks.txt).
* [Scalar labels](labels.py) checks the finite scalar character, the parity change and arithmetic in the example. See [output](labels.txt).
* [Ordinary multiplicities](ordinary_cases.py) compares ordinary characters and the mixed model in both orientations on small examples. See [output](ordinary_cases.txt).

The tests check specific steps. The argument for general parameters is in the mathematical notes.
