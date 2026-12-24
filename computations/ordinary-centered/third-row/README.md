# A third-row bound in ordinary Foulkes multiplicities

[Statements](Third.md#1-results) · [Cycle bound](Cycles.md) · [Direct comparison](Third.md#11-a-direct-comparison-at-a-subquadratic-second-row) · [Multiplicity ratio](Third.md#8-the-content-sum-and-the-ratio) · [Equal-area tails](Third.md#9-two-tails-of-equal-area) · [Internal review](REVIEW.md)

Research draft of 23 December 2026, developed with OpenAI Codex. Byline left blank for review. The argument and its earlier dependencies await independent mathematical review. There is no formal verification or priority claim.

## Proposed result

For $b>a$ and $\lambda\vdash ab$ write
$$
          S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
For some absolute $\epsilon>0$ and every sufficiently large $a$, the proposed characteristic-zero comparison is
$$
                   \lambda_3\le \frac{\epsilon a}{1+\log\log a}
                                  \quad\Longrightarrow\quad S\le T .
$$
There is no further height, area or gap restriction. The second version uses $D=\sum_{i\ge3}\lambda_i$ and $B=\lambda_2$. For $B>0$ set $\Lambda=1+\max(0,\log(a^2/B))$. The proposed sufficient condition is $\lambda_3\le\epsilon\min(a,\max(a,D)/\Lambda)$. Neither the constant nor the threshold is evaluated.

The [earlier result](../short-sides/Sides.md#1-a-comparison-without-an-area-hypothesis) bounded both sides of the diagram below row two by $a/(\log a)^{8+\delta}$. This proof uses a trace bound for a long distinguished cycle, keeps the hook-content formula of the remaining diagram exactly and estimates a sum of signed terms by shifting its integration contour. An earlier [height estimate](../binary-distance/Distance.md#1-two-distances-from-the-third-row) gives the reduction to one row condition.

## A ratio that depends on the tail shape

At fixed gap $g=b-a>0$, put $R_0=a^2/B$. Suppose $R_0\to\infty$, $R_0=O((\log a)^2)$, $1\le D/a\le C R_0^K$ for fixed $C,K>0$, and both sides of the tail $\gamma=(\lambda_3,\lambda_4,\ldots)$ are $o(\min(a,D/\log R_0))$. The draft gives eventual $T>S>0$ and
$$
            T/S\sim\max\left(1,\frac{B}{a^2}
                    \prod_{i=1}^{\ell(\gamma)}\left(1+\frac{\gamma_i}{a-i}\right)\right)^g .
$$
There is also a log estimate at growing sublinear gap. Strictness requires a separate comparison of the increments when the ratio tends to one. The [rectangular example](Third.md#9-two-tails-of-equal-area) keeps the first two rows fixed and transposes the tail. At gap one the two ratios can tend to $1$ and $\exp(1)$.

These are partial arguments for the ordinary inequality. The full conjecture remains open. The result makes no assertion about the canonical map.

## Reproduction

Use Python 3.10 or later with assertions enabled. The scripts use the standard library and the sibling files [classes_check.py](../fixed-sites/classes_check.py), [recurrence.py](../fixed-sites/recurrence.py), [fixed.py](../fixed-sites/fixed.py), [exact.py](../ternary-deviations/exact.py), [full.py](../common-roots/full.py) and [cluster.py](../common-roots/cluster.py).

| Check | Recorded output |
| --- | --- |
| [Shifted hook tableaux](hooks.py) | [38,351 branching identities](hooks.txt), plus 6,514 cycle assignment bounds |
| [Projection at a branching edge](edge.py) | [669 partial traces](edge.txt) from 350 full-cycle averages in rational seminormal matrices |
| [Splitting and merging](collision.py) | [45 group algebra recurrences](collision.txt) and 38,055 permutation coefficients |
| [Complete series](mixtures.py) | [5,586 Schur evaluations](mixtures.txt), with 99 nonzero evaluations at vanishing first power sum |
| [Contour model](contour.py) | [48 numerical integrals](contour.txt), comparing all four edges with direct finite sums |
| [Grouped degree changes](grouped.py) | [306 paths](grouped.txt), with 452 intermediate steps and 399 pure outer increases |
| [Transposing the tail](transpose.py) | [286 pairs of finite inputs](transpose.txt), exact small dimension products and 12 examples of the large-parameter prediction |

The tests overlap. The contour calculation uses a finite model. The large rectangle calculations evaluate the right side of the ratio formula. They do not compute enormous plethysm coefficients or verify asymptotic bounds.

```sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in hooks edge collision mixtures contour grouped transpose
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
```
