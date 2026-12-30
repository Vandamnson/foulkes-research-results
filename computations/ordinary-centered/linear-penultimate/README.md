# A linear penultimate-row bound for ordinary Foulkes multiplicities

The [proof](Proof.md) proposes injectivity of the transfer $\mathcal M$ on the $\lambda$ component for
$$
       g=b-a\ge3,\qquad \lambda_{a-1}\ge50(g+1).
$$
In particular the ordinary comparison $[s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]$ holds in this range if the proof is correct. The last row can vanish. Section 8 gives the sharper sufficient condition $\lambda_{a-1}\ge\Lambda(g)$. For example $\Lambda(3)=113$, $\Lambda(10)=287$ and $\Lambda(100)=2345$. The values depend on prime rounding.

The two nested determinant constructions use three and four projections, respectively, independent of the gap. This improves the growth in the earlier [quadratic](../varying-penultimate/Proof.md) and [subquadratic](../joint-receivers/Proof.md) penultimate-row estimates. The transfer differs from the canonical Foulkes–Howe map.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in coefficients determinants paired guards staircases schedules thresholds allocate
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

## What the checks cover

| Script | Test |
| --- | --- |
| [coefficients.py](coefficients.py) | Compares the signed differential rule to direct differentiation on 1,212 fixed ordered receiver examples before averaging. |
| [determinants.py](determinants.py) | Expands small determinant powers and checks every coefficient against the prime-field formula. |
| [paired.py](paired.py) | Compares the paired-block formula with direct rank-two expansions at orders four and eight. |
| [guards.py](guards.py) | Checks the ternary Hessian, clean tensors, mixed inputs to the shear derivative and full-hit inequalities. |
| [staircases.py](staircases.py) | Enumerates the clean assignments of both constructions for gaps three through seven, including receiver subsets with some receivers elsewhere. |
| [schedules.py](schedules.py) | Reconstructs missing transfers and tests the degree inequalities through gap 200. |
| [thresholds.py](thresholds.py) | Checks prime rounding and the numerical estimates through gap 50,000, including the endpoints of the elementary prime bounds. |
| [allocate.py](allocate.py) | Builds all three types of allocation for 47,016 sorted profiles with balanced largest pair. |

The scripts test separate implications. They do not compute the full matrix of $\mathcal M$ in the proposed range or certify the proof for all gaps.
