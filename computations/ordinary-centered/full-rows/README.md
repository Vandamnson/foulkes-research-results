# A growing range of row lengths

[Main proof](Proof.md) · [Core spread](Spread.md) · [Growing core](Growing.md) · [Internal review](REVIEW.md)

Let $r\ge2$ be fixed, $b>a$, $d=r+b-a\ge4$, $c=b+r-1$. Pad $\lambda\vdash ab$ to length $a$, assuming it has at most that many parts. The proposed ordinary Foulkes comparison is
$$
 \sum_{i=1}^{a-r}(c-\lambda_i)_+ + d(\lambda_1-c)_+\le \eta_r a
 \quad\Longrightarrow\quad
                      [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a].
$$
This holds in the proposed proof for all sufficiently large $a$, with positive allowance and onset depending only on $r$. It uses only the **largest** excess and the total deficit through row $a-r$. For $r\ge3$ all gaps are included. For $r=2$ the method here leaves a quadratic stabilizer at gap one. The [positive-source corollary](Proof.md#6-a-uniform-consequence-with-positive-source) gives a threshold uniform in the additional parameter $t$ of an earlier family. All thresholds are nonexplicit. The unrestricted conjecture remains open in this work.

Research draft developed with OpenAI Codex. Independent mathematical review and formal verification are pending.

## Reproduction

Run from this directory in the repository, using standard-library Python 3.10 or later with assertions enabled. The operator and ordinary scripts import earlier [site arithmetic](../uniform-pairs/operators.py) and [mixed-character checks](../paired-sites/ordinary.py). The latter use [ordinary weights](../marked-factors/comparison.py) and [character operations](../cubic-projection/counts.py). All four tests have saved text transcripts.

```sh
set -eo pipefail
for name in bounds casimir operators_check ordinary_cases
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [bounds](bounds.py) checks orbit counts including short periods, the dimension inequalities, column degrees, determinant shifts and the arithmetic of the growing example.
* [casimir](casimir.py) compares exact traces from tensor words and central projections in degrees one through three with the compressed trace formula, including nonzero contributions outside the restricted space.
* [operators_check](operators_check.py) checks signs, all three equations, the restriction and the determinant scalar on small polynomials. It tests a single extended column and fixed remaining slots for the replacement test.
* [ordinary_cases](ordinary_cases.py) compares direct ordinary weight enumeration with the symmetric mixed recurrence on ten partitions with positive source.

These are checks on ingredients. They give neither numerical values of the onset nor an exhaustive verification of the proposed theorem.
