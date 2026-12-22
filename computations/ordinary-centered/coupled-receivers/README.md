# Coupling two receivers

Ordinary Foulkes research draft, 22 December 2026. Independent mathematical review pending.

The [proof](Pairs.md) proposes the ordinary characteristic-zero comparison under the following conditions. Here $k=b-a\ge4$ and $M$ is the smallest even integer at least $k$ adjacent to an odd prime.

* **For $a\ge3M$, the last part $\lambda_a\ge3M+1$ suffices.** This applies to both parities and every distribution of the rows about $b$.
* At arbitrary heights the single hypothesis $\lambda_a\ge3M+k-1$ suffices. The simpler condition **$7\lambda_a\ge30k$** works simultaneously at every positive gap, including the earlier cases $k=1,2,3$.
* At even $b$ the [previous descent comparison](../three-blocks/Descent.md) now requires only the two inequalities in the first bullet and enough middle rows to form the smaller diagram.

Each pair of receivers forces one root equation. The determinant in Section 4 selects every combination of final donors using just one additional minor. Section 7 gives an infinite family with positive source multiplicity missed by the three alternatives of the [preceding theorem](../three-blocks/Comparison.md). The argument leaves shapes with few or no full columns outside its scope. See the [internal review](REVIEW.md).

| $k$ | $M$ | Required $\lambda_a$ at $a\ge3M$ | Sufficient $\lambda_a$ at any height |
| ---: | ---: | ---: | ---: |
| 4 | 4 | 13 | 15 |
| 5 | 6 | 19 | 22 |
| 6 | 6 | 19 | 23 |
| 7 | 8 | 25 | 30 |
| 8 | 8 | 25 | 31 |
| 9 | 10 | 31 | 38 |
| 10 | 10 | 31 | 39 |

## Reproduction

Run in this directory using a recent Python 3 with assertions enabled, the standard library, and the neighboring files in the repository.

```sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in orders plan minor exchange boundary
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
for name in rectangles weights
do
    python3 -B "../three-blocks/$name.py" | diff -u "../three-blocks/$name.txt" -
done
```

| Files | Purpose |
| --- | --- |
| [Order check](orders.py) and [certificate](orders.txt) | Supply the finite prime comparisons in the simplified corollary. |
| [Lists](plan.py) and [output](plan.txt) | Check strictness, fresh labels, sizes and omissions through gap 300, with all individual choices through gap 18. |
| [Minor check](minor.py) and [output](minor.txt) | Expand the determinant powers at gap four and expand the correcting minor through gap fourteen. |
| [Exchange check](exchange.py) and [output](exchange.txt) | Compare exact ranks under the two transposition characters. |
| [Boundary check](boundary.py) and [output](boundary.txt) | Evaluate ordinary source highest polynomials directly at gaps four and six. |

The inherited rectangular table in [Three blocks, Section 6](../three-blocks/Comparison.md) is used in the proof. The two neighboring checks evaluate that table by different recurrences for shifted exponents and ordinary weights. The new finite prime certificate is needed only for the numerical simplification $7\lambda_a\ge30k$.
