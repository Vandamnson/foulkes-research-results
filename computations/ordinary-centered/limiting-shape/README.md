# The limiting shape of a Foulkes counterexample

[Paper](output/pdf/Shape.pdf) · [Proof in text](Shape.md) · [Internal review](REVIEW.md)

This draft proposes a necessary condition for counterexamples to ordinary Foulkes in characteristic zero. The full conjecture remains open in this work. Independent review and formal verification are pending.

## What the result says

Take $1\le a<b$, $\lambda\vdash ab$ of height at most $a$, $S=[s_\lambda]h_a[h_b]$ and $T=[s_\lambda]h_b[h_a]$. Pad the list by zeros to length $b$.

[Theorem 1](Shape.md#1-a-shape-theorem) says that along any sequence with $b\to\infty$ and $T<S$, there must be integers $c\in[0,2a]$ such that
$$
                     \sum_{i=3}^{b}|\lambda_i-c|=o(ab).
$$
Thus one can keep the first two rows and edit a vanishing fraction of the boxes to make the remaining $a-2$ rows equal. The extra zeros also constrain the possible gap.

* If $b/a$ stays bounded away from one, the first two rows carry a fraction tending to one of the area.
* If the first share tends to zero, the diagram approaches a rectangle of width $a$ in normalized area and $b-a=O(\log b)$.

The earlier [three-row result](../three-long-rows/Three.md) controls the largest part after the first two. The [new summation](Shape.md#2-from-large-rows-to-a-rectangle) controls the total deviation over all the remaining parts. For example, splitting half the area among a slowly growing number of equal top rows and spreading the other half over all other rows can satisfy the first restriction while violating the new one.

## The new estimate

For fixed $0<\epsilon<1$ the draft proposes constants $P,\gamma>0$ such that, for all sufficiently large $b$ with $a<b<a^2$, the following condition for any index $p$ implies $T\ge b^{b-a} S$ and $T>0$.
$$
             p\ge P,\qquad
             \lambda_p\ge\max\{b a^\epsilon,\ ab e^{-\gamma p}\}.
$$
[Proposition 3](Shape.md#3-the-trace-estimate-to-be-proved) treats a growing index without a fixed positive lower bound on the share of the first row. It uses [ordinary interlacing and balanced restriction](Shape.md#4-spread-under-ordinary-restriction), [a small-rank character integral](Shape.md#6-a-trace-bound-at-small-rank) and [a trimmed tail](Shape.md#9-when-the-index-grows-slowly). The theorem gives no explicit onset, $P$ or $\gamma$.

## Checking the draft

Use Python 3.10 or later with assertions enabled. The four checks use only the standard library. The optional last command uses pdfLaTeX and the repository's [shared header](../sparse-increments/reading_copy.py).

```sh
set -e
set -o pipefail
shasum -a 256 -c SHA256SUMS
for name in branch cross phases trim
do
  python3 -B "$name.py" | diff -u "$name.txt" -
done
python3 -B reading_copy.py
```

| Exact check | Recorded results |
|---|---|
| [Branching and moments](branch.py) | [2,160 second-minor identities, 5,271 restoration inequalities and 4,837 path moments](branch.txt) |
| [Products across a split](cross.py) | [22,253 splits, 3,528 requiring the reserved extreme exponent](cross.txt) |
| [Phase estimates](phases.py) | [6,767 spanning trees and 3,300 spectra built from two- and four-cycles](phases.txt) |
| [Trimming by horizontal strips](trim.py) | [2,404 couplings by integer flows, 29,933 positive pairs and 3,252 moment inequalities](trim.txt) |

The tests check finite identities, inequalities and constructions. The asymptotic estimates require the arguments in the paper and in the earlier drafts listed in the [review](REVIEW.md).
