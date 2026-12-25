# Counting short excess columns

[Proposed comparison](Proof.md) · [Internal review](REVIEW.md)

Fix $r\ge2$, $b>a$, $d=r+b-a$, $c=b+r-1$, and pad $\lambda\vdash ab$ to length $a$, assuming at most that many parts. This draft proposes the ordinary comparison for every gap once $a$ is sufficiently large and
$$
       \sum_{i\le a-r}(c-\lambda_i)_+
           +\sum_{i\le\min(d,a-r)}(\lambda_i-c)_+\le\eta_r a .
$$
The positive allowance and onset depend only on $r$. The second sum counts each excess column of height $h$ at cost $\min(d,h)$. The [previous bound](../quadratic-core/Proof.md#1-statement) used $d$ for every such column. In [one family with positive source](Proof.md#4-a-positive-source-with-growing-gap) the new cost divided by $a$ tends to zero and the old one divided by $a$ tends to infinity.

Research draft developed with OpenAI Codex. The constants are nonexplicit. Independent review and formal verification remain pending, and the unrestricted conjecture remains open in this work.

## Reproduction

Run in this directory in the repository, with assertions enabled and standard-library Python 3.10 or later. The signed tests import [the earlier corrections](../full-rows/operators_check.py) and [the site arithmetic](../uniform-pairs/operators.py).

```sh
set -eo pipefail
for name in counts hybrid
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [counts](counts.py) checks the transpose identity, direction counts, marker degrees and determinant adjustment on small profiles, and the area and binary weight calculations on members of the positive-source family.
* [hybrid](hybrid.py) checks the combined operations on free polynomials with exterior generators. It tests the replacement and contraction equations, highest projection and restriction scalar, including a repeated later position.

These are local checks. They do not establish an onset for the asymptotic statement.
