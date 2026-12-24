# Repeated factors in the ordinary Foulkes comparison

[Draft](Repeated.md) · [Positive reference sum](Repeated.md#4-a-positive-sum-with-few-factors) · [Two projections](Repeated.md#5-two-bounds-on-parts-of-a-highest-weight-space) · [Example and limitation](Repeated.md#9-an-example-and-the-restriction-on-height) · [Internal review](REVIEW.md)

Research draft of 23 December 2026 developed with OpenAI Codex. The byline is blank for review. Independent review and formal verification are pending. No claim of priority is made.

## Proposed comparison

For $\lambda=(ab-B-p,B,\nu)$ use $p=|\nu|$ and $h=\ell(\nu)$. Fix any $C\ge2$. The draft proposes that, for all sufficiently large $a$ and all $b\ge a$,
$$
        p\le Ca,\qquad h\le a/(\log\log a)^{K(C)}
              \quad\Longrightarrow\quad
                   [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].
$$
The exponent supplied by the argument is very large, $K(C)=1+\lceil8C\rceil\,2^{\lceil24 C\rceil-1}$. There is no numerical onset. Every height $h\le a^{1-\eta}$ with fixed $\eta>0$ is included eventually. No additional condition on the third row is imposed. The unrestricted comparison remains open.

The [two-box argument](../slot-complex/Slots.md#10-setting-aside-a-fixed-number-of-rows) allowed arbitrary height if deleting a fixed number of initial rows of $\nu$ left at most $(2-\epsilon)a$ boxes. The [third-row result](../third-row/Third.md#1-results) allowed arbitrary area if the third row was short enough. The present argument uses the [cycle estimates](../third-row/Cycles.md) from the latter and the count of occupied factors from the former. The tail $\nu=(a,w^k)$ with $w=\lfloor\sqrt a\rfloor$ and $k=\lceil3a/w\rceil$ illustrates the difference. Deleting any fixed positive number of rows still leaves about $3a$ boxes. At $b=a+1$ and $B=\lfloor a^2/(\log a)^2\rfloor$ the draft gives eventual strictness.

## Reproducing the checks

Run with Python 3.10 or later, assertions enabled. Keep the sibling files [polarization.py](../slot-complex/polarization.py), [comparison.py](../slot-complex/comparison.py), [complexes.py](../slot-complex/complexes.py), [full.py](../common-roots/full.py) and [cluster.py](../common-roots/cluster.py). All six checks use the standard library.

```sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in projection groups positive marked counts ordinary
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
```

| Check | Recorded scope |
| --- | --- |
| [Two projections](projection.py) | [576 comparisons of actual ranks on highest vectors](projection.txt), including 73 where the ranks add to more than the original dimension |
| [Repeated factors](groups.py) | [1,119 Schur coefficients](groups.txt), 434 also matched by a Weyl calculation, and 576 cycle cost comparisons |
| [Fixed points](positive.py) | [1,179 coefficients](positive.txt) by level multisets, the exponential expansion and Poisson moments |
| [Restoring the initial rows](marked.py) | [5,815 assignments](marked.txt), including 563 that split the initial remainder across multiple levels |
| [Counting and scale choices](counts.py) | [300 colored counts, 540 scalar budgets and 660 tests of the cutoff](counts.txt), plus an example outside the allowed scale |
| [Ordinary multiplicities](ordinary.py) | [451 small four-row inputs](ordinary.txt), including 242 with at least $2a$ boxes below row two |

Some tests overlap. These checks test finite formulas and bounds, without verifying the uniform estimates in the proof.
